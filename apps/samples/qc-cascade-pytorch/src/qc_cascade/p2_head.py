"""P2 头变体与 800 输入的实测：填掉 10 章决策表里唯一没有数字的两格。

背景（10 章）：最小可表示短边 = 1.5 × stride × max(W,H) / imgsz。
- 提高输入尺寸（640 → 800）与降 stride（8 → 4，即加 P2 头）都能把阈值打下来；
- 但两者的代价不同：前者按面积增长算力，后者按候选数增长后处理。

本模块给出**实测**代价，并算清候选数：

    python -m qc_cascade.p2_head --sizes 640 800 --sizes 416

产物：每个 (size, 变体) 一行，含候选数与三档延迟（CPU fp32 / ORT int8 静态 / ORT-CUDA）。
导出约定与 yolox_s 一致：多输出 (P3, P4, P5[, P2])，形状 (B, 5+num_classes, H, W)。
"""

import argparse
import json
import tempfile
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import torch

from .yolox_s import YOLOXS, YOLOXSP2, candidate_count, count_params, min_resolvable_px

# 部署参考档：与 07/09 章同口径（CPU 4 线程；int8 静态量化）
CPU_THREADS = 4


def build(variant: str, *, num_classes: int = 1):
    return (YOLOXSP2(num_classes=num_classes).eval() if variant == "p2"
            else YOLOXS(num_classes=num_classes).eval())


def _images(size: int, n: int, seed: int = 1) -> np.ndarray:
    return np.random.default_rng(seed).standard_normal((n, 3, size, size)).astype(np.float32)


def _p95(samples: list) -> float:
    ordered = sorted(samples)
    idx = min(len(ordered) - 1, int(round(0.95 * (len(ordered) - 1))))
    return round(ordered[idx], 3)


