"""真权重评估：跑级联 → 候选表 → 二维联合标定 → 五项指标 + 归因。

匹配/候选表/标定这些决策逻辑不依赖 torch；只有权重推理部分才惰性导入。
这样无 GPU 的机器也能单测评估判据。
"""

import json
import time
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from .calibration import WorkPoint, calibrate_joint
from .geometry import iou_matrix
from .metrics import attribute, compute_cascade_metrics
from .split import split_indices

BACKGROUND_ID = -1


@dataclass(frozen=True)
class Candidate:
    """一条候选级记录：检测分数与分类器给出的"是缺陷"概率。"""

    image_id: str
    box: tuple[float, float, float, float]
    det_score: float
    cls_prob: float
    pred_id: int
    is_defect: bool
    gt_id: int | None = None


def greedy_match(det_boxes, det_scores, gt_boxes, *, iou_thr: float = 0.5) -> dict[int, int]:
    """按检测分数从高到低做一对一匹配，返回 `{候选索引: 真值索引}`。

    一对一保证召回不会被"同一真值上的重复候选"刷高；这是指标可信的前提。
    """
    det_boxes = np.asarray(det_boxes, dtype=float).reshape(-1, 4)
    det_scores = np.asarray(det_scores, dtype=float).reshape(-1)
    gt_boxes = np.asarray(gt_boxes, dtype=float).reshape(-1, 4)
    if len(det_boxes) != len(det_scores):
        raise ValueError("det_boxes 与 det_scores 数量必须一致")
    if len(det_boxes) == 0 or len(gt_boxes) == 0:
        return {}
    ious = iou_matrix(det_boxes, gt_boxes)
    matches: dict[int, int] = {}
    used: set[int] = set()
    for det_idx in np.argsort(-det_scores):
        row = ious[det_idx]
        for gt_idx in np.argsort(-row):
            gt_idx = int(gt_idx)
            if gt_idx in used:
                continue
            if row[gt_idx] < iou_thr:
                break
            used.add(gt_idx)
            matches[int(det_idx)] = gt_idx
            break
    return matches


def build_candidates(
    image_id: str,
    det_boxes,
    det_scores,
    cls_probs,
    gt_boxes,
    gt_ids,
    *,
    iou_thr: float = 0.5,
    background_id: int = BACKGROUND_ID,
) -> list[Candidate]:
    """把单图推理输出转成候选表；`cls_prob = 1 - P(background)`。"""
    det_boxes = np.asarray(det_boxes, dtype=float).reshape(-1, 4)
    det_scores = np.asarray(det_scores, dtype=float).reshape(-1)
    probs = np.asarray(cls_probs, dtype=float)
    if probs.ndim != 2 or probs.shape[0] != len(det_boxes):
        raise ValueError("cls_probs 形状必须是 (候选数, 类别数)")
    if probs.shape[1] < 2:
        raise ValueError("cls_probs 的类别数必须 ≥ 2（含背景）")
    gt_boxes = np.asarray(gt_boxes, dtype=float).reshape(-1, 4)
    gt_ids = list(gt_ids)
    if len(gt_boxes) != len(gt_ids):
        raise ValueError("gt_boxes 与 gt_ids 数量必须一致")

    matches = greedy_match(det_boxes, det_scores, gt_boxes, iou_thr=iou_thr)
    candidates = []
    for index, (box, score) in enumerate(zip(det_boxes, det_scores)):
        row = probs[index]
        pred_id = int(row.argmax())
        if pred_id == probs.shape[1] - 1:
            pred_id = background_id
        gt_index = matches.get(index)
        candidates.append(
            Candidate(
                image_id=image_id,
                box=tuple(float(v) for v in box),
                det_score=float(score),
                cls_prob=float(1.0 - row[-1]),
                pred_id=pred_id,
                is_defect=gt_index is not None,
                gt_id=int(gt_ids[gt_index]) if gt_index is not None else None,
            )
        )
    return candidates


