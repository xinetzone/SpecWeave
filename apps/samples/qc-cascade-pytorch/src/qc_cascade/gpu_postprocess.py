"""GPU 上的后处理成本：NMS 预筛、设备端/主机端 NMS、多流吞吐。

回答三个上一轮没测的问题：

1. 26.3 ms 的端到端里，NMS 到底占多少（11 章只测了 CPU 上的 NMS）；
2. 置信度预筛放在 GPU 上做，能把 NMS 成本压到多少；
3. 多路相机并行时，8 GB 显存能换到多少聚合吞吐。

用法：
    python -m qc_cascade.gpu_postprocess --candidates 8400 1000 300
    python -m qc_cascade.gpu_postprocess --streams 1 2 4
"""

import argparse
import json
import time
from datetime import UTC, datetime
from pathlib import Path

import torch

from .bench import summarize


def _sync() -> None:
    torch.cuda.synchronize()


def make_candidates(n: int, size: int = 640, seed: int = 0) -> tuple:
    """造 n 个候选框与置信度（模拟 YOLOX 解码后的原始输出）。"""
    g = torch.Generator(device="cuda").manual_seed(seed)
    xy = torch.rand(n, 2, device="cuda", generator=g) * (size - 40)
    wh = torch.rand(n, 2, device="cuda", generator=g) * 36 + 4
    boxes = torch.cat([xy, xy + wh], dim=1)
    scores = torch.rand(n, device="cuda", generator=g)
    return boxes, scores


def bench_nms_device(n: int, *, iters: int = 20, warmup: int = 5,
                     iou_thr: float = 0.45) -> dict:
    """设备端 NMS：候选直接留在 GPU 上做。"""
    from torchvision.ops import nms

    boxes, scores = make_candidates(n)
    for _ in range(warmup):
        nms(boxes, scores, iou_thr)
    _sync()
    samples = []
    for _ in range(iters):
        start = time.perf_counter()
        keep = nms(boxes, scores, iou_thr)
        _sync()
        samples.append((time.perf_counter() - start) * 1000)
    return {"candidates": n, "kept": int(keep.numel()), "device_ms": summarize(samples)}


def bench_nms_host(n: int, *, iters: int = 20, warmup: int = 5,
                   iou_thr: float = 0.45) -> dict:
    """主机端 NMS：把候选拷回 CPU 再做（产线常见写法）。"""
    from torchvision.ops import nms

    boxes, scores = make_candidates(n)
    boxes_h, scores_h = boxes.cpu(), scores.cpu()
    for _ in range(warmup):
        nms(boxes_h, scores_h, iou_thr)
    samples, copies = [], []
    for _ in range(iters):
        start = time.perf_counter()
        b = boxes.cpu()
        s = scores.cpu()
        nms(b, s, iou_thr)
        samples.append((time.perf_counter() - start) * 1000)
    return {"candidates": n, "host_ms": summarize(samples)}


def bench_prefilter(n: int, thr: float = 0.25, *, iters: int = 20,
                    warmup: int = 5, iou_thr: float = 0.45) -> dict:
    """预筛 + 设备端 NMS：先按置信度阈值过滤，再对剩余候选做 NMS。"""
    from torchvision.ops import nms

    boxes, scores = make_candidates(n)
    for _ in range(warmup):
        mask = scores >= thr
        nms(boxes[mask], scores[mask], iou_thr)
    _sync()
    samples, kept_after_filter = [], []
    for _ in range(iters):
        start = time.perf_counter()
        mask = scores >= thr
        b, s = boxes[mask], scores[mask]
        if b.numel():
            nms(b, s, iou_thr)
        _sync()
        samples.append((time.perf_counter() - start) * 1000)
        kept_after_filter.append(int(mask.sum()))
    return {"candidates": n, "threshold": thr,
            "survivors": int(sum(kept_after_filter) / len(kept_after_filter)),
            "prefilter_nms_ms": summarize(samples)}