def bench_torch(model, size: int, *, iters: int = 12, warmup: int = 3,
                threads: int = CPU_THREADS, rounds: int = 1) -> dict:
    torch.set_num_threads(threads)
    import time as _time

    x = torch.from_numpy(_images(size, 1, seed=1))
    runs = []
    with torch.no_grad():
        for _ in range(max(1, rounds)):
            for _ in range(warmup):
                model(x)
            samples = []
            for _ in range(iters):
                t0 = _time.perf_counter()
                model(x)
                samples.append((_time.perf_counter() - t0) * 1000)
            runs.append(_p95(samples))
    runs.sort()
    med = runs[len(runs) // 2]
    return {"threads": threads, "p95": med, "min": runs[0], "runs_ms": runs,
            "spread_pct": (round(100 * (max(runs) - min(runs)) / med, 1)
                           if len(runs) > 1 and med else None)}


def bench_ort(path: str, size: int, *, providers=None, iters: int = 12,
              warmup: int = 3, rounds: int = 1) -> dict:
    from .quantize import make_session, run_onnx_all

    sess = make_session(path, CPU_THREADS, providers=providers)
    x = _images(size, 1, seed=1)
    on_gpu = any("CUDA" in p for p in sess.get_providers())
    time_mod = __import__("time")
    runs = []
    for _ in range(max(1, rounds)):
        for _ in range(warmup):
            run_onnx_all(sess, x)
        samples = []
        for _ in range(iters):
            t0 = time_mod.perf_counter()
            run_onnx_all(sess, x)
            if on_gpu:
                torch.cuda.synchronize()
            samples.append((time_mod.perf_counter() - t0) * 1000)
        runs.append(_p95(samples))
    runs.sort()
    med = runs[len(runs) // 2]
    return {"providers": list(sess.get_providers()), "p95": med, "min": runs[0],
            "runs_ms": runs,
            "spread_pct": (round(100 * (max(runs) - min(runs)) / med, 1)
                           if len(runs) > 1 and med else None)}


def run(*, sizes=(640, 800), variants=("base", "p2"), num_classes: int = 1,
        iters: int = 12, camera: tuple = (1280, 960),
        quantize: bool = True, gpu: bool = True, rounds: int = 3) -> dict:
    """逐 (size, 变体) 测延迟与候选数；quantize/gpu 可关（无 onnxruntime / 无卡时）。"""
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        tmpdir = Path(tmp)
        for size in sizes:
            for variant in variants:
                torch.manual_seed(0)
                model = build(variant, num_classes=num_classes)
                params = count_params(model)
                strides = (4, 8, 16, 32) if variant == "p2" else (8, 16, 32)
                cands = candidate_count(size, strides)
                cpu = bench_torch(model, size, iters=iters, rounds=rounds)

                names = (["p2"] if variant == "p2" else []) + ["p3", "p4", "p5"]
                onnx_path = str(tmpdir / f"y{size}_{variant}.onnx")
                from .bench_det import export_detector

                export_detector(model, size, onnx_path, output_names=names)
                row = {
                    "size": size, "variant": variant, "params_m": round(params / 1e6, 2),
                    "strides": list(strides), "candidates": cands,
                    "min_resolvable_px": min_resolvable_px(camera, size, min(strides)),
                    "torch_cpu_fp32_ms": cpu["p95"],
                    "torch_cpu_fp32_min_ms": cpu.get("min"),
                    "torch_spread_pct": cpu.get("spread_pct"),
                }
                if quantize:
                    try:
                        from .quantize import (preprocess_for_quant,
                                               quantize_static_int8)
                        prepared = preprocess_for_quant(
                            onnx_path, str(tmpdir / f"y{size}_{variant}_pre.onnx"))
                        static = quantize_static_int8(
                            prepared, str(tmpdir / f"y{size}_{variant}_int8.onnx"),
                            _images(size, 8, seed=2))
                        int8 = bench_ort(static, size, iters=iters, rounds=rounds)
                        row["ort_int8_static_ms"] = int8["p95"]
                        row["ort_int8_static_min_ms"] = int8.get("min")
                        row["int8_spread_pct"] = int8.get("spread_pct")
                    except Exception as exc:  # noqa: BLE001 - 量化失败要如实记录
                        row["ort_int8_static_ms"] = None
                        row["int8_error"] = f"{type(exc).__name__}: {exc}"
                if gpu and torch.cuda.is_available():
                    try:
                        gpu_stats = bench_ort(
                            onnx_path, size, iters=iters, rounds=rounds,
                            providers=["CUDAExecutionProvider", "CPUExecutionProvider"],
                        )
                        row["ort_cuda_ms"] = gpu_stats["p95"]
                        row["ort_cuda_min_ms"] = gpu_stats.get("min")
                        row["cuda_spread_pct"] = gpu_stats.get("spread_pct")
                    except Exception as exc:  # noqa: BLE001
                        row["ort_cuda_ms"] = None
                        row["gpu_error"] = f"{type(exc).__name__}: {exc}"
                rows.append(row)
    return {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "camera": {"width": camera[0], "height": camera[1]},
        "machine": {"torch": torch.__version__, "cpu_threads": CPU_THREADS,
                    "gpu": (torch.cuda.get_device_name(0)
                            if torch.cuda.is_available() else None)},
        "rows": rows,
    }


def to_markdown(payload: dict) -> str:
    cam = payload["camera"]
    lines = [
        f"相机 {cam['width']}×{cam['height']}；最小可表示短边 = 1.5 × stride × "
        f"max(W,H) / imgsz",
        "",
        "| 输入 | 变体 | 参数量 | 候选数 | 最小可表示 | torch CPU fp32（min） | ORT int8 静态（min） | ORT-CUDA（min） |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in payload["rows"]:
        int8 = r.get("ort_int8_static_min_ms") or r.get("ort_int8_static_ms")
        cuda = r.get("ort_cuda_min_ms") or r.get("ort_cuda_ms")
        lines.append(
            f"| {r['size']} | {r['variant']} | {r['params_m']}M | **{r['candidates']}** | "
            f"{r['min_resolvable_px']} px | "
            f"{r.get('torch_cpu_fp32_min_ms') or r['torch_cpu_fp32_ms']} ms | "
            f"{'-' if int8 is None else f'{int8} ms'} | "
            f"{'-' if cuda is None else f'{cuda} ms'} |")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="800 输入与 P2 头实测")
    parser.add_argument("--sizes", type=int, nargs="+", default=[416, 640, 800])
    parser.add_argument("--variants", choices=["base", "p2", "both"], default="both")
    parser.add_argument("--camera", default="1280x960")
    parser.add_argument("--iters", type=int, default=12)
    parser.add_argument("--rounds", type=int, default=3, help="多轮取中位")
    parser.add_argument("--no-quantize", action="store_true")
    parser.add_argument("--no-gpu", action="store_true")
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)

    w, h = (int(v) for v in args.camera.lower().split("x"))
    variants = ("base", "p2") if args.variants == "both" else (args.variants,)
    payload = run(sizes=tuple(args.sizes), variants=variants, iters=args.iters,
                  camera=(w, h), quantize=not args.no_quantize, gpu=not args.no_gpu,
                  rounds=args.rounds)
    print(to_markdown(payload))

    out = Path(args.out) if args.out else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%d}-p2-head.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