def calibrate_candidates(
    candidates: list[Candidate],
    *,
    n_gt: int,
    n_images: int,
    cost_fn: float = 200.0,
    cost_fp: float = 2.0,
    det_grid=None,
    cls_grid=None,
    max_cand_per_image: float = 32.0,
) -> tuple[WorkPoint, list[WorkPoint]]:
    """对候选表做二维网格联合标定，返回 (最优工作点, 全部工作点)。"""
    if not candidates:
        raise ValueError("候选表为空：检测段没有产生任何候选，无法标定")
    return calibrate_joint(
        [c.det_score for c in candidates],
        [c.cls_prob for c in candidates],
        [c.is_defect for c in candidates],
        n_gt=n_gt,
        n_images=n_images,
        cost_fn=cost_fn,
        cost_fp=cost_fp,
        det_grid=det_grid,
        cls_grid=cls_grid,
        max_cand_per_image=max_cand_per_image,
    )


def _gt_boxes_and_ids(label_path, width: int, height: int):
    from .geometry import clip_box
    from .recall_experiment import parse_yolo_label_file

    boxes, ids = [], []
    for box in parse_yolo_label_file(label_path, width, height):
        cx, cy = box.cx * width, box.cy * height
        bw, bh = box.w * width, box.h * height
        boxes.append(clip_box((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), width, height))
        ids.append(int(box.cls_id))
    return boxes, ids


