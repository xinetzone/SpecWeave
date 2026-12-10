"""产线就绪判定的测试：纯函数判定逻辑，不需要 GPU。"""

import json

import pytest

from qc_cascade import line_readiness
from qc_cascade.line_readiness import (
    EXIT_ADJUST,
    EXIT_BLOCK,
    EXIT_OK,
    clock_lock_state,
    decide,
    load_long_run,
    main,
    summarize_long_run,
    to_markdown,
)


def _win(p95: float, p99: float | None = None) -> dict:
    return {"n": 100, "mean": p95, "p50": p95, "p95": p95,
            "p99": p99 if p99 is not None else p95 * 1.3, "max": p95 * 1.4}


def _tel(thermal: str = "Not Active", power: str = "Not Active") -> dict:
    return {"available": True, "name": "RTX Test", "clock_sm_mhz": 2700.0,
            "temp_c": 65.0, "power_w": 60.0, "sw_power_cap": power,
            "hw_slowdown": "Not Active", "sw_thermal": thermal}


def _payload(*, level: str = "stable", p95s=(50.0, 50.3, 50.1), batch: int = 32,
             thermal: str = "Not Active", power: str = "Active",
             p99: float = 67.2) -> dict:
    windows = [_win(v, p99) for v in p95s]
    return {
        "config": {"runner": f"torch:{416}x{batch}", "engine": "torch", "batch": batch},
        "windows": windows,
        "telemetry": [_tel(thermal, power) for _ in windows],
        "verdict": {"level": level, "drift_pct": 0.1,
                    "thermal_throttle_samples": 0 if thermal == "Not Active" else len(windows),
                    "power_cap_samples": len(windows) if power == "Active" else 0},
    }


def test_summarize_extracts_commit_stats():
    s = summarize_long_run(_payload())
    assert s["p95_median_ms"] == 50.1
    assert s["p99_max_ms"] == 67.2
    assert s["verdict_level"] == "stable"
    assert s["p95_spread_pct"] is not None


def test_decide_commit_ok_for_stable_batch_with_budget():
    payload = decide(runs=[_payload()], beat_budget_ms=100)
    assert payload["verdict"] == "commit_ok"
    assert payload["commit_p99_ms"] == pytest.approx(80.6, abs=0.2)
    assert all(c["status"] == "pass" for c in payload["checks"])


def test_decide_blocks_without_data():
    payload = decide(runs=[], beat_budget_ms=80)
    assert payload["verdict"] == "cannot_commit"
    assert payload["blocking"] == ["DATA"]


def test_decide_adjusts_when_over_budget():
    payload = decide(runs=[_payload()], beat_budget_ms=80)
    assert payload["verdict"] == "needs_adjust"
    assert "BUDGET" in payload["adjusting"]


def test_decide_prefers_stable_batch_over_unstable_serial():
    serial = _payload(p95s=(10.0, 20.0, 32.0), batch=1, level="unusable")
    batch = _payload()
    payload = decide(runs=[serial, batch], beat_budget_ms=100)
    assert payload["base_run"]["batch"] == 32
    assert payload["verdict"] == "commit_ok"


def test_decide_blocks_host_nms():
    payload = decide(runs=[_payload()], beat_budget_ms=200, host_nms=True)
    assert "NMS" in payload["blocking"]


def test_decide_adjusts_on_large_candidate_count():
    payload = decide(runs=[_payload()], beat_budget_ms=200, candidates=8400)
    assert "NMS" in payload["adjusting"]
    assert payload["verdict"] == "needs_adjust"


def test_decide_blocks_thermal_throttle():
    payload = decide(runs=[_payload(thermal="Active")], beat_budget_ms=200)
    assert "THERMAL" in payload["blocking"]


def test_decide_power_cap_alone_is_fine():
    payload = decide(runs=[_payload(power="Active")], beat_budget_ms=200)
    assert payload["verdict"] == "commit_ok"


def test_decide_requires_lock_for_serial_path():
    payload = decide(runs=[_payload(batch=1, p95s=(50.0, 50.2, 50.1))],
                     beat_budget_ms=200, clock_locked=False)
    assert "CLOCK" in payload["blocking"]
    unknown = decide(runs=[_payload(batch=1, p95s=(50.0, 50.2, 50.1))],
                     beat_budget_ms=200, clock_locked=None)
    assert "CLOCK" in unknown["adjusting"]


def test_decide_converts_cameras_and_fps_to_budget():
    payload = decide(runs=[_payload()], beat_budget_ms=None, cameras=4, fps=30)
    # 4 路 × 30 fps → 每帧 8.3 ms，承诺 80.6 ms 必然超预算
    assert payload["verdict"] == "needs_adjust"
    assert any("8.3" in c["reason"] for c in payload["checks"] if c["id"] == "BUDGET")


def test_clock_probe_degrades_gracefully(monkeypatch):
    monkeypatch.setattr(line_readiness.subprocess, "run",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("no nvidia-smi")))
    state = clock_lock_state()
    assert state["available"] is False
    assert state["locked"] is None


def test_load_long_run_rejects_wrong_schema(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"config": {}}), encoding="utf-8")
    with pytest.raises(ValueError, match="缺少字段"):
        load_long_run(str(bad))


def test_markdown_renders_checks():
    payload = decide(runs=[_payload()], beat_budget_ms=80)
    text = to_markdown(payload)
    assert "需调整" in text
    assert "BUDGET" in text
    assert "承诺值" in text


def test_main_exit_codes(tmp_path):
    path = tmp_path / "run.json"
    path.write_text(json.dumps(_payload(), ensure_ascii=False), encoding="utf-8")
    assert main(["--long-run", str(path), "--beat-ms", "100", "--no-clock-probe"]) == EXIT_OK
    assert main(["--long-run", str(path), "--beat-ms", "80", "--no-clock-probe"]) == EXIT_ADJUST
    assert main(["--long-run", str(path), "--beat-ms", "300", "--host-nms",
                 "--no-clock-probe"]) == EXIT_BLOCK
    assert main(["--long-run", str(tmp_path / "missing.json"), "--no-clock-probe"]) == EXIT_BLOCK
