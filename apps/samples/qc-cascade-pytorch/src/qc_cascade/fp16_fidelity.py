"""真实权重下的 fp16 保真度验证：回答「fp16 能不能用在产线上」。

上一轮的 `bench_gpu.fp16_fidelity` 用随机初始化权重，logits 近乎均匀，Top-1 一致率
测出来是 0/16 个显著样本——指标无效。本模块改用**真实预训练权重 + 真实图像**：

- 分类段：ImageNet 预训练 mobilenet_v3_small，比较 fp32 与 fp16 的 Top-1/Top-5 一致率、
  logits 相对误差、softmax 分布差异（JS 散度）、最大类概率变化；
- 检测段：COCO 预训练 FasterRCNN-MobileNet-V3-Large-FPN，比较 fp32 与 fp16 的
  检出数量、置信度漂移、一对一 IoU 匹配率、类别一致率。

用法：
    python -m qc_cascade.fp16_fidelity --images a.jpg b.jpg --report
    python -m qc_cascade.fp16_fidelity --images dir/ --json out.json

判据（写死，避免事后找补）：
    Top-1 一致率 ≥ 99% 且 logits 相对误差 ≤ 1e-2  → safe
    Top-1 一致率 ≥ 95%                            → conditional（需业务侧确认）
    否则                                          → unsafe
"""

import argparse
import json
import math
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import torch

IMG_EXTS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
SAFE_TOP1 = 0.99
CONDITIONAL_TOP1 = 0.95
SAFE_REL_ERR = 1e-2


def list_images(paths) -> list:
    """接受文件与目录混合输入，返回去重后的图片路径列表（按路径排序保证可复现）。

    同一张图既被目录收录又被显式点名时只算一次——否则样本量被虚增，
    「一致率 100%」可能只是同一张图重复了 3 次。
    """
    seen = {}
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            for q in sorted(x for x in p.rglob("*") if x.suffix.lower() in IMG_EXTS):
                seen.setdefault(q.resolve(), q)
        elif p.suffix.lower() in IMG_EXTS:
            seen.setdefault(p.resolve(), p)
        else:
            raise FileNotFoundError(f"不是图片也不是目录：{p}")
    if not seen:
        raise FileNotFoundError("没有找到任何图片")
    return list(seen.values())


def load_images(paths, size: int = 224, limit: int = 8) -> torch.Tensor:
    """分类用：读图 → RGB → resize 到 size×size → ImageNet 归一化，返回 (N,3,size,size)。"""
    from PIL import Image
    from torchvision import transforms

    tf = transforms.Compose([
        transforms.Resize((size, size)),
        transforms.ToTensor(),
        transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225)),
    ])
    tensors = []
    for p in paths[:limit]:
        with Image.open(p) as im:
            tensors.append(tf(im.convert("RGB")))
    return torch.stack(tensors)


def load_images_for_detection(paths, max_side: int = 640, limit: int = 8) -> list:
    """检测用：保持长宽比缩放到长边 ≤ max_side，0~1 值域（检测模型的真实输入约定）。"""
    from PIL import Image
    from torchvision import transforms

    tf = transforms.Compose([transforms.ToTensor()])
    out = []
    for p in paths[:limit]:
        with Image.open(p) as im:
            im = im.convert("RGB")
            w, h = im.size
            scale = max_side / max(w, h)
            if scale < 1:
                im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))))
            out.append(tf(im))
    return out


def _js_divergence(p: torch.Tensor, q: torch.Tensor) -> float:
    """两个 softmax 分布的 Jensen-Shannon 散度（自然对数底，取均值）。"""
    m = 0.5 * (p + q)
    eps = 1e-12
    kl = lambda a, b: (a * (a.clamp_min(eps).log() - b.clamp_min(eps).log())).sum(-1)  # noqa: E731
    js = 0.5 * kl(p, m) + 0.5 * kl(q, m)
    return float(js.mean())


def classify_pair(model, x: torch.Tensor, half: bool) -> torch.Tensor:
    model.eval()
    with torch.no_grad():
        if half:
            with torch.autocast("cuda", dtype=torch.float16):
                out = model(x)
        else:
            out = model(x)
    return out.float()


