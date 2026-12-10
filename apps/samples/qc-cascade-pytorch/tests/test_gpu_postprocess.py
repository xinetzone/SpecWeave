"""GPU 后处理模块的测试：无 CUDA 时优雅降级，有数据时表格结构正确。"""

import pytest
import torch

from qc_cascade import gpu_postprocess
from qc_cascade.gpu_postprocess import (
    make_candidates,
    median,
    run,
    spread_pct,
    to_markdown,
)

HAS_CUDA = torch.cuda.is_available()


def test_run_degrades_without_cuda(monkeypatch):
    if HAS_CUDA:
        pytest.skip("本机有 CUDA，走真实测量路径")
    payload = run(candidates=(100,), streams=(1,), iters=1, warmup=1, rounds=1)
    assert payload["error"]
    assert "CUDA 不可用" in to_markdown(payload)


def test_make_candidates_shapes():
    if not HAS_CUDA:
        pytest.skip("需要 CUDA")
    boxes, scores = make_candidates(64, size=640)
    assert boxes.shape == (64, 4)
    assert scores.shape == (64,)
    assert torch.all(boxes[:, 2] > boxes[:, 0])
    assert scores.max() <= 1.0


def test_median_and_spread():
    assert median([3.0, 1.0, 2.0]) == 2.0
    assert median([1.0, 2.0, 3.0, 4.0]) == 2.5
    assert median([5.0]) == 5.0
    assert spread_pct([1.0]) is None          # 单轮不给离散度
    assert spread_pct([2.0, 2.0]) == 0.0
    assert spread_pct([10.0, 20.0, 30.0]) == 100.0


def test_medianed_keeps_p95_and_marks_spread():
    def fake(n, *, iters, warmup):
        fake.calls += 1
        return {"candidates": n, "device_ms": {"p95": 2.0 * fake.calls}}

    fake.calls = 0
    row = gpu_postprocess._medianed(fake, 100, rounds=3, iters=1, warmup=1)
    assert row["candidates"] == 100
    assert row["device_ms"]["p95"] == 4.0            # 2,4,6 的中位
    assert row["device_ms"]["runs_ms"] == [2.0, 4.0, 6.0]
    assert row["device_ms"]["spread_pct"] == 100.0   # (6-2)/4


def _lat(p95: float) -> dict:
    return {"n": 5, "mean": p95, "p50": p95, "p95": p95, "p99": p95, "max": p95}


def _payload():
    return {
        "generated_at": "2026-12-10T00:00:00+00:00",
        "cuda": {"name": "RTX Test", "total_memory_gb": 8.0},
        "input_size": 640,
        "rounds": 5,
        "postprocess": [
            {"candidates": 8400, "kept": 12,
             "device_ms": {"p95": 3.67, "runs_ms": [3.84, 4.11, 3.38], "spread_pct": 19.9},
             "host_ms": _lat(51.74),
             "prefilter_nms_ms": {"p95": 3.01, "runs_ms": [3.0, 3.1], "spread_pct": 3.3},
             "threshold": 0.25, "survivors": 6297},
            {"candidates": 1000, "kept": 10,
             "device_ms": {"p95": 0.54, "runs_ms": [0.5, 0.6], "spread_pct": 20.0},
             "host_ms": _lat(0.82),
             "prefilter_nms_ms": {"p95": 0.98, "runs_ms": [0.9, 1.0], "spread_pct": 11.0},
             "threshold": 0.25, "survivors": 745},
        ],
        "multistream": [
            {"streams": 1, "frames_per_round": 1, "round_ms": 9.72,
             "round_runs_ms": [9.2, 9.7, 10.5], "spread_pct": 13.4,
             "aggregate_img_s": 102.9, "per_stream_ms": 9.72,
             "throughput_ratio_vs_1": 1.0, "peak_vram_mb": 80},
            {"streams": 4, "frames_per_round": 4, "round_ms": 38.31,
             "round_runs_ms": [37.1, 38.3, 40.1], "spread_pct": 7.8,
             "aggregate_img_s": 104.4, "per_stream_ms": 9.58,
             "throughput_ratio_vs_1": 1.01, "peak_vram_mb": 80},
        ],
    }


def test_markdown_reports_nms_and_multistream():
    text = to_markdown(_payload())
    assert "RTX Test" in text
    assert "8400" in text and "3.67 ms" in text
    assert "51.74 ms" in text
    assert "102.9 图/秒" in text
    assert "104.4 图/秒" in text
    assert "1.01×" in text
    assert "80 MB" in text


def test_markdown_error_branch():
    assert "CUDA 不可用" in to_markdown({"error": "CUDA 不可用，未执行测量"})


def test_module_exports_main():
    assert callable(gpu_postprocess.main)
