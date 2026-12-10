"""检测段 ONNX 试点：单阶段（YOLOX-S 规模）× torch / ORT fp32 / int8 的时延对比。

回答：把检测段从"两阶段 FasterRCNN（173.8 ms）"换成"单阶段 + ORT"能不能压到 50 ms 内。

用法：
    python -m qc_cascade.bench_det --quick
    python -m qc_cascade.bench_det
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
    make_session,
    preprocess_for_quant,
    quantize_dynamic_int8,
    quantize_static_int8,
    run_onnx_all,
)
from .yolox_s import YOLOXS, count_params

# 07 章实测：两阶段检测段（FasterRCNN-MobileNet-FPN @640）
BASELINE_TWO_STAGE_P95_MS = 173.8
TARGET_MS = 50.0


def random_images(n: int, size: int, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return rng.standard_normal((n, 3, size, size)).astype(np.float32)


def bench_torch_detector(model, image: np.ndarray, *, iters: int, warmup: int) -> dict:
    tensor = torch.from_numpy(image)
    with torch.no_grad():
        for _ in range(warmup):
            model(tensor)
        samples = []
        for _ in range(iters):
            start = time.perf_counter()
            model(tensor)
            samples.append((time.perf_counter() - start) * 1000)
    return summarize(samples)


def bench_ort_detector(session, image: np.ndarray, *, iters: int, warmup: int) -> dict:
    for _ in range(warmup):
        run_onnx_all(session, image)
    samples = []
    for _ in range(iters):
        start = time.perf_counter()
        run_onnx_all(session, image)
        samples.append((time.perf_counter() - start) * 1000)
    return summarize(samples)


def bench_postprocess(boxes: int = 8400, *, iters: int = 20, warmup: int = 3) -> dict:
    """解码后 NMS 的参考成本（图外操作，ONNX 里通常不放 NMS）。

    关键：YOLOX 类检测器的 NMS 必须在置信度阈值之后做。不做阈值直接对 8400 个
    原始预测跑 NMS，后处理会比模型本身还贵。
    """
    from torchvision.ops import nms

    torch.manual_seed(0)
    xy = torch.rand(boxes, 2) * 600
    wh = torch.rand(boxes, 2) * 80 + 4
    xyxy = torch.cat([xy, xy + wh], dim=1)
    scores = torch.rand(boxes)
    for _ in range(warmup):
        nms(xyxy, scores, 0.45)
    samples = []
    for _ in range(iters):
        start = time.perf_counter()
        nms(xyxy, scores, 0.45)
        samples.append((time.perf_counter() - start) * 1000)
    return summarize(samples)


def export_detector(model, size: int, out_path: str, opset: int = 17) -> str:
    model.eval()
    dummy = torch.randn(1, 3, size, size)
    names = ["p3", "p4", "p5"]
    with torch.no_grad():
        torch.onnx.export(
            model, dummy, out_path, opset_version=opset,
            input_names=["image"], output_names=names,
            dynamic_axes={"image": {0: "batch"}, names[0]: {0: "batch"},
                          names[1]: {0: "batch"}, names[2]: {0: "batch"}},
            dynamo=False,
        )
    return out_path


def run_pilot(*, iters: int = 10, warmup: int = 2, threads: int = 4,
              sizes=(640, 416), num_classes: int = 1) -> dict:
    torch.set_num_threads(threads)
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        tmpdir = Path(tmp)
        for size in sizes:
            torch.manual_seed(0)
            model = YOLOXS(num_classes=num_classes).eval()
            params = count_params(model)
            fp32 = export_detector(model, size, str(tmpdir / f"yoloxs_{size}.onnx"))
            prepared = preprocess_for_quant(fp32, str(tmpdir / f"yoloxs_{size}_pre.onnx"))
            dyn = quantize_dynamic_int8(prepared, str(tmpdir / f"yoloxs_{size}_dyn.onnx"))
            static = quantize_static_int8(prepared, str(tmpdir / f"yoloxs_{size}_static.onnx"),
                                          random_images(8, size, seed=2))
            image = random_images(1, size, seed=1)

            torch_stats = bench_torch_detector(model, image, iters=iters, warmup=warmup)
            row = {
                "model": "yolox_s_scale",
                "size": size,
                "params_m": round(params / 1e6, 2),
                "torch_fp32_ms": torch_stats["p95"],
            }
            for variant, path in (("ort_fp32", fp32), ("ort_int8_dynamic", dyn),
                                  ("ort_int8_static", static)):
                session = make_session(path, threads)
                row[f"{variant}_ms"] = bench_ort_detector(session, image, iters=iters,
                                                          warmup=warmup)["p95"]
            row["under_50ms"] = bool(row["ort_fp32_ms"] <= TARGET_MS)
            row["speedup_vs_two_stage"] = round(BASELINE_TWO_STAGE_P95_MS / row["ort_fp32_ms"], 2)
            rows.append(row)
    return {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "machine": {"platform": platform.platform(), "torch": torch.__version__,
                    "threads": torch.get_num_threads(), "onnxruntime": _ort_version()},
        "baseline_two_stage_p95_ms": BASELINE_TWO_STAGE_P95_MS,
        "target_ms": TARGET_MS,
        "rows": rows,
        "postprocess_nms_p95_ms": {str(n): bench_postprocess(n)["p95"] for n in (8400, 1000, 300)},
    }


def _ort_version() -> str:
    import onnxruntime as ort

    return ort.__version__


def to_markdown(payload: dict) -> str:
    lines = ["| 模型 | 输入 | 参数量 | torch fp32 | ORT fp32 | int8 动态 | int8 静态 | 是否 < 50 ms | 相对两阶段 |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in payload["rows"]:
        lines.append(
            f"| {r['model']} | {r['size']} | {r['params_m']}M | {r['torch_fp32_ms']} "
            f"| **{r['ort_fp32_ms']}** | {r['ort_int8_dynamic_ms']} | {r['ort_int8_static_ms']} "
            f"| {'✅' if r['under_50ms'] else '❌'} | {r['speedup_vs_two_stage']}× |")
    lines.append("")
    nms = payload["postprocess_nms_p95_ms"]
    lines.append(f"图外 NMS P95：8400 候选 {nms['8400']} ms / 1000 候选 {nms['1000']} ms / 300 候选 {nms['300']} ms；"
                 f"对照基线：两阶段检测段 {payload['baseline_two_stage_p95_ms']} ms，目标 {payload['target_ms']} ms。")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="检测段 ONNX 试点")
    parser.add_argument("--iters", type=int, default=10)
    parser.add_argument("--warmup", type=int, default=2)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)

    payload = run_pilot(iters=2 if args.quick else args.iters,
                        warmup=1 if args.quick else args.warmup,
                        threads=args.threads,
                        sizes=(640,) if args.quick else (640, 416))
    print(to_markdown(payload))
    out = Path(args.out) if args.out else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%d}-detector-onnx.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
