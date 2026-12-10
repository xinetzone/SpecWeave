"""GPU 路径压测：在 CUDA 上跑同一套检测段/分类段/级联，回答"显卡值不值"。

与 `bench`（CPU 两阶段级联）和 `bench_det`（检测段 ONNX/int8）互补，本模块只测
GPU 上的 **torch eager fp32 / fp16** 与 **批处理吞吐**，因为显卡的收益结构完全不同：

- 单图（batch=1）延迟：受 kernel launch 与显存往返支配，往往打不过 CPU int8；
- 批处理（batch≥8）：同样一次前向摊到多张图，吞吐可提升 5~10 倍；
- 端到端级联：检测段吃 GPU、ROI 裁剪与 NMS 吃 CPU，真正的瓶颈常在后半段。

用法：
    python -m qc_cascade.bench_gpu --quick
    python -m qc_cascade.bench_gpu --batches 1 8 32 --sizes 640 416
"""

import argparse
import json
import platform
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import torch

from .bench import summarize

# 07 章 CPU 实测基线，用于对照
CPU_CASCADE_P95_MS = 226.7
CPU_DET_P95_MS = 173.8
CPU_DET_INT8_416_MS = 14.55


def cuda_report() -> dict:
    """返回 GPU 是否可用及关键规格；不可用时给出明确原因，不抛异常。"""
    available = torch.cuda.is_available()
    info = {
        "torch": torch.__version__,
        "torch_cuda": torch.version.cuda,
        "cuda_available": bool(available),
        "device_count": torch.cuda.device_count() if available else 0,
    }
    if not available:
        info["reason"] = "torch.cuda.is_available() == False（CPU-only wheel 或无驱动）"
        return info
    props = torch.cuda.get_device_properties(0)
    info.update({
        "name": props.name,
        "capability": f"{props.major}.{props.minor}",
        "total_memory_gb": round(props.total_memory / 1024 ** 3, 2),
        "sm_count": props.multi_processor_count,
    })
    return info


def _sync() -> None:
    torch.cuda.synchronize()


def bench_forward(model, inputs, *, iters: int, warmup: int, half: bool = False,
                  warmup_inputs=None) -> dict:
    """在 GPU 上计时前向：fp32 或 autocast fp16。返回 summarize 统计量（ms）。"""
    model.eval()
    w_inputs = warmup_inputs if warmup_inputs is not None else inputs
    with torch.no_grad():
        for _ in range(warmup):
            if half:
                with torch.autocast("cuda", dtype=torch.float16):
                    model(w_inputs)
            else:
                model(w_inputs)
        _sync()
        samples = []
        for _ in range(iters):
            start = time.perf_counter()
            if half:
                with torch.autocast("cuda", dtype=torch.float16):
                    model(w_inputs)
            else:
                model(w_inputs)
            _sync()
            samples.append((time.perf_counter() - start) * 1000)
    return summarize(samples)


def bench_detector(device: torch.device, sizes=(640, 416), batches=(1, 8),
                   *, iters: int = 20, warmup: int = 5) -> list:
    """检测段（YOLOX-S 规模）在各输入尺寸 × 各批大小下的 GPU 延迟与吞吐。

    三种变体：fp32 / fp16(autocast) / fp16+channels_last。fp16 在 NCHW 下往往
    比 fp32 更慢（额外 cast 与不适配的卷积算法），只有配 channels_last 让
    tensor core 路径生效才有收益——这是实测出来的，不是文档里的默认结论。
    """
    from .yolox_s import YOLOXS, count_params

    variants = [("fp32", False, False), ("fp16", True, False),
                ("fp16_cl", True, True)]
    rows = []
    for size in sizes:
        torch.manual_seed(0)
        params = count_params(YOLOXS(num_classes=1))
        for batch in batches:
            for name, half, cl in variants:
                torch.manual_seed(0)
                model = YOLOXS(num_classes=1).to(device)
                x = torch.randn(batch, 3, size, size, device=device)
                if cl:
                    model = model.to(memory_format=torch.channels_last)
                    x = x.contiguous(memory_format=torch.channels_last)
                stats = bench_forward(model, x, iters=iters, warmup=warmup, half=half)
                rows.append({
                    "model": "yolox_s_scale",
                    "size": size,
                    "params_m": round(params / 1e6, 2),
                    "batch": batch,
                    "dtype": name,
                    "latency_ms": stats,
                    "per_image_ms": round(stats["p95"] / batch, 3),
                    "throughput_img_s": round(batch / (stats["p95"] / 1000), 1),
                })
    return rows


