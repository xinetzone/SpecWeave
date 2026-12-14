"""分类段训练：detector-in-the-loop ROI 清单 → 分类器微调 → 权重包。

用法（先训练检测段，再把它的真实输出喂给分类段）：
    python -m qc_cascade.train_cls --images data/synthetic/images \
        --labels data/synthetic/labels --detector-weights artifacts/detector.pt \
        --out artifacts/classifier.pt --num-defect-classes 3

不给 `--detector-weights` 时退化为 GT-oracle 模式：用抖动后的真值充当
"完美检测器"，只用于验证分类段本身，评估出的端到端指标会偏乐观。
"""

import argparse
import json
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import DataLoader

from .dataset import RoiCropDataset, list_pairs, read_rgb
from .geometry import clip_box
from .manifest import build_roi_records, jitter_box
from .models import IMAGENET_MEAN, IMAGENET_STD, NormalizedClassifier, build_classifier, resolve_device
from .split import split_indices
from .weights import build_detector_from_checkpoint, save_checkpoint


def collect_roi_records(
    images_dir,
    labels_dir,
    *,
    detector=None,
    num_defect_classes: int = 3,
    topk: int = 32,
    score_floor: float = 0.05,
    iou_thr: float = 0.5,
    background_ratio: float = 0.10,
    seed: int = 0,
    device="cpu",
):
    """构造 ROI 清单：检测器真实输出 + 真值抖动 + 背景负样本。

    tp/fp/gt_jitter 的配比由检测器真实表现决定（detector-in-the-loop），
    不强行拉成配置里的目标值；`background_ratio` 只控制背景负样本数量。
    观测到的四源配比会写进权重元数据，便于和 `configs/cascade.yaml` 对账。
    """
    from .recall_experiment import parse_yolo_label_file

    rng = np.random.default_rng(seed)
    records = []
    for image_path, label_path in list_pairs(images_dir, labels_dir):
        image = read_rgb(image_path)
        _, height, width = image.shape
        gt_boxes, gt_ids = [], []
        for box in parse_yolo_label_file(label_path, width, height):
            cx, cy = box.cx * width, box.cy * height
            bw, bh = box.w * width, box.h * height
            gt_boxes.append(
                clip_box((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), width, height))
            gt_ids.append(int(box.cls_id))

        if detector is not None:
            output = detector([image.to(device)])[0]
            boxes = output["boxes"].detach().cpu()
            scores = output["scores"].detach().cpu()
            order = torch.argsort(scores, descending=True)[:topk]
            boxes, scores = boxes[order], scores[order]
            keep = scores >= score_floor
            det_boxes = boxes[keep].numpy()
            det_scores = scores[keep].numpy()
        else:
            det_boxes = (np.stack([jitter_box(b, width, height, rng) for b in gt_boxes])
                         if gt_boxes else np.zeros((0, 4), dtype=float))
            det_scores = np.ones(len(det_boxes), dtype=float)

        ratio = min(max(float(background_ratio), 0.0), 0.5)
        n_background = int(round(len(det_boxes) * ratio / max(1.0 - ratio, 1e-6)))
        n_background = max(1, min(n_background, 8))
        records.extend(build_roi_records(
            image_path.stem, det_boxes, det_scores, gt_boxes, gt_ids,
            img_w=width, img_h=height, iou_thr=iou_thr, rng=rng,
            n_background=n_background))
    return records


def observed_mix(records) -> dict:
    """统计四源实际配比，用于和配置目标值对账。"""
    counts = Counter(record.source for record in records)
    total = sum(counts.values())
    return {key: round(counts[key] / total, 3) for key in sorted(counts)} if total else {}


def _accuracy(model, loader, device, num_classes: int):
    model.eval()
    correct = total = 0
    hits: Counter[int] = Counter()
    counts: Counter[int] = Counter()
    with torch.no_grad():
        for crops, labels in loader:
            crops, labels = crops.to(device), labels.to(device)
            preds = model(crops).argmax(dim=-1)
            correct += int((preds == labels).sum())
            total += len(labels)
            for target, pred in zip(labels.tolist(), preds.tolist()):
                counts[target] += 1
                if target == pred:
                    hits[target] += 1
    accuracy = correct / total if total else 0.0
    per_class = {str(cls): round(hits[cls] / counts[cls], 4)
                 for cls in range(num_classes) if counts[cls]}
    return accuracy, per_class


