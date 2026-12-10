"""边缘节拍压测：真实模型的逐段计时（随机初始化权重，不下载任何权重）。

为什么要随机初始化：本压测只关心"算子与显存/内存带宽"的时间成本，权重取值不影响
前向耗时；加载 ImageNet/COCO 预训练权重既慢又会引入网络依赖。

用法：
    python -m qc_cascade.bench --quick          # 快速版，用于冒烟
    python -m qc_cascade.bench                  # 完整版，结果写 bench/results/
"""

import argparse
import json
import platform
import time
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import torch

from .cascade import letterbox_patch
from .geometry import expand_box


def summarize(values) -> dict:
    """把一串耗时（ms）压成统计量。空输入直接报错，避免静默产出 0。"""
    arr = np.asarray(values, dtype=float).reshape(-1)
    if arr.size == 0:
        raise ValueError("没有可统计的样本")
    return {
        "n": int(arr.size),
        "mean": round(float(arr.mean()), 3),
        "p50": round(float(np.percentile(arr, 50)), 3),
        "p95": round(float(np.percentile(arr, 95)), 3),
        "p99": round(float(np.percentile(arr, 99)), 3),
        "max": round(float(arr.max()), 3),
    }


STAGES = ("pre_ms", "det_ms", "cls_ms", "total_ms")


def summarize_rounds(per_round_p95) -> dict:
    """把「每轮一个 P95」压成跨轮中位数 + 离散度。

    13 章实测过：同一配置单轮可差 2 倍（NMS 8400：7.02 vs 3.48 ms；torch b1：24.37 vs 11.43 ms）。
    所以多轮必须报**跨轮中位**而不是"某一次跑出来的最好值"，同时把离散度一起报出来——
    离散度本身就是结论的一部分（大离散说明这台机器此刻不适合作为定论依据）。
    """
    values = [float(v) for v in per_round_p95]
    if not values:
        raise ValueError("没有可合并的轮次")
    median = float(np.median(values))
    spread = 0.0 if len(values) == 1 else (max(values) - min(values)) / median * 100
    return {
        "median": round(median, 3),
        "spread_pct": round(spread, 1),
        "rounds": [round(v, 3) for v in values],
    }


def merge_repeats(rows: list[dict]) -> dict:
    """合并多轮的 ComboResult 字典：每段 P95 换成跨轮中位，并附 `p95_rounds` / `p95_spread_pct`。

    关键约束：**只做加法**——原有的 `pre_ms/det_ms/cls_ms/total_ms.*` 键位与含义不变，
    07/08/09 章引用的旧 JSON 结构仍然有效。
    """
    if not rows:
        raise ValueError("没有可合并的轮次")
    merged = {k: v for k, v in rows[0].items() if k not in STAGES}
    merged["rounds"] = len(rows)
    for stage in STAGES:
        stats = dict(rows[0][stage])
        agg = summarize_rounds([row[stage]["p95"] for row in rows])
        stats["p95"] = agg["median"]
        stats["p95_rounds"] = agg["rounds"]
        stats["p95_spread_pct"] = agg["spread_pct"]
        merged[stage] = stats
    return merged


def interleaved(items, repeats: int, key=None):
    """交替测量：第 1 轮正序、第 2 轮倒序……把机器漂移摊到每个条目上。

    适用前提：**被比较的条目量级相当**。如果同一批里混着 200 ms 和 4000 ms 的组合，
    交替会把重组合产生的热/内存状态带进轻组合的下一轮，轻组合反而被拖慢——
    2026-12-10 实测：A 档三轮 [247, 492, 556] ms，而单独测 A 档三轮 [217, 216, 217] ms。
    所以 `run_all` 默认用 `order="grouped"`，交替只留给"同量级、同形状"的对比
    （如 bench_ort 里同 (backbone, crop, k) 下的四个变体）。
    """
    items = list(items)
    for round_index in range(repeats):
        order = items if round_index % 2 == 0 else list(reversed(items))
        for item in order:
            yield round_index, (key(item) if key else item), item


def grouped(items, repeats: int, key=None):
    """同一配置的轮次连跑，再换下一个配置（配对"重组合不污染轻组合"）。"""
    items = list(items)
    for item in items:
        for round_index in range(repeats):
            yield round_index, (key(item) if key else item), item


def order_items(items, repeats: int, *, order: str, key=None):
    if order == "interleaved":
        return interleaved(items, repeats, key=key)
    if order == "grouped":
        return grouped(items, repeats, key=key)
    raise ValueError(f"未登记的测量顺序：{order}")


def pad_boxes(boxes: torch.Tensor, k: int, img_w: int, img_h: int) -> torch.Tensor:
    """把检测候选补齐/截断到 k 个，用来测"最坏情况"下的分类段成本。"""
    if k < 1:
        raise ValueError("k 必须 ≥ 1")
    if boxes.numel() == 0:
        boxes = torch.tensor([[0.0, 0.0, float(img_w - 1), float(img_h - 1)]],
                             dtype=torch.float32)
    if len(boxes) >= k:
        return boxes[:k]
    reps = k // len(boxes) + 1
    tiled = boxes.repeat(reps, 1)[:k]
    return tiled