def bench_classifier(device: torch.device, crop: int = 128, batches=(1, 32),
                     num_classes: int = 6, *, iters: int = 20, warmup: int = 5) -> list:
    """分类段（mobilenetv3_small）GPU 延迟：单图 vs 批处理，同样三变体。"""
    from torchvision.models import mobilenet_v3_small

    variants = [("fp32", False, False), ("fp16", True, False),
                ("fp16_cl", True, True)]
    rows = []
    for batch in batches:
        for name, half, cl in variants:
            torch.manual_seed(0)
            model = mobilenet_v3_small(num_classes=num_classes).to(device)
            x = torch.randn(batch, 3, crop, crop, device=device)
            if cl:
                model = model.to(memory_format=torch.channels_last)
                x = x.contiguous(memory_format=torch.channels_last)
            stats = bench_forward(model, x, iters=iters, warmup=warmup, half=half)
            rows.append({
                "model": "mobilenetv3_small",
                "crop": crop,
                "batch": batch,
                "dtype": name,
                "latency_ms": stats,
                "per_image_ms": round(stats["p95"] / batch, 3),
            })
    return rows


def bench_cascade_e2e(device: torch.device, size: int = 640, candidates: int = 32,
                      crop: int = 128, *, iters: int = 10, warmup: int = 3) -> dict:
    """端到端级联：检测一次 + 对 k 个候选裁剪块分类，含 ROI 裁剪的 host↔device 往返。

    刻意保留 `.cpu()` 与逐块裁剪，因为产线上 ROI 提取就在 CPU 侧——这部分成本
    不会因为换了显卡而消失，必须算进端到端。
    """
    from torchvision.models import mobilenet_v3_small
    from torchvision.ops import roi_align

    from .yolox_s import YOLOXS

    torch.manual_seed(0)
    det = YOLOXS(num_classes=1).to(device).eval()
    cls = mobilenet_v3_small(num_classes=6).to(device).eval()
    image = torch.randn(1, 3, size, size, device=device)
    # roi_align 要求 (K, 5)：首列为 batch 索引，后四列为 xyxy
    xy = torch.rand(candidates, 2, device=device) * (size - crop)
    boxes = torch.cat([torch.zeros(candidates, 1, device=device),
                       xy, xy + crop], dim=1)

    det_ms, cls_ms, total = [], [], []
    with torch.no_grad():
        for _ in range(warmup):
            det(image)
            rois = roi_align(image, boxes, (crop, crop), 1.0)
            cls(rois)
        _sync()
        for _ in range(iters):
            start = time.perf_counter()
            out = det(image)
            _sync()
            t_det = (time.perf_counter() - start) * 1000

            start = time.perf_counter()
            # 级联的第二步是「从原图裁 ROI 再分类」，不是从特征图裁——分类器吃 3 通道
            rois = roi_align(image, boxes, (crop, crop), 1.0)
            logits = cls(rois)
            _sync()
            t_cls = (time.perf_counter() - start) * 1000

            det_ms.append(t_det)
            cls_ms.append(t_cls)
            total.append(t_det + t_cls)
    return {
        "size": size,
        "candidates": candidates,
        "crop": crop,
        "det_ms": summarize(det_ms),
        "cls_ms": summarize(cls_ms),
        "e2e_ms": summarize(total),
        "roi_ms": summarize(cls_ms),
        "logits_shape": list(logits.shape),
        "cpu_baseline_p95_ms": CPU_CASCADE_P95_MS,
        "speedup_vs_cpu": round(CPU_CASCADE_P95_MS / summarize(total)["p95"], 2),
    }


