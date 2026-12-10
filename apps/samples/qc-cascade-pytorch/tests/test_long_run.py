"""长跑稳定性模块的测试：无 GPU/无 nvidia-smi 时降级，判定四档语义正确。"""

import pytest

from qc_cascade import long_run
from qc_cascade.long_run import (
    _slope_per_min,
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