def preprocess(raw_hwc: np.ndarray) -> torch.Tensor:
    """HWC uint8 → 归一化 CHW float，模拟产线上"解码 + 归一化"的最小成本。"""
    tensor = torch.from_numpy(raw_hwc).permute(2, 0, 1).float().div_(255.0)
    mean = torch.tensor((0.485, 0.456, 0.406)).view(3, 1, 1)
    std = torch.tensor((0.229, 0.224, 0.225)).view(3, 1, 1)
    return (tensor - mean) / std


@dataclass
class ComboResult:
    name: str
    resolution: str
    candidates: int
    det_only_candidates: int
    pre_ms: dict
    det_ms: dict
    cls_ms: dict
    total_ms: dict

    def as_dict(self) -> dict:
        return asdict(self)


def run_combo(name: str, detector, classifier, *, height: int, width: int, k: int,
              iters: int = 12, warmup: int = 3, crop_size: int = 224,
              expand_ratio: float = 0.15) -> ComboResult:
    """逐段计时：预处理 / 检测 / 裁剪 + 分类 / 端到端。"""
    if iters < 1:
        raise ValueError("iters 必须 ≥ 1")
    torch.manual_seed(0)
    raw = np.random.default_rng(0).integers(0, 256, size=(height, width, 3), dtype=np.uint8)
    detector.eval()
    classifier.eval()

    pre_s, det_s, cls_s, total_s = [], [], [], []

    with torch.no_grad():
        for step in range(warmup + iters):
            t0 = time.perf_counter()
            img = preprocess(raw)
            t1 = time.perf_counter()
            det_out = detector([img])[0]
            t2 = time.perf_counter()
            boxes = pad_boxes(det_out["boxes"].detach(), k, width, height)
            patches = torch.stack([
                letterbox_patch(img, expand_box(b.tolist(), width, height, expand_ratio),
                                crop_size)
                for b in boxes
            ])
            classifier(patches)
            t3 = time.perf_counter()
            if step < warmup:
                continue
            pre_s.append((t1 - t0) * 1000)
            det_s.append((t2 - t1) * 1000)
            cls_s.append((t3 - t2) * 1000)
            total_s.append((t3 - t0) * 1000)

    return ComboResult(
        name=name,
        resolution=f"{width}x{height}",
        candidates=k,
        det_only_candidates=int(len(det_out["boxes"])),
        pre_ms=summarize(pre_s),
        det_ms=summarize(det_s),
        cls_ms=summarize(cls_s),
        total_ms=summarize(total_s),
    )


def _build_detector(kind: str):
    from torchvision.models.detection import (
        fasterrcnn_mobilenet_v3_large_fpn,
        fasterrcnn_resnet50_fpn_v2,
    )

    if kind == "mobilenet_fpn":
        return fasterrcnn_mobilenet_v3_large_fpn(
            weights=None, weights_backbone=None, num_classes=2, min_size=640, max_size=800)
    if kind == "resnet50_fpn_v2":
        return fasterrcnn_resnet50_fpn_v2(
            weights=None, weights_backbone=None, num_classes=2, min_size=800, max_size=1024)
    raise ValueError(f"未登记的检测器：{kind}")


def _build_classifier(kind: str):
    from torchvision import models

    factories = {
        "mobilenetv3_small": models.mobilenet_v3_small,
        "efficientnet_b0": models.efficientnet_b0,
        "convnext_tiny": models.convnext_tiny,
        "resnet18": models.resnet18,
    }
    if kind not in factories:
        raise ValueError(f"未登记的分类骨干：{kind}")
    model = factories[kind](weights=None)
    head = getattr(model, "classifier", None)
    if head is not None:
        model.classifier[-1] = torch.nn.Linear(head[-1].in_features, 6)
    else:
        model.fc = torch.nn.Linear(model.fc.in_features, 6)
    return model


COMBOS = [
    # (名称, 检测器, 分类器, 宽, 高, 候选数, 分类输入边长)
    ("A档 mobilenet_fpn + mobilenetv3_small", "mobilenet_fpn", "mobilenetv3_small", 640, 480, 32, 224),
    ("A档 mobilenet_fpn + efficientnet_b0", "mobilenet_fpn", "efficientnet_b0", 640, 480, 32, 224),
    ("A档 mobilenet_fpn + convnext_tiny", "mobilenet_fpn", "convnext_tiny", 640, 480, 32, 224),
    ("B档 resnet50_fpn_v2 + convnext_tiny", "resnet50_fpn_v2", "convnext_tiny", 1024, 768, 32, 224),
    ("A档 高分辨率 mobilenet_fpn + efficientnet_b0", "mobilenet_fpn", "efficientnet_b0", 1280, 960, 32, 224),
    ("CPU 折中档 mobilenet_fpn + mobilenetv3_small@128 k=8", "mobilenet_fpn",
     "mobilenetv3_small", 640, 480, 8, 128),
    ("CPU 折中档 mobilenet_fpn + mobilenetv3_small@128 k=16", "mobilenet_fpn",
     "mobilenetv3_small", 640, 480, 16, 128),
]