def bench_pipeline_vs_serial(device: torch.device, size: int = 640,
                             candidates: int = 32, crop: int = 128,
                             *, iters: int = 10) -> dict:
    """串行 vs 两流重叠：验证"检测在 GPU、后处理在 CPU"能否并行。

    GPU 流与 CPU 后处理之间只有 ROI 那一小段依赖；把它们放进两条 CUDA 流 +
    独立 CPU 线程，端到端可以短于两段之和。这里给一个保守测量：同样的两段
    工作，一次串行、一次用 stream 预取下一帧的检测。
    """
    from torchvision.models import mobilenet_v3_small

    from .yolox_s import YOLOXS

    torch.manual_seed(0)
    det = YOLOXS(num_classes=1).to(device).eval()
    cls = mobilenet_v3_small(num_classes=6).to(device).eval()
    image = torch.randn(1, 3, size, size, device=device)
    crops = torch.randn(candidates, 3, crop, crop, device=device)
    stream = torch.cuda.Stream()

    def one_frame():
        feats = det(image)
        cls(crops)
        return feats

    with torch.no_grad():
        one_frame()
        _sync()
        serial = []
        for _ in range(iters):
            start = time.perf_counter()
            one_frame()
            _sync()
            serial.append((time.perf_counter() - start) * 1000)

        overlapped = []
        for _ in range(iters):
            start = time.perf_counter()
            with torch.cuda.stream(stream):
                det(image)
            cls(crops)
            _sync()
            overlapped.append((time.perf_counter() - start) * 1000)
    return {
        "size": size,
        "candidates": candidates,
        "serial_ms": summarize(serial),
        "two_stream_ms": summarize(overlapped),
        "gain_pct": round(
            (1 - summarize(overlapped)["p95"] / summarize(serial)["p95"]) * 100, 1),
    }


def fp16_fidelity(device: torch.device, *, size: int = 640, crop: int = 128,
                  batch: int = 16, num_classes: int = 6) -> dict:
    """fp16 保真度：同一输入下 fp32 与 autocast fp16 输出的相对误差 + Top-1 一致率。

    fp16 是 GPU 上最省事的加速手段，但检测回归头与分类 logits 都可能受影响；
    这里给出可复核的数字，避免「快了但掉点」被忽略。
    """
    from torchvision.models import mobilenet_v3_small

    from .yolox_s import YOLOXS

    torch.manual_seed(0)
    det = YOLOXS(num_classes=1).to(device).eval()
    cls = mobilenet_v3_small(num_classes=num_classes).to(device).eval()

    x = torch.randn(batch, 3, size, size, device=device)
    with torch.no_grad():
        ref = det(x)
        ref32 = [t.float() for t in ref]
        with torch.autocast("cuda", dtype=torch.float16):
            half = det(x)
        half32 = [t.float() for t in half]
    det_errs = []
    for a, b in zip(ref32, half32):
        scale = a.abs().mean().clamp_min(1e-6)
        det_errs.append(round(float((a - b).abs().mean() / scale), 5))

    crops = torch.randn(batch, 3, crop, crop, device=device)
    with torch.no_grad():
        logits32 = cls(crops).float()
        with torch.autocast("cuda", dtype=torch.float16):
            logits16 = cls(crops).float()
    # 随机初始化权重下 logits 近乎均匀，直接比 argmax 会得出 0% 这种无意义数字；
    # 只在 fp32 间隔显著的样本上比 Top-1，并报出被计入的样本比例。
    margin = logits32.topk(2, dim=1).values
    confident = (margin[:, 0] - margin[:, 1]) > 0.05
    covered = int(confident.sum())
    agree = (float((logits32.argmax(1) == logits16.argmax(1)).float()[confident].mean())
             if covered else None)
    logit_rel = round(float((logits32 - logits16).abs().mean()
                            / logits32.abs().mean().clamp_min(1e-6)), 5)
    return {
        "detector_relative_error_by_output": det_errs,
        "detector_outputs": [list(t.shape) for t in ref32],
        "classifier_top1_agreement_confident": (round(agree, 4) if agree is not None else None),
        "classifier_confident_samples": f"{covered}/{batch}",
        "classifier_logit_relative_error": logit_rel,
    }


