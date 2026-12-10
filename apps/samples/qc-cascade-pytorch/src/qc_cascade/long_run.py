"""长跑稳定性：持续负载下的延迟漂移曲线与 GPU 遥测。

回答一个只有长跑才能回答的问题：**这台的节拍能不能当承诺**。
短压测报"可达延迟"，长跑报"稳态延迟 + 漂移速率 + 是否降频"。

用法：
    python -m qc_cascade.long_run --minutes 10 --window-s 30
    python -m qc_cascade.long_run --minutes 10 --engine torch --batch 32 --size 416
    python -m qc_cascade.long_run --minutes 1.5 --window-s 20 --settle-s 20   # 冒烟

四档判定（判据写死，不事后调整）：
    stable    —— 尾段 P95 对首段漂移 |Δ| ≤ 5%，且无降频标志
    ramp      —— 尾段比首段快 > 5%：频率仍在爬升，前段不可作承诺值（短跑最常见误判）
    drift     —— 尾段比首段慢 5%~15%，或出现降频标志
    unusable  —— 尾段比首段慢 > 15%
"""

import argparse
import json
import statistics
import subprocess
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import torch

from .bench import summarize

STABLE_PCT = 5.0
UNUSABLE_PCT = 15.0


def gpu_telemetry() -> dict:
    """nvidia-smi 遥测；不可用时返回 reason，不静默。"""
    fields = ("name,clocks.current.sm,clocks.max.sm,temperature.gpu,power.draw,"
              "clocks_event_reasons.active,clocks_event_reasons.sw_power_cap,"
              "clocks_event_reasons.hw_slowdown,clocks_event_reasons.sw_thermal_slowdown")
    try:
        out = subprocess.run(
            ["nvidia-smi", f"--query-gpu={fields}", "--format=csv,noheader"],
            capture_output=True, text=True, timeout=10,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return {"available": False, "reason": f"{type(exc).__name__}: {exc}"}
    if out.returncode != 0:
        return {"available": False, "reason": out.stderr.strip()[:200]}
    parts = [p.strip() for p in out.stdout.strip().split(",")]
    if len(parts) < 9:
        return {"available": False, "reason": f"字段数不符: {out.stdout.strip()[:120]}"}

    def _num(text: str):
        try:
            return float(text.split()[0])
        except (ValueError, IndexError):
            return None

    return {
        "available": True,
        "name": parts[0],
        "clock_sm_mhz": _num(parts[1]),
        "clock_sm_max_mhz": _num(parts[2]),
        "temp_c": _num(parts[3]),
        "power_w": _num(parts[4]),
        "throttle_active": parts[5],
        "sw_power_cap": parts[6],
        "hw_slowdown": parts[7],
        "sw_thermal": parts[8],
    }


def build_runner(*, engine: str, size: int, batch: int, providers=None):
    """返回 (name, fn)，fn 执行一次前向并返回耗时毫秒。"""
    from .yolox_s import YOLOXS

    torch.manual_seed(0)
    model = YOLOXS(num_classes=1).eval()

    if engine == "ort":
        import tempfile

        from .bench_det import export_detector
        from .quantize import make_session, run_onnx_all

        tmp = Path(tempfile.mkdtemp())
        path = str(tmp / f"yolox_{size}.onnx")
        export_detector(model, size, path)
        session = make_session(path, 4, providers=providers or
                               ["CUDAExecutionProvider", "CPUExecutionProvider"])
        image = np.random.default_rng(1).standard_normal(
            (batch, 3, size, size)).astype(np.float32)
        on_gpu = any("CUDA" in p for p in session.get_providers())
        sync = torch.cuda.synchronize if on_gpu else None

        def run() -> float:
            start = time.perf_counter()
            run_onnx_all(session, image)
            if sync:
                sync()
            return (time.perf_counter() - start) * 1000

        return f"ort:{size}x{batch}", run

    on_gpu = torch.cuda.is_available()
    model = model.cuda() if on_gpu else model
    tensor = torch.randn(batch, 3, size, size, device="cuda" if on_gpu else "cpu")

    def run() -> float:
        start = time.perf_counter()
        with torch.no_grad():
            model(tensor)
        if on_gpu:
            torch.cuda.synchronize()
        return (time.perf_counter() - start) * 1000

    return f"torch:{size}x{batch}", run


def sample_window(run, *, seconds: float) -> dict:
    """在 seconds 秒内持续前向，返回该窗口的延迟分布。"""
    samples = []
    deadline = time.perf_counter() + seconds
    while time.perf_counter() < deadline:
        samples.append(run())
    return summarize(samples)


def _slope_per_min(points: list) -> float | None:
    """P95 随时间的线性斜率（ms/分钟），用于报漂移速率。"""
    if len(points) < 3:
        return None
    xs = np.array([p[0] for p in points], dtype=float)
    ys = np.array([p[1] for p in points], dtype=float)
    xs = xs - xs.mean()
    ys = ys - ys.mean()
    denom = float((xs * xs).sum())
    if denom == 0:
        return None
    return round(float((xs * ys).sum() / denom) * 60, 3)


def verdict(windows: list, telemetry: list) -> dict:
    """四档判定：stable / ramp / drift / unusable。

    `ramp` 是短跑最常见的误判来源：GPU 频率还在爬升，前段窗口天然更慢，
    此时"漂移"是负的（越来越快），既不能据此承诺延迟，也不该算作不稳定。
    """
    if len(windows) < 3:
        return {"level": "unknown", "reason": "窗口不足 3 个，无法判断漂移"}
    p95s = [w["p95"] for w in windows]
    head_n = max(1, len(p95s) // 3)
    head = statistics.median(p95s[:head_n])
    tail = statistics.median(p95s[-head_n:])
    drift = (tail - head) / head * 100
    clocks = [t.get("clock_sm_mhz") for t in telemetry if t.get("clock_sm_mhz")]
    clock_change = None
    if len(clocks) >= 2 and clocks[0]:
        clock_change = round((clocks[-1] - clocks[0]) / clocks[0] * 100, 1)
    throttled = [t for t in telemetry
                 if t.get("sw_thermal") not in (None, "Not Active")
                 or t.get("hw_slowdown") not in (None, "Not Active")]
    power_capped = [t for t in telemetry
                    if t.get("sw_power_cap") not in (None, "Not Active")]

    reasons = []
    if drift > UNUSABLE_PCT:
        level = "unusable"
        reasons.append(f"尾段 P95 比首段慢 {drift:+.1f}%（> +{UNUSABLE_PCT}%）")
    elif drift > STABLE_PCT:
        level = "drift"
        reasons.append(f"尾段 P95 比首段慢 {drift:+.1f}%（> +{STABLE_PCT}%）")
    elif drift < -STABLE_PCT:
        level = "ramp"
        reasons.append(f"尾段 P95 比首段快 {drift:+.1f}%，频率仍在爬升，前段不可作承诺值")
    else:
        level = "stable"
        reasons.append(f"尾段 P95 对首段漂移 {drift:+.1f}%（在 ±{STABLE_PCT}% 内）")
    # 热降频/硬件降速是坏信号；功耗墙稳压型降频反而是稳定前提（见 14 章 F-066）
    if throttled:
        if level in ("stable", "ramp"):
            level = "drift"
        reasons.append(f"{len(throttled)}/{len(telemetry)} 个采样点报告热/硬件降频")
    if power_capped:
        reasons.append(f"{len(power_capped)}/{len(telemetry)} 个采样点触到功耗墙"
                       "（稳态满载特征，单独不作为劣化判据）")
    if clock_change is not None and abs(clock_change) >= 5:
        reasons.append(f"SM 时钟首末变化 {clock_change:+.1f}%")
    return {
        "level": level,
        "drift_pct": round(drift, 1),
        "head_p95_ms": round(head, 3),
        "tail_p95_ms": round(tail, 3),
        "clock_change_pct": clock_change,
        "thermal_throttle_samples": len(throttled),
        "power_cap_samples": len(power_capped),
        "reason": "；".join(reasons),
    }


def run(*, minutes: float = 10.0, window_s: float = 30.0, engine: str = "ort",
        size: int = 640, batch: int = 1, providers=None, warmup_s: float = 5.0,
        settle_s: float = 60.0) -> dict:
    if engine == "ort" and not providers:
        providers = ["CUDAExecutionProvider", "CPUExecutionProvider"]
    name, fn = build_runner(engine=engine, size=size, batch=batch, providers=providers)

    started = time.perf_counter()
    for _ in range(max(3, int(warmup_s * 20))):  # 预热，不计入窗口
        fn()
    warmup_real = round(time.perf_counter() - started, 2)

    settle_start = time.perf_counter()
    while time.perf_counter() - settle_start < settle_s:  # 稳定期：频率爬升结束再开窗
        fn()
    settle_real = round(time.perf_counter() - settle_start, 2)

    windows, telemetry = [], []
    deadline = time.perf_counter() + minutes * 60
    while time.perf_counter() < deadline:
        seconds = min(window_s, max(1.0, deadline - time.perf_counter()))
        windows.append(sample_window(fn, seconds=seconds))
        telemetry.append(gpu_telemetry())
        if windows[-1]["n"] == 0:
            windows.pop()
            break

    points, elapsed = [], 0.0
    for w in windows:
        elapsed += window_s
        points.append((elapsed, w["p95"]))
    return {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "config": {"runner": name, "engine": engine, "size": size, "batch": batch,
                   "minutes": minutes, "window_s": window_s, "warmup_s": warmup_real,
                   "settle_s": settle_real},
        "windows": windows,
        "telemetry": telemetry,
        "p95_slope_ms_per_min": _slope_per_min(points),
        "verdict": verdict(windows, telemetry),
    }


def to_markdown(payload: dict) -> str:
    cfg, v = payload["config"], payload["verdict"]
    icon = {"stable": "✅", "ramp": "↗️", "drift": "⚠️", "unusable": "❌"}.get(
        v["level"], "❔")
    lines = [
        f"**{cfg['runner']}** 长跑 {cfg['minutes']} 分钟，窗口 {cfg['window_s']} s，"
        f"预热 {cfg['warmup_s']} s，稳定期 {cfg.get('settle_s', 0)} s",
        "",
        f"{icon} 判定 **{v['level']}**：{v['reason']}",
        "",
    ]
    slope = payload.get("p95_slope_ms_per_min")
    if slope is not None:
        lines += [f"P95 漂移速率：**{slope:+.3f} ms/分钟**", ""]
    lines += ["| 窗口 | 样本数 | P50 | P95 | P99 | SM 时钟 | 温度 | 功耗 | 降频 |",
              "|---|---|---|---|---|---|---|---|---|"]
    for i, (w, t) in enumerate(zip(payload["windows"], payload["telemetry"])):
        lines.append(
            f"| {i + 1} | {w['n']} | {w['p50']} ms | {w['p95']} ms | {w['p99']} ms | "
            f"{t.get('clock_sm_mhz')} MHz | {t.get('temp_c')} ℃ | {t.get('power_w')} W | "
            f"{t.get('sw_power_cap', '-')} |")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="长跑稳定性与延迟漂移")
    parser.add_argument("--minutes", type=float, default=10.0)
    parser.add_argument("--window-s", type=float, default=30.0)
    parser.add_argument("--engine", choices=["ort", "torch"], default="ort")
    parser.add_argument("--size", type=int, default=640)
    parser.add_argument("--batch", type=int, default=1)
    parser.add_argument("--warmup-s", type=float, default=5.0)
    parser.add_argument("--settle-s", type=float, default=60.0,
                        help="稳定期秒数：频率爬升结束前不开窗")
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)

    payload = run(minutes=args.minutes, window_s=args.window_s, engine=args.engine,
                  size=args.size, batch=args.batch, warmup_s=args.warmup_s,
                  settle_s=args.settle_s)
    print(to_markdown(payload))
    print()
    telemetry = payload["telemetry"][0] if payload["telemetry"] else {}
    if not telemetry.get("available", True):
        print(f"⚠️ GPU 遥测不可用：{telemetry.get('reason')}")

    out = Path(args.out) if args.out else (
        Path(__file__).resolve().parents[2] / "bench" / "results"
        / f"{datetime.now(UTC):%Y%m%d}-long-run-{args.engine}-{args.size}x{args.batch}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n结果已写入：{out}")
    return 0 if payload["verdict"]["level"] in ("stable", "ramp", "drift") else 2


if __name__ == "__main__":
    raise SystemExit(main())