def bench_multistream(streams: int, size: int = 640, batch_per_stream: int = 1,
                      *, iters: int = 20, warmup: int = 5) -> dict:
    """N 条 CUDA 流各自跑检测（模拟多路相机），测聚合吞吐与显存峰值。"""
    from .yolox_s import YOLOXS

    torch.manual_seed(0)
    model = YOLOXS(num_classes=1).cuda().eval()
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats()

    ss = [torch.cuda.Stream() for _ in range(streams)]
    xs = [torch.randn(batch_per_stream, 3, size, size, device="cuda") for _ in range(streams)]

    def one_round() -> None:
        for stream, x in zip(ss, xs):
            with torch.cuda.stream(stream):
                model(x)
        for stream in ss:
            stream.synchronize()

    with torch.no_grad():
        for _ in range(warmup):
            one_round()
        _sync()
        samples = []
        for _ in range(iters):
            start = time.perf_counter()
            one_round()
            _sync()
            samples.append((time.perf_counter() - start) * 1000)
    stats = summarize(samples)
    frames = streams * batch_per_stream
    return {
        "streams": streams,
        "batch_per_stream": batch_per_stream,
        "frames_per_round": frames,
        "round_ms": stats,
        "aggregate_img_s": round(frames / (stats["p95"] / 1000), 1),
        "per_stream_ms": round(stats["p95"] / frames, 3),
        "peak_vram_mb": round(torch.cuda.max_memory_allocated() / 1024 ** 2),
    }


def bench_multistream_alternating(streams_list=(1, 2, 4), size: int = 640,
                                  *, rounds: int = 3, iters: int = 10,
                                  warmup: int = 3) -> list:
    """多流吞吐的交替测量。

    1 流、4 流若分块各测一轮，GPU 频率漂移会被算进"多流收益"里——实测同一配置
    跨轮可差 20% 以上。这里按配置**交替**跑（1,2,4,1,2,4,...），每配置取中位，
    并给出相对 1 流的吞吐比与离散度。
    """
    from .yolox_s import YOLOXS

    torch.manual_seed(0)
    model = YOLOXS(num_classes=1).cuda().eval()
    x = torch.randn(1, 3, size, size, device="cuda")
    acc = {s: [] for s in streams_list}
    with torch.no_grad():
        for _ in range(rounds):
            for s in streams_list:
                ss = [torch.cuda.Stream() for _ in range(s)]
                for _ in range(warmup):
                    for st in ss:
                        with torch.cuda.stream(st):
                            model(x)
                for st in ss:
                    st.synchronize()
                torch.cuda.synchronize()
                samples = []
                for _ in range(iters):
                    start = time.perf_counter()
                    for st in ss:
                        with torch.cuda.stream(st):
                            model(x)
                    for st in ss:
                        st.synchronize()
                    samples.append((time.perf_counter() - start) * 1000)
                acc[s].append(summarize(samples)["p95"])
    base = median(acc[streams_list[0]])
    out = []
    for s in streams_list:
        med = median(acc[s])
        out.append({
            "streams": s,
            "frames_per_round": s,
            "round_ms": med,
            "round_runs_ms": acc[s],
            "spread_pct": spread_pct(acc[s]),
            "aggregate_img_s": round(s / (med / 1000), 1),
            "per_stream_ms": round(med / s, 3),
            "throughput_ratio_vs_1": round((s / med) / (1 / base), 2),
            "peak_vram_mb": round(torch.cuda.max_memory_allocated() / 1024 ** 2),
        })
    return out