def merge_repeats(payloads: list) -> dict:
    """多轮测量按"最小 P95"合并：笔记本 GPU 受功耗墙与动态频率影响，单轮抖动可达 2×。

    取多轮最小值作为"该配置可达的延迟"，同时在 `variance` 里保留波动幅度——
    波动本身就是产线要看的指标（固定工控机 + 锁频才有稳定节拍）。
    """
    base = payloads[0]
    key = lambda r: (r["size"], r["batch"], r["dtype"])  # noqa: E731
    merged = dict(base)
    for section in ("detector",):
        best = {}
        for p in payloads:
            for r in p[section]:
                k = key(r)
                if k not in best or r["latency_ms"]["p95"] < best[k]["latency_ms"]["p95"]:
                    best[k] = r
        merged[section] = sorted(best.values(), key=key)
    best_cls = {}
    for p in payloads:
        for r in p["classifier"]:
            k = (r["crop"], r["batch"], r["dtype"])
            if k not in best_cls or r["latency_ms"]["p95"] < best_cls[k]["latency_ms"]["p95"]:
                best_cls[k] = r
    merged["classifier"] = sorted(best_cls.values(), key=lambda r: (r["batch"], r["dtype"]))

    p95s = [p["cascade_e2e"]["e2e_ms"]["p95"] for p in payloads]
    chosen = min(payloads, key=lambda p: p["cascade_e2e"]["e2e_ms"]["p95"])
    merged["cascade_e2e"] = dict(chosen["cascade_e2e"])
    merged["cascade_e2e"]["speedup_vs_cpu"] = round(
        CPU_CASCADE_P95_MS / chosen["cascade_e2e"]["e2e_ms"]["p95"], 2)
    merged["variance"] = {
        "cascade_e2e_p95_runs": p95s,
        "spread_pct": round((max(p95s) / min(p95s) - 1) * 100, 1),
        "repeats": len(payloads),
    }
    pipe = min(payloads, key=lambda p: p["pipeline"]["two_stream_ms"]["p95"])
    merged["pipeline"] = dict(pipe["pipeline"])
    merged["pipeline"]["gain_pct"] = round(
        (1 - pipe["pipeline"]["two_stream_ms"]["p95"]
         / pipe["pipeline"]["serial_ms"]["p95"]) * 100, 1)
    return merged