def run_evaluation(
    images_dir,
    labels_dir,
    *,
    detector_weights,
    classifier_weights,
    out_path=None,
    split: str = "val",
    val_ratio: float = 0.25,
    seed: int = 0,
    topk: int = 32,
    cost_fn: float = 200.0,
    cost_fp: float = 2.0,
    max_cand_per_image: float = 32.0,
    det_grid=None,
    cls_grid=None,
    device: str = "auto",
    log=print,
) -> dict:
    """用训练好的两段权重在验证集上跑端到端评估，并落盘 JSON 报告。"""
    import torch

    from .cascade import CascadeInference
    from .dataset import list_pairs, read_rgb
    from .models import resolve_device
    from .weights import build_classifier_from_checkpoint, build_detector_from_checkpoint

    if split not in ("val", "all"):
        raise ValueError("split 只能是 'val' 或 'all'")
    started = time.perf_counter()
    dev = resolve_device(device)
    pairs = list_pairs(images_dir, labels_dir)
    _, val_idx = split_indices(len(pairs), val_ratio, seed)
    selected = list(range(len(pairs))) if split == "all" else val_idx
    if not selected:
        raise ValueError("验证集为空：调大 --val-ratio 或改用 --split all")

    detector, det_meta = build_detector_from_checkpoint(detector_weights)
    classifier, cls_meta = build_classifier_from_checkpoint(classifier_weights)
    detector, classifier = detector.to(dev), classifier.to(dev)
    num_classes = int(cls_meta["num_classes"])
    if int(det_meta["num_classes"]) != num_classes:
        raise ValueError(
            f"检测段类别数 {det_meta['num_classes']} 与分类段 {num_classes} 不一致")

    det_floor = float(min(det_grid)) if det_grid is not None else 0.05
    model = CascadeInference(
        detector,
        classifier,
        num_classes=num_classes,
        det_thr=det_floor,
        cls_thr=0.0,
        topk=topk,
        expand_ratio=float(cls_meta.get("expand_ratio", 0.15)),
        crop_size=int(cls_meta.get("crop_size", 224)),
    )

    all_candidates: list[Candidate] = []
    per_image = []
    gt_counts: Counter[int] = Counter()
    n_gt = 0
    with torch.no_grad():
        for index in selected:
            image_path, label_path = pairs[index]
            image = read_rgb(image_path)
            _, height, width = image.shape
            gt_boxes, gt_ids = _gt_boxes_and_ids(label_path, width, height)
            for gt_id in gt_ids:
                gt_counts[gt_id] += 1
            n_gt += len(gt_boxes)

            out = model([image.to(dev)])[0]
            boxes = out["boxes"].detach().cpu().numpy()
            scores = out["det_scores"].detach().cpu().numpy()
            probs = out["cls_probs"].detach().cpu().numpy()
            candidates = build_candidates(
                image_path.stem, boxes, scores, probs, gt_boxes, gt_ids)
            all_candidates.extend(candidates)
            per_image.append(
                (boxes, scores, [c.cls_prob for c in candidates],
                 [c.pred_id for c in candidates], gt_boxes, gt_ids))

    if n_gt == 0:
        raise ValueError("验证集没有真值缺陷，无法计算召回")
    best, _rows = calibrate_candidates(
        all_candidates,
        n_gt=n_gt,
        n_images=len(selected),
        cost_fn=cost_fn,
        cost_fp=cost_fp,
        det_grid=det_grid,
        cls_grid=cls_grid,
        max_cand_per_image=max_cand_per_image,
    )
    metrics = compute_cascade_metrics(
        [c.det_score for c in all_candidates],
        [c.cls_prob for c in all_candidates],
        [c.is_defect for c in all_candidates],
        n_gt=n_gt,
        n_images=len(selected),
        tau_det=best.tau_det,
        tau_cls=best.tau_cls,
    )

    attribution = {"a_det_miss": 0, "b_poor_box": 0, "c_cls_background": 0,
                   "d_wrong_class": 0, "ok": 0}
    for boxes, scores, cls_probs, pred_ids, gt_boxes, gt_ids in per_image:
        stats = attribute(
            boxes, scores, gt_boxes, gt_ids,
            cls_probs=cls_probs, pred_ids=pred_ids,
            tau_det=best.tau_det, tau_cls=best.tau_cls,
        )
        for key, value in stats.items():
            attribution[key] += value

    hits: Counter[int] = Counter()
    for cand in all_candidates:
        if (cand.is_defect and cand.det_score >= best.tau_det
                and cand.cls_prob >= best.tau_cls and cand.pred_id == cand.gt_id):
            hits[int(cand.gt_id)] += 1
    per_class = {
        str(cls_id): {
            "gt": gt_counts[cls_id],
            "hit": hits[cls_id],
            "recall": round(hits[cls_id] / gt_counts[cls_id], 4),
        }
        for cls_id in sorted(gt_counts)
    }

    report = {
        "source": "qc_cascade.evaluate",
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "dataset": {
            "images": str(images_dir),
            "labels": str(labels_dir),
            "split": split,
            "val_ratio": val_ratio,
            "seed": seed,
            "n_images": len(selected),
            "n_gt": n_gt,
        },
        "weights": {
            "detector": str(detector_weights),
            "classifier": str(classifier_weights),
            "detector_arch": det_meta.get("arch"),
            "classifier_arch": cls_meta.get("arch"),
            "num_classes": num_classes,
        },
        "workpoint": best.as_dict(),
        "metrics": metrics.as_dict(),
        "attribution": attribution,
        "per_class": per_class,
        "per_class_note": "hit 要求 argmax 类别正确；R_cascade 是类别无关的缺陷召回",
        "elapsed_s": round(time.perf_counter() - started, 3),
    }
    if out_path is not None:
        path = Path(out_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        log(f"[eval] 报告已写入 {path}")
    log(
        "[eval] 最优工作点 "
        f"τ_det={best.tau_det:.2f} τ_cls={best.tau_cls:.2f} "
        f"R_cascade={metrics.r_cascade:.3f} FPR={metrics.fpr:.3f} "
        f"候选/图={metrics.cand_per_image:.2f}")
    return report


def main(argv=None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="用训练权重跑级联评估与二维联合标定")
    parser.add_argument("--images", required=True, help="验证图像目录")
    parser.add_argument("--labels", required=True, help="YOLO 标签目录")
    parser.add_argument("--detector-weights", required=True)
    parser.add_argument("--classifier-weights", required=True)
    parser.add_argument("--out", default="artifacts/eval.json", help="JSON 报告路径")
    parser.add_argument("--split", choices=["val", "all"], default="val")
    parser.add_argument("--val-ratio", type=float, default=0.25)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--topk", type=int, default=32)
    parser.add_argument("--cost-fn", type=float, default=200.0)
    parser.add_argument("--cost-fp", type=float, default=2.0)
    parser.add_argument("--max-cand-per-image", type=float, default=32.0)
    parser.add_argument("--device", default="auto")
    args = parser.parse_args(argv)

    report = run_evaluation(
        args.images,
        args.labels,
        detector_weights=args.detector_weights,
        classifier_weights=args.classifier_weights,
        out_path=args.out,
        split=args.split,
        val_ratio=args.val_ratio,
        seed=args.seed,
        topk=args.topk,
        cost_fn=args.cost_fn,
        cost_fp=args.cost_fp,
        max_cand_per_image=args.max_cand_per_image,
        device=args.device,
    )
    print(json.dumps(
        {"workpoint": report["workpoint"], "metrics": report["metrics"],
         "attribution": report["attribution"]},
        ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