def run(*, candidates=(8400, 1000, 300), streams=(1, 2, 4), size: int = 640,
        iters: int = 20, warmup: int = 5, rounds: int = 3) -> dict:
    if not torch.cuda.is_available():
        return {"error": "CUDA 不可用", "generated_at": _now()}
    from .bench_gpu import cuda_report

    post = []
    for n in candidates:
        row = {"candidates": n}
        row.update(_medianed(bench_nms_device, n, rounds=rounds, iters=iters, warmup=warmup))
        row.update(_medianed(bench_nms_host, n, rounds=rounds, iters=iters, warmup=warmup))
        row.update(_medianed(bench_prefilter, n, rounds=rounds, iters=iters, warmup=warmup))
        post.append(row)
    return {
        "generated_at": _now(),
        "cuda": cuda_report(),
        "postprocess": post,
        "multistream": bench_multistream_alternating(
            streams, size, rounds=rounds, iters=max(5, iters // 2), warmup=warmup),
        "input_size": size,
        "rounds": rounds,
    }


def _medianed(fn, candidates: int, *, rounds: int, iters: int, warmup: int) -> dict:
    """多轮测量同一配置，把 *_ms 的 p95 取中位并记录波动幅度。

    GPU 上同一配置跨轮可差 2 倍（频率/功耗墙），单轮数字不可直接引用。
    """
    runs = [fn(candidates, iters=iters, warmup=warmup) for _ in range(max(1, rounds))]
    out = {}
    for key in runs[0]:
        if not key.endswith("_ms"):
            out[key] = runs[0][key]
            continue
        p95s = [r[key]["p95"] for r in runs]
        out[key] = {"p95": median(p95s), "runs_ms": p95s, "spread_pct": spread_pct(p95s)}
    return out


def median(values: list) -> float:
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[mid]
    return round((ordered[mid - 1] + ordered[mid]) / 2, 3)


def spread_pct(values: list) -> float | None:
    if len(values) < 2:
        return None
    med = median(values)
    if not med:
        return None
    return round(100 * (max(values) - min(values)) / med, 1)


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def to_markdown(payload: dict) -> str:
    if payload.get("error"):
        return f"⚠️ {payload['error']}"
    lines = [
        f"**GPU**：{payload['cuda']['name']}（{payload['cuda']['total_memory_gb']} GB），"
        f"输入 {payload['input_size']}",
        "",
        "| 候选数 | 设备端 NMS | 主机端 NMS（含拷贝） | 预筛后 NMS | 预筛存活 |",
        "|---|---|---|---|---|",
    ]
    for r in payload["postprocess"]:
        lines.append(
            f"| {r['candidates']} | {r['device_ms']['p95']} ms | {r['host_ms']['p95']} ms | "
            f"**{r['prefilter_nms_ms']['p95']} ms** | {r['survivors']} |")
    lines += ["", "| 流数 | 每轮帧数 | 每轮 P95（中位） | 聚合吞吐 | 单帧 | 相对 1 流 | 波动 | 显存峰值 |",
              "|---|---|---|---|---|---|---|---|"]
    for m in payload["multistream"]:
        ratio = m.get("throughput_ratio_vs_1")
        spread = m.get("spread_pct")
        lines.append(
            f"| {m['streams']} | {m['frames_per_round']} | {m['round_ms']} ms | "
            f"**{m['aggregate_img_s']} 图/秒** | {m['per_stream_ms']} ms | "
            f"{'-' if ratio is None else f'{ratio}×'} | "
            f"{'-' if spread is None else f'{spread}%'} | {m['peak_vram_mb']} MB |")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="GPU 后处理与多流吞吐")
    parser.add_argument("--candidates", type=int, nargs="+", default=[8400, 1000, 300])
    parser.add_argument("--streams", type=int, nargs="+", default=[1, 2, 4])
    parser.add_argument("--size", type=int, default=640)
    parser.add_argument("--iters", type=int, default=20)
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--rounds", type=int, default=3, help="多流交替测量轮数")
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)

    payload = run(candidates=tuple(args.candidates), streams=tuple(args.streams),
                  size=args.size, iters=args.iters, warmup=args.warmup,
                  rounds=args.rounds)
    print(to_markdown(payload))
    if payload.get("error"):
        return 2
    out = Path(args.out) if args.out else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%d}-gpu-postprocess.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