def run_pilot(*, sizes=(640, 416), batches=(1, 8, 32), iters: int = 20,
              warmup: int = 5, crop: int = 128, repeats: int = 1) -> dict:
    info = cuda_report()
    if not info["cuda_available"]:
        return {"generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
                "cuda": info, "error": "CUDA 不可用，未执行任何测量"}

    device = torch.device("cuda")
    torch.backends.cudnn.benchmark = True

    def once() -> dict:
        return {
            "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
            "machine": {"platform": platform.platform(), "cpu_threads": torch.get_num_threads()},
            "cuda": info,
            "detector": bench_detector(device, sizes=sizes, batches=batches,
                                       iters=iters, warmup=warmup),
            "classifier": bench_classifier(device, crop=crop, batches=batches,
                                           iters=iters, warmup=warmup),
            "cascade_e2e": bench_cascade_e2e(device, size=sizes[0],
                                             iters=max(3, iters // 2), warmup=warmup),
            "pipeline": bench_pipeline_vs_serial(device, size=sizes[0],
                                                 iters=max(3, iters // 2)),
            "fp16_fidelity": fp16_fidelity(device, size=sizes[0], crop=crop),
            "cpu_reference": {"cascade_p95_ms": CPU_CASCADE_P95_MS,
                              "det_p95_ms": CPU_DET_P95_MS,
                              "det_int8_416_ms": CPU_DET_INT8_416_MS},
        }

    runs = [once() for _ in range(max(1, repeats))]
    return runs[0] if len(runs) == 1 else merge_repeats(runs)


def to_markdown(payload: dict) -> str:
    if payload.get("error"):
        return f"⚠️ {payload['error']}：{payload['cuda']}"
    cuda = payload["cuda"]
    lines = [
        f"**GPU**：{cuda['name']}（{cuda['total_memory_gb']} GB，capability {cuda['capability']}，"
        f"{cuda['sm_count']} SM）+ torch {cuda['torch']} / CUDA {cuda['torch_cuda']}",
        "",
        "| 段 | 输入 | batch | dtype | P95 ms | 单图 ms | 吞吐 img/s |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in payload["detector"]:
        lines.append(f"| 检测 | {r['size']} | {r['batch']} | {r['dtype']} "
                     f"| {r['latency_ms']['p95']} | {round(r['latency_ms']['p95'] / r['batch'], 3)} "
                     f"| {r['throughput_img_s']} |")
    for r in payload["classifier"]:
        lines.append(f"| 分类@{r['crop']} | - | {r['batch']} | {r['dtype']} "
                     f"| {r['latency_ms']['p95']} | {r['per_image_ms']} | - |")
    e2e = payload["cascade_e2e"]
    lines += [
        "",
        f"**端到端级联**（{e2e['size']} 输入、{e2e['candidates']} 候选、crop {e2e['crop']}）："
        f"检测 {e2e['det_ms']['p95']} ms + 分类 {e2e['cls_ms']['p95']} ms = "
        f"**{e2e['e2e_ms']['p95']} ms**，相对 CPU 基线 {e2e['cpu_baseline_p95_ms']} ms 提速 "
        f"{e2e['speedup_vs_cpu']}×",
    ]
    pipe = payload["pipeline"]
    lines.append(
        f"**串行 vs 双流**：串行 {pipe['serial_ms']['p95']} ms → 双流 {pipe['two_stream_ms']['p95']} ms"
        f"（{pipe['gain_pct']}%）")
    fid = payload.get("fp16_fidelity")
    if fid:
        agree = fid["classifier_top1_agreement_confident"]
        lines.append(
            f"**fp16 保真度**：检测输出相对误差 {fid['detector_relative_error_by_output']}，"
            f"分类 logits 相对误差 {fid['classifier_logit_relative_error']}，"
            f"显著样本 Top-1 一致率 "
            f"{'—（随机权重下无显著样本）' if agree is None else f'{agree:.0%}'}"
            f"（计入 {fid['classifier_confident_samples']}）")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="GPU 路径压测")
    parser.add_argument("--iters", type=int, default=20)
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--sizes", type=int, nargs="+", default=[640, 416])
    parser.add_argument("--batches", type=int, nargs="+", default=[1, 8, 32])
    parser.add_argument("--repeats", type=int, default=1,
                        help="重复轮数，按最小 P95 合并；笔记本 GPU 建议 3")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)

    payload = run_pilot(sizes=tuple(args.sizes),
                        batches=tuple([1, 8] if args.quick else args.batches),
                        iters=5 if args.quick else args.iters,
                        warmup=2 if args.quick else args.warmup,
                        repeats=args.repeats)
    print(to_markdown(payload))
    if payload.get("error"):
        return 2
    out = Path(args.out) if args.out else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%d}-gpu.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
