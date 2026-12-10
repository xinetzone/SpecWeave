"""int8 试点：分类段在 k≤8、crop=128 下的延迟与量化保真度。

回答两个问题：
1. 分类段 int8 能把 07 章里 51 ms（k=32/224）压到多少？
2. 压完之后端到端还差多少——差的部分只能由检测段负责。

用法：
    python -m qc_cascade.bench_ort --quick
    python -m qc_cascade.bench_ort
"""

import argparse
import json
import platform
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import torch

from .bench import summarize
from .quantize import (
    export_classifier,
    fidelity_report,
    make_session,
    preprocess_for_quant,
    quantize_dynamic_int8,
    quantize_static_int8,
    run_onnx,
)

# 07 章实测的检测段 P95（int8 试点不改检测段，直接引用，避免重复压测）
DETECTOR_P95_MS = 173.8


def make_crops(n: int, crop_size: int, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return rng.standard_normal((n, 3, crop_size, crop_size)).astype(np.float32)


def _build_classifier(name: str, num_classes: int = 6):
    from torchvision import models

    factories = {
        "mobilenetv3_small": models.mobilenet_v3_small,
        "efficientnet_b0": models.efficientnet_b0,
    }
    if name not in factories:
        raise ValueError(f"未登记的分类骨干：{name}")
    model = factories[name](weights=None)
    head = getattr(model, "classifier", None)
    if head is not None:
        model.classifier[-1] = torch.nn.Linear(head[-1].in_features, num_classes)
    else:
        model.fc = torch.nn.Linear(model.fc.in_features, num_classes)
    return model.eval()


def bench_torch(model, crops: np.ndarray, *, iters: int, warmup: int) -> dict:
    tensor = torch.from_numpy(crops)
    with torch.no_grad():
        for _ in range(warmup):
            model(tensor)
        samples = []
        for _ in range(iters):
            start = time.perf_counter()
            model(tensor)
            samples.append((time.perf_counter() - start) * 1000)
    return summarize(samples)


def bench_session(session, crops: np.ndarray, *, iters: int, warmup: int) -> dict:
    for _ in range(warmup):
        run_onnx(session, crops)
    samples = []
    for _ in range(iters):
        start = time.perf_counter()
        run_onnx(session, crops)
        samples.append((time.perf_counter() - start) * 1000)
    return summarize(samples)


def run_pilot(*, iters: int = 15, warmup: int = 3, threads: int = 4,
              ks=(1, 4, 8), crops_sizes=(128, 224),
              backbones=("mobilenetv3_small", "efficientnet_b0"),
              repeats: int = 1) -> dict:
    if repeats < 1:
        raise ValueError("repeats 必须 ≥ 1")
    torch.set_num_threads(threads)
    rows = []
    fidelity = []
    with tempfile.TemporaryDirectory() as tmp:
        tmpdir = Path(tmp)
        for backbone in backbones:
            for crop_size in crops_sizes:
                model = _build_classifier(backbone)
                fp32 = export_classifier(model, crop_size=crop_size,
                                         out_path=str(tmpdir / f"{backbone}_{crop_size}_fp32.onnx"))
                prepared = preprocess_for_quant(
                    fp32, str(tmpdir / f"{backbone}_{crop_size}_pre.onnx"))
                dyn = quantize_dynamic_int8(prepared, str(tmpdir / f"{backbone}_{crop_size}_dyn.onnx"))
                calib = make_crops(32, crop_size, seed=1)
                static = quantize_static_int8(prepared, str(tmpdir / f"{backbone}_{crop_size}_static.onnx"),
                                              calib)
                sessions = {
                    "ort_fp32": make_session(fp32, threads),
                    "ort_int8_dynamic": make_session(dyn, threads),
                    "ort_int8_static": make_session(static, threads),
                }
                # 交替测量：轮次正/倒序，且同一轮内变体顺序也翻转，
                # 避免"某个变体总在最后跑"吃掉后段降频（13 章测法陷阱一）。
                variants = ["torch_fp32", "ort_fp32", "ort_int8_dynamic", "ort_int8_static"]
                buckets = {k: {v: [] for v in variants} for k in ks}
                refs: dict[int, np.ndarray] = {}
                for round_index, k, item in _interleave(ks, repeats):
                    crops = make_crops(k, crop_size, seed=k)
                    order = variants if round_index % 2 == 0 else list(reversed(variants))
                    for variant in order:
                        if variant == "torch_fp32":
                            stats = bench_torch(model, crops, iters=iters, warmup=warmup)
                        else:
                            stats = bench_session(sessions[variant], crops,
                                                  iters=iters, warmup=warmup)
                        buckets[k][variant].append(stats["p95"])

                for k in ks:
                    crops = make_crops(k, crop_size, seed=k)
                    ref_logits = run_onnx(sessions["ort_fp32"], crops)
                    refs[k] = ref_logits
                    torch_agg = merge_p95(buckets[k]["torch_fp32"])
                    row = {
                        "backbone": backbone,
                        "crop": crop_size,
                        "k": k,
                        "rounds": len(buckets[k]["torch_fp32"]),
                        "torch_fp32_batch_ms": torch_agg["median"],
                        "torch_fp32_per_image_ms": round(torch_agg["median"] / k, 3),
                        "torch_fp32_spread_pct": torch_agg["spread_pct"],
                        "end_to_end_projection_ms": round(DETECTOR_P95_MS + torch_agg["median"], 1),
                    }
                    for variant in variants[1:]:
                        agg = merge_p95(buckets[k][variant])
                        row[f"{variant}_batch_ms"] = agg["median"]
                        row[f"{variant}_per_image_ms"] = round(agg["median"] / k, 3)
                        row[f"{variant}_spread_pct"] = agg["spread_pct"]
                        if variant != "ort_fp32":
                            rep = fidelity_report(ref_logits, run_onnx(sessions[variant], crops))
                            fidelity.append({"backbone": backbone, "crop": crop_size,
                                             "k": k, "variant": variant, **rep})
                    rows.append(row)
    return {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "machine": {"platform": platform.platform(), "torch": torch.__version__,
                    "threads": torch.get_num_threads(), "onnxruntime": _ort_version()},
        "repeats": repeats,
        "detector_p95_ms_reference": DETECTOR_P95_MS,
        "rows": rows,
        "fidelity": fidelity,
    }


def _interleave(items, repeats: int):
    """(轮次, 键, 条目) 的交替序列；复用 bench.interleaved 的同一规则。"""
    from .bench import interleaved

    for round_index, key, item in interleaved(items, repeats, key=lambda x: x):
        yield round_index, key, item


def merge_p95(values) -> dict:
    from .bench import summarize_rounds

    return summarize_rounds(values)


def _ort_version() -> str:
    import onnxruntime as ort

    return ort.__version__


def to_markdown(payload: dict) -> str:
    repeats = payload.get("repeats", 1)
    head = "| 骨干 | crop | k | torch fp32 | ORT fp32 | ORT int8 动态 | ORT int8 静态 | 端到端投影 |"
    rule = "|---|---|---|---|---|---|---|---|"
    if repeats > 1:
        head += " int8 静态离散 |"
        rule += "---|"
    lines = [head, rule]
    for r in payload["rows"]:
        line = (f"| {r['backbone']} | {r['crop']} | {r['k']} "
                f"| {r['torch_fp32_batch_ms']} | {r['ort_fp32_batch_ms']} "
                f"| {r['ort_int8_dynamic_batch_ms']} | {r['ort_int8_static_batch_ms']} "
                f"| **{r['end_to_end_projection_ms']}** |")
        if repeats > 1:
            line += f" {r.get('ort_int8_static_spread_pct', '-')}% |"
        lines.append(line)
    lines += ["", "| 骨干 | crop | k | 变体 | argmax 一致率 | 最大 logits 偏移 | 最大概率偏移 |",
              "|---|---|---|---|---|---|---|"]
    for f in payload["fidelity"]:
        lines.append(f"| {f['backbone']} | {f['crop']} | {f['k']} | {f['variant']} "
                     f"| {f['argmax_agreement']} | {f['max_logit_abs_diff']} | {f['max_prob_abs_diff']} |")
    tail = "（单位：ms，batch=k 的整块前向；端到端投影 = 检测段 173.8 ms + 分类段"
    if repeats > 1:
        tail += f"；每格为 {repeats} 轮交替测量的跨轮中位"
    return "\n".join(lines) + "\n" + tail + "）"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="分类段 int8 试点")
    parser.add_argument("--iters", type=int, default=15)
    parser.add_argument("--warmup", type=int, default=3)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--repeats", type=int, default=1,
                        help="交替测量轮数；>1 时每格报跨轮中位与离散度")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)

    payload = run_pilot(iters=2 if args.quick else args.iters,
                        warmup=1 if args.quick else args.warmup,
                        threads=args.threads,
                        ks=(1, 8) if args.quick else (1, 4, 8),
                        crops_sizes=(128,) if args.quick else (128, 224),
                        repeats=args.repeats)
    print(to_markdown(payload))
    out = Path(args.out) if args.out else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%d}-classifier-int8.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