def train_classifier(
    images_dir,
    labels_dir,
    out_path,
    *,
    detector_weights=None,
    num_defect_classes: int = 3,
    arch: str = "efficientnet_b0",
    backend: str = "torchvision",
    epochs: int = 6,
    batch_size: int = 16,
    lr: float = 0.001,
    crop_size: int = 224,
    expand_ratio: float = 0.15,
    val_ratio: float = 0.25,
    seed: int = 0,
    device: str = "auto",
    pretrained: bool = False,
    background_ratio: float = 0.10,
    max_iters: int = 0,
    log=print,
) -> dict:
    """训练分类段并保存权重包，返回元数据。"""
    torch.manual_seed(seed)
    dev = resolve_device(device)
    num_classes = int(num_defect_classes) + 1

    detector = None
    if detector_weights:
        detector, _ = build_detector_from_checkpoint(detector_weights)
        detector = detector.to(dev)
    records = collect_roi_records(
        images_dir, labels_dir,
        detector=detector,
        num_defect_classes=num_defect_classes,
        background_ratio=background_ratio,
        seed=seed,
        device=dev,
    )
    if not records:
        raise ValueError("ROI 清单为空：检查标签与检测段输出")

    stems = sorted({record.image_id for record in records})
    train_stems_idx, val_stems_idx = split_indices(len(stems), val_ratio, seed)
    train_stems = {stems[i] for i in train_stems_idx}
    val_stems = {stems[i] for i in val_stems_idx}
    train_records = [r for r in records if r.image_id in train_stems]
    val_records = [r for r in records if r.image_id in val_stems]
    if not train_records:
        raise ValueError("训练集 ROI 为空")

    train_set = RoiCropDataset(
        images_dir, train_records, num_classes=num_classes,
        crop_size=crop_size, expand_ratio=expand_ratio)
    train_loader = DataLoader(train_set, batch_size=batch_size, shuffle=True, num_workers=0)
    val_loader = None
    if val_records:
        val_loader = DataLoader(
            RoiCropDataset(images_dir, val_records, num_classes=num_classes,
                           crop_size=crop_size, expand_ratio=expand_ratio),
            batch_size=batch_size, shuffle=False, num_workers=0)

    backbone = build_classifier(
        arch, num_classes=num_classes, pretrained=pretrained, backend=backend)
    model = NormalizedClassifier(backbone).to(dev)

    label_counts = Counter(
        num_classes - 1 if record.label < 0 else int(record.label) for record in train_records)
    total_labels = sum(label_counts.values())
    weights = torch.tensor(
        [total_labels / (num_classes * label_counts.get(cls, 1)) for cls in range(num_classes)],
        dtype=torch.float32,
    ).to(dev)
    criterion = torch.nn.CrossEntropyLoss(weight=weights)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)

    started = time.perf_counter()
    history = []
    for epoch in range(1, epochs + 1):
        model.train()
        total_loss, steps = 0.0, 0
        for step, (crops, labels) in enumerate(train_loader, 1):
            crops, labels = crops.to(dev), labels.to(dev)
            loss = criterion(model(crops), labels)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total_loss += float(loss.detach())
            steps += 1
            if max_iters and step >= max_iters:
                break
        entry = {"epoch": epoch, "loss": round(total_loss / max(steps, 1), 4)}
        if val_loader is not None:
            accuracy, per_class = _accuracy(model, val_loader, dev, num_classes)
            entry["val_accuracy"] = round(accuracy, 4)
            entry["val_per_class"] = per_class
        history.append(entry)
        log(f"[cls] epoch {epoch}/{epochs} loss={entry['loss']}"
            + (f" val_acc={entry.get('val_accuracy')}" if val_loader is not None else ""))

    meta = {
        "source": "qc_cascade.train_cls",
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "kind": "classifier",
        "arch": arch,
        "backend": backend,
        "num_classes": num_classes,
        "num_defect_classes": int(num_defect_classes),
        "classes": [f"defect_{i}" for i in range(num_defect_classes)] + ["background"],
        "crop_size": int(crop_size),
        "expand_ratio": float(expand_ratio),
        "preprocess": {"mean": list(IMAGENET_MEAN), "std": list(IMAGENET_STD)},
        "detector_weights": str(detector_weights) if detector_weights else None,
        "data": {
            "n_records": len(records),
            "n_train": len(train_records),
            "n_val": len(val_records),
            "observed_mix": observed_mix(records),
            "label_counts": {str(k): v for k, v in sorted(label_counts.items())},
        },
        "train": {
            "epochs": epochs,
            "batch_size": batch_size,
            "lr": lr,
            "val_ratio": val_ratio,
            "seed": seed,
            "pretrained": bool(pretrained),
            "max_iters": max_iters,
        },
        "metrics": {"history": history},
        "elapsed_s": round(time.perf_counter() - started, 3),
    }
    save_checkpoint(out_path, backbone, meta=meta)
    log(f"[cls] 权重已写入 {Path(out_path)}")
    return meta


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="分类段训练（ROI 裁剪 + 背景负样本）")
    parser.add_argument("--images", required=True)
    parser.add_argument("--labels", required=True)
    parser.add_argument("--out", default="artifacts/classifier.pt")
    parser.add_argument("--detector-weights", default=None,
                        help="检测段权重包；缺省则用 GT-oracle 模式")
    parser.add_argument("--num-defect-classes", type=int, default=3)
    parser.add_argument("--arch", default="efficientnet_b0")
    parser.add_argument("--backend", choices=["auto", "timm", "torchvision"],
                        default="torchvision")
    parser.add_argument("--epochs", type=int, default=6)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--lr", type=float, default=0.001)
    parser.add_argument("--crop-size", type=int, default=224)
    parser.add_argument("--expand-ratio", type=float, default=0.15)
    parser.add_argument("--background-ratio", type=float, default=0.10)
    parser.add_argument("--val-ratio", type=float, default=0.25)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--pretrained", action="store_true",
                        help="使用 ImageNet 预训练骨干（需联网或本地缓存）")
    parser.add_argument("--max-iters", type=int, default=0)
    args = parser.parse_args(argv)

    meta = train_classifier(
        args.images,
        args.labels,
        args.out,
        detector_weights=args.detector_weights,
        num_defect_classes=args.num_defect_classes,
        arch=args.arch,
        backend=args.backend,
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        crop_size=args.crop_size,
        expand_ratio=args.expand_ratio,
        background_ratio=args.background_ratio,
        val_ratio=args.val_ratio,
        seed=args.seed,
        device=args.device,
        pretrained=args.pretrained,
        max_iters=args.max_iters,
    )
    print(json.dumps({k: meta[k] for k in ("arch", "num_classes", "data", "metrics")},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