CANDIDATE_SWEEP = [1, 4, 8, 16, 32]


def run_all(*, iters: int = 12, warmup: int = 3, threads: int = 4,
            candidate_sweep: bool = True, repeats: int = 1,
            order: str = "grouped") -> dict:
    if threads > 0:
        torch.set_num_threads(threads)
    if repeats < 1:
        raise ValueError("repeats 必须 ≥ 1")

    built = {det: _build_detector(det) for det in ("mobilenet_fpn", "resnet50_fpn_v2")}
    classes = {cls: _build_classifier(cls) for cls in {c[2] for c in COMBOS}}

    buckets: dict[str, list[dict]] = {name: [] for name, *_ in COMBOS}
    for _, name, combo in order_items(COMBOS, repeats, order=order, key=lambda c: c[0]):
        _, det, cls, w, h, k, crop = combo
        result = run_combo(name, built[det], classes[cls], width=w, height=h, k=k,
                           crop_size=crop, iters=iters, warmup=warmup)
        buckets[name].append(result.as_dict())

    sweep = []
    if candidate_sweep:
        det = _build_detector("mobilenet_fpn")
        cls = _build_classifier("efficientnet_b0")
        sweep_buckets: dict[str, list[dict]] = {f"候选数 k={k}": [] for k in CANDIDATE_SWEEP}
        items = [(f"候选数 k={k}", k) for k in CANDIDATE_SWEEP]
        for _, name, item in order_items(items, repeats, order=order, key=lambda c: c[0]):
            result = run_combo(name, det, cls, width=640, height=480,
                               k=item[1], iters=iters, warmup=warmup)
            sweep_buckets[name].append(result.as_dict())
        sweep = [merge_repeats(sweep_buckets[name]) for name in sweep_buckets]

    return {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "machine": {
            "platform": platform.platform(),
            "processor": platform.processor(),
            "torch": torch.__version__,
            "threads": torch.get_num_threads(),
        },
        "repeats": repeats,
        "order": order,
        "combos": [merge_repeats(buckets[name]) for name in buckets],
        "candidate_sweep": sweep,
    }


def to_markdown(payload: dict) -> str:
    repeats = payload.get("repeats", 1)
    header = ("| 组合 | 分辨率 | 候选数 | 预处理 P95 | 检测 P95 | 裁剪+分类 P95 | 端到端 P95 | 端到端 P99 |")
    rule = "|---|---|---|---|---|---|---|---|"
    if repeats > 1:
        header += " 跨轮离散 |"
        rule += "---|"
    lines = [header, rule]
    for row in payload["combos"]:
        line = (f"| {row['name']} | {row['resolution']} | {row['candidates']} "
                f"| {row['pre_ms']['p95']} | {row['det_ms']['p95']} | {row['cls_ms']['p95']} "
                f"| **{row['total_ms']['p95']}** | {row['total_ms']['p99']} |")
        if repeats > 1:
            line += f" {row['total_ms'].get('p95_spread_pct', '-')}% |"
        lines.append(line)
    if payload["candidate_sweep"]:
        extra = " 跨轮离散 |" if repeats > 1 else ""
        lines += ["", f"| 候选数 | 裁剪+分类 P95 | 端到端 P95 |{extra}",
                  f"|---|---|---|{'---|' if repeats > 1 else ''}"]
        for row in payload["candidate_sweep"]:
            line = (f"| k={row['candidates']} | {row['cls_ms']['p95']} "
                    f"| {row['total_ms']['p95']} |")
            if repeats > 1:
                line += f" {row['total_ms'].get('p95_spread_pct', '-')}% |"
            lines.append(line)
    tail = "（单位：ms，单图，batch=1 时延"
    if repeats > 1:
        mode = "同组合连跑" if payload.get("order", "grouped") == "grouped" else "轮次交替"
        tail += f"；每格为 {repeats} 轮{mode}的跨轮中位，离散 =（最大-最小）/中位"
    return "\n".join(lines) + "\n" + tail + "）"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="qc-cascade 边缘节拍压测")
    parser.add_argument("--iters", type=int, default=12)
    parser.add_argument("--warmup", type=int, default=3)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--repeats", type=int, default=1,
                        help="重复测量轮数；>1 时每格报跨轮中位与离散度（13 章测法纪律）")
    parser.add_argument("--order", choices=["grouped", "interleaved"], default="grouped",
                        help="grouped=同组合连跑 N 轮（默认，避免重组合把热/内存带进轻组合）；"
                             "interleaved=轮次正倒序交替（仅量级相当的一组才有意义）")
    parser.add_argument("--quick", action="store_true", help="冒烟：2 次迭代、不做候选数扫描")
    parser.add_argument("--out", default=None, help="JSON 输出路径")
    args = parser.parse_args(argv)

    iters = 2 if args.quick else args.iters
    payload = run_all(iters=iters, warmup=1 if args.quick else args.warmup,
                      threads=args.threads, candidate_sweep=not args.quick,
                      repeats=args.repeats, order=args.order)
    print(to_markdown(payload))

    out = Path(args.out) if args.out else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%dT%H%M%S}-cpu.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