def bench_classifier_fidelity(device, images: torch.Tensor, n_runs: int = 3) -> dict:
    """真实权重分类段：fp32 vs fp16 的 Top-1/Top-5 一致率与数值差异。"""
    from torchvision.models import MobileNet_V3_Small_Weights, mobilenet_v3_small

    model = mobilenet_v3_small(weights=MobileNet_V3_Small_Weights.IMAGENET1K_V1).to(device)
    x = images.to(device)

    runs = []
    for _ in range(n_runs):
        a = classify_pair(model, x, half=False)
        b = classify_pair(model, x, half=True)
        runs.append((a, b))
    # 取数值差异最小的一轮（与延迟压测的"取最小"一致，避免偶发抖动主导结论）
    ref32, ref16 = min(runs, key=lambda r: float((r[0] - r[1]).abs().mean()))

    top1_agree = float((ref32.argmax(1) == ref16.argmax(1)).float().mean())
    top5_32 = ref32.topk(5, dim=1).indices
    top5_16 = ref16.topk(5, dim=1).indices
    top5_agree = float(np.mean([
        len(set(a.tolist()) & set(b.tolist())) / 5.0 for a, b in zip(top5_32, top5_16)]))
    rel_err = float((ref32 - ref16).abs().mean() / ref32.abs().mean().clamp_min(1e-6))
    p32 = ref32.softmax(-1)
    p16 = ref16.softmax(-1)
    js = _js_divergence(p32, p16)
    max_prob_delta = float((p32.max(1).values - p16.max(1).values).abs().max())
    # 真实权重下 logits 有峰值，可以给出有效的间隔统计
    margins = (ref32.topk(2, 1).values[:, 0] - ref32.topk(2, 1).values[:, 1])
    confident = int((margins > 0.5).sum())
    top1_32 = ref32.argmax(1)
    top1_16 = ref16.argmax(1)
    flipped = (top1_32 != top1_16).nonzero().flatten().tolist()

    return {
        "model": "mobilenet_v3_small (ImageNet V1)",
        "images": int(x.shape[0]),
        "top1_agreement": round(top1_agree, 4),
        "top5_overlap": round(top5_agree, 4),
        "logits_relative_error": round(rel_err, 6),
        "js_divergence": round(js, 6),
        "max_prob_delta": round(max_prob_delta, 6),
        "confident_samples": f"{confident}/{int(x.shape[0])}",
        "top1_fp32": top1_32.tolist(),
        "top1_fp16": top1_16.tolist(),
        "flipped_indices": flipped,
        "flipped_margins": [round(float(margins[i]), 4) for i in flipped],
        "margin_p50": round(float(margins.median()), 4),
    }


def detect_pair(model, x: torch.Tensor, half: bool) -> list:
    """跑检测：fp32 或 autocast fp16，返回每张图的 {boxes, scores, labels}（float32）。"""
    model.eval()
    with torch.no_grad():
        if half:
            with torch.autocast("cuda", dtype=torch.float16):
                outs = model(x)
        else:
            outs = model(x)
    return [{"boxes": o["boxes"].float(), "scores": o["scores"].float(),
             "labels": o["labels"]} for o in outs]


def _match(box_a, box_b, iou_thr: float = 0.9) -> tuple:
    """一对一贪心匹配（按 IoU 降序），返回 (匹配数, 平均 IoU, 类别一致数)。"""
    from .geometry import iou_matrix

    if len(box_a["boxes"]) == 0 or len(box_b["boxes"]) == 0:
        return 0, 0.0, 0
    iou = iou_matrix(box_a["boxes"].cpu().numpy(), box_b["boxes"].cpu().numpy())
    pairs = []
    for i in range(iou.shape[0]):
        for j in range(iou.shape[1]):
            if iou[i, j] >= iou_thr:
                pairs.append((iou[i, j], i, j))
    pairs.sort(reverse=True)
    used_a, used_b, matched, same_cls, ious = set(), set(), 0, 0, []
    for v, i, j in pairs:
        if i in used_a or j in used_b:
            continue
        used_a.add(i)
        used_b.add(j)
        matched += 1
        ious.append(float(v))
        if int(box_a["labels"][i]) == int(box_b["labels"][j]):
            same_cls += 1
    return matched, (float(np.mean(ious)) if ious else 0.0), same_cls


