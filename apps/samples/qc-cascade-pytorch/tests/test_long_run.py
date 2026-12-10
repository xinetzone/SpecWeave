"""长跑稳定性模块的测试：无 GPU/无 nvidia-smi 时降级，判定四档语义正确。"""

import pytest
import torch

from qc_cascade import long_run
from qc_cascade.long_run import (
    _slope_per_min,
    build_runner,
    gpu_telemetry,
    to_markdown,
    verdict,
)


def _win(p95: float) -> dict:
    return {"n": 100, "mean": p95, "p50": p95, "p95": p95, "p99": p95, "max": p95}


def _tel(clock: float = 2700.0, throttle: str = "Not Active") -> dict:
    return {"available": True, "name": "RTX Test", "clock_sm_mhz": clock,
            "clock_sm_max_mhz": 3090.0, "temp_c": 65.0, "power_w": 50.0,
            "throttle_active": "0x0000000000000000", "sw_power_cap": throttle,
            "hw_slowdown": "Not Active", "sw_thermal": "Not Active"}


def test_telemetry_degrades_without_nvidia_smi(monkeypatch):
    monkeypatch.setattr(long_run.subprocess, "run",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("no nvidia-smi")))
    info = gpu_telemetry()
    assert info["available"] is False
    assert "no nvidia-smi" in info["reason"]


def test_verdict_needs_three_windows():
    assert verdict([_win(10.0)], [_tel()])["level"] == "unknown"


def test_verdict_stable():
    windows = [_win(v) for v in (10.0, 10.2, 9.9, 10.1, 10.0, 10.2)]
    v = verdict(windows, [_tel()] * 6)
    assert v["level"] == "stable"
    assert abs(v["drift_pct"]) <= 5.0


def test_verdict_ramp_when_getting_faster():
    windows = [_win(v) for v in (18.0, 16.0, 14.0, 12.0, 11.0, 10.0)]
    v = verdict(windows, [_tel(), _tel(), _tel(), _tel(), _tel(), _tel(clock=2800.0)])
    assert v["level"] == "ramp"
    assert v["drift_pct"] < -5.0


def test_verdict_drift_and_unusable():
    drift = verdict([_win(v) for v in (10.0, 10.0, 10.5, 11.0, 11.0, 11.0)], [_tel()] * 6)
    assert drift["level"] == "drift"
    bad = verdict([_win(v) for v in (10.0, 10.0, 12.0, 13.0, 14.0, 15.0)], [_tel()] * 6)
    assert bad["level"] == "unusable"


def test_verdict_flags_thermal_throttle():
    windows = [_win(10.0)] * 6
    tel = [_tel() for _ in range(6)]
    for t in tel:
        t["sw_thermal"] = "Active"
    v = verdict(windows, tel)
    assert v["level"] == "drift"
    assert v["thermal_throttle_samples"] == 6


def test_verdict_power_cap_alone_is_not_degradation():
    """功耗墙稳压是稳定前提：18/20 采样点报 sw_power_cap 但漂移 0.1% 时仍应判 stable。"""
    windows = [_win(50.0 + 0.05 * i) for i in range(6)]
    tel = [_tel(throttle="Active") for _ in range(6)]
    v = verdict(windows, tel)
    assert v["level"] == "stable"
    assert v["power_cap_samples"] == 6
    assert v["thermal_throttle_samples"] == 0


def test_slope_per_min_linear():
    points = [(0.0, 10.0), (30.0, 11.0), (60.0, 12.0), (90.0, 13.0)]
    assert _slope_per_min(points) == pytest.approx(2.0, rel=1e-6)
    assert _slope_per_min([(0.0, 10.0)]) is None


def test_markdown_renders_verdict_and_windows():
    payload = {
        "config": {"runner": "ort:640x1", "engine": "ort", "size": 640, "batch": 1,
                   "minutes": 10, "window_s": 30, "warmup_s": 5.0, "settle_s": 60.0},
        "windows": [_win(10.0), _win(10.2), _win(10.1)],
        "telemetry": [_tel(), _tel(), _tel()],
        "p95_slope_ms_per_min": 0.12,
        "verdict": verdict([_win(10.0), _win(10.2), _win(10.1)], [_tel()] * 3),
    }
    text = to_markdown(payload)
    assert "ort:640x1" in text
    assert "稳定期 60.0 s" in text
    assert "判定" in text
    assert "SM 时钟" in text
    assert "0.120 ms/分钟" in text


# --- dtype / channels_last（14 章 §9：fp16 长跑待办） ---

def test_ort_engine_rejects_dtype_flags():
    """ORT 的精度由导出的 ONNX 图决定；静默忽略会让产物里的 runner 名字撒谎。"""
    with pytest.raises(ValueError, match="只对 --engine torch 生效"):
        build_runner(engine="ort", size=64, batch=1, dtype="fp16")
    with pytest.raises(ValueError, match="只对 --engine torch 生效"):
        build_runner(engine="ort", size=64, batch=1, channels_last=True)


def test_torch_fp32_runner_name_has_no_suffix():
    name, fn = build_runner(engine="torch", size=64, batch=2)
    assert name == "torch:64x2"
    assert fn() > 0


def test_torch_fp16_runner_name_and_cuda_requirement():
    if torch.cuda.is_available():
        name, fn = build_runner(engine="torch", size=64, batch=2, dtype="fp16",
                                channels_last=True)
        assert name == "torch:64x2:fp16+cl"
        assert fn() > 0
    else:
        with pytest.raises(ValueError, match="只在 CUDA"):
            build_runner(engine="torch", size=64, batch=1, dtype="fp16")


def test_clock_drop_is_deterioration_but_rise_is_not():
    """末段掉频算劣化；首末"上升"只是采样起点偏低，不能写成同级告警。"""
    stable_windows = [_win(25.0), _win(25.1), _win(25.0)]
    dropped = verdict(stable_windows, [_tel(2800.0), _tel(2000.0), _tel(1500.0)])
    assert dropped["level"] == "drift"
    assert "末段下降" in dropped["reason"]

    risen = verdict(stable_windows, [_tel(600.0), _tel(2800.0), _tel(2857.0)])
    assert risen["level"] == "stable"
    assert "首末上升" in risen["reason"]
    assert "劣化信号" not in risen["reason"]