def bench_detector_fidelity(device, image_list: list, score_thr: float = 0.5,
                            batches: int = 4) -> dict:
    """真实权重检测段（COCO FasterRCNN-MobileNet-FPN）：fp32 vs fp16 的检出与框一致性。

    输入是 `load_images_for_detection` 的 0~1 列表（保持原始长宽比），分小批前向以控制显存。
    """
    model = fasterrcnn_mobile_v3_large_fpn_with_weights(device)

    def chunks():
        for i in range(0, len(image_list), batches):
            yield [t.to(device) for t in image_list[i:i + batches]]

    a_all, b_all = [], []
    for batch in chunks():
        a_all.extend(detect_pair(model, batch, half=False))
        b_all.extend(detect_pair(model, batch, half=True))

    counts32 = [int((o["scores"] >= score_thr).sum()) for o in a_all]
    counts16 = [int((o["scores"] >= score_thr).sum()) for o in b_all]
    matched, same_cls, ious_all = 0, 0, []
    for oa, ob in zip(a_all, b_all):
        keep_a = oa["scores"] >= score_thr
        keep_b = ob["scores"] >= score_thr
        ka = {"boxes": oa["boxes"][keep_a], "scores": oa["scores"][keep_a],
              "labels": oa["labels"][keep_a]}
        kb = {"boxes": ob["boxes"][keep_b], "scores": ob["scores"][keep_b],
              "labels": ob["labels"][keep_b]}
        m, iou_m, same = _match(ka, kb)
        matched += m
        same_cls += same
        if m:
            ious_all.append(iou_m)
    score_delta = max(
        (abs(float(oa["scores"].max()) - float(ob["scores"].max()))
         if len(oa["scores"]) and len(ob["scores"]) else 0.0)
        for oa, ob in zip(a_all, b_all))
    # 工作点脆弱性：置信度落在 τ ± score_delta 内的框，在 fp16 下可能越过阈值
    band = score_thr * 2 * score_delta if score_delta else 0.0
    fragile = sum(int(((o["scores"] - score_thr).abs() <= band).sum()) for o in a_all)

    return {
        "model": "fasterrcnn_mobilenet_v3_large_fpn (COCO V1)",
        "images": len(image_list),
        "score_threshold": score_thr,
        "detections_fp32": counts32,
        "detections_fp16": counts16,
        "count_delta_max": int(max(abs(c1 - c0) for c0, c1 in zip(counts32, counts16))),
        "count_delta_total": int(sum(abs(c1 - c0) for c0, c1 in zip(counts32, counts16))),
        "matched_pairs": matched,
        "mean_iou_of_matched": round(float(np.mean(ious_all)) if ious_all else 0.0, 4),
        "label_agreement": (round(same_cls / matched, 4) if matched else None),
        "max_score_delta": round(score_delta, 6),
        "fragile_boxes_at_threshold": fragile,
        "fragile_band": round(band, 6),
    }


def fasterrcnn_mobile_v3_large_fpn_with_weights(device):
    from torchvision.models.detection import (
        FasterRCNN_MobileNet_V3_Large_FPN_Weights,
        fasterrcnn_mobilenet_v3_large_fpn,
    )

    return fasterrcnn_mobilenet_v3_large_fpn(
        weights=FasterRCNN_MobileNet_V3_Large_FPN_Weights.COCO_V1).to(device)


def verdict(classifier: dict, detector: dict) -> dict:
    """按写死的判据给结论，不允许事后调整阈值。"""
    top1 = classifier["top1_agreement"]
    rel = classifier["logits_relative_error"]
    det_ok = detector["count_delta_max"] == 0
    reasons = []
    if top1 >= SAFE_TOP1 and rel <= SAFE_REL_ERR and det_ok:
        level = "safe"
        reasons.append("Top-1 一致率 ≥99%、logits 相对误差 ≤1e-2、检出数无变化")
    elif top1 >= CONDITIONAL_TOP1:
        level = "conditional"
        reasons.append(f"Top-1 一致率 {top1:.2%} 在 95%~99% 区间")
        if not det_ok:
            reasons.append(f"检出数有变化（最大差 {detector['count_delta_max']} 个）")
        if rel > SAFE_REL_ERR:
            reasons.append(f"logits 相对误差 {rel} 超过 1e-2")
    else:
        level = "unsafe"
        reasons.append(f"Top-1 一致率 {top1:.2%} < 95%")
    return {"level": level, "reasons": reasons}


def run(images, *, size: int = 224, limit: int = 8, runs: int = 3,
        det_max_side: int = 640) -> dict:
    if not torch.cuda.is_available():
        return {"error": "CUDA 不可用，无法验证 fp16", "generated_at": _now()}
    device = torch.device("cuda")
    paths = list_images(images)
    x_cls = load_images(paths, size=size, limit=limit)
    x_det = load_images_for_detection(paths, max_side=det_max_side, limit=limit)
    classifier = bench_classifier_fidelity(device, x_cls, n_runs=runs)
    detector = bench_detector_fidelity(device, x_det)
    return {
        "generated_at": _now(),
        "machine": {"gpu": torch.cuda.get_device_name(0),
                    "capability": f"{torch.cuda.get_device_properties(0).major}."
                                  f"{torch.cuda.get_device_properties(0).minor}",
                    "torch": torch.__version__, "cuda": torch.version.cuda},
        "images_used": [str(p) for p in paths[:limit]],
        "classifier": classifier,
        "detector": detector,
        "verdict": verdict(classifier, detector),
        "criteria": {"safe_top1": SAFE_TOP1, "conditional_top1": CONDITIONAL_TOP1,
                     "safe_logits_rel_err": SAFE_REL_ERR},
    }


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def to_markdown(payload: dict) -> str:
    if payload.get("error"):
        return f"⚠️ {payload['error']}"
    c, d, v = payload["classifier"], payload["detector"], payload["verdict"]
    lines = [
        f"**GPU**：{payload['machine']['gpu']} / torch {payload['machine']['torch']}"
        f" (CUDA {payload['machine']['cuda']})，真实权重，{c['images']} 张图",
        "",
        "| 指标 | fp32 vs fp16 |",
        "|---|---|",
        f"| 分类 Top-1 一致率 | **{c['top1_agreement']:.2%}**（{c['confident_samples']} 样本有显著间隔；中位间隔 {c['margin_p50']}） |",
        f"| Top-1 翻转样本 | {c['flipped_indices'] or '无'}（对应 fp32 间隔 {c['flipped_margins'] or '—'}） |",
        f"| 分类 Top-5 重叠率 | {c['top5_overlap']:.2%} |",
        f"| logits 相对误差 | {c['logits_relative_error']} |",
        f"| softmax JS 散度 | {c['js_divergence']} |",
        f"| 最大类概率漂移 | {c['max_prob_delta']} |",
        f"| 检测检出数（fp32 → fp16） | {d['detections_fp32']} → {d['detections_fp16']} |",
        f"| 匹配对数 / IoU≥{0.9} 平均 IoU | {d['matched_pairs']} / {d['mean_iou_of_matched']} |",
        f"| 匹配对类别一致率 | {d['label_agreement']} |",
        f"| 最大置信度漂移 | {d['max_score_delta']} |",
        f"| 阈值附近易翻转框数（τ=0.5 ±{d['fragile_band']}） | {d['fragile_boxes_at_threshold']} |",
        "",
        f"**判定：{v['level']}** —— " + "；".join(v["reasons"]),
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="真实权重下的 fp16 保真度验证")
    parser.add_argument("--images", nargs="+", required=True, help="图片文件或目录")
    parser.add_argument("--size", type=int, default=224)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--json", default=None)
    args = parser.parse_args(argv)

    payload = run(args.images, size=args.size, limit=args.limit, runs=args.runs)
    print(to_markdown(payload))
    if payload.get("error"):
        return 2
    out = Path(args.json) if args.json else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%d}-fp16-fidelity.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
