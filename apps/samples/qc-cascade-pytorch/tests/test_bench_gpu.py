"""GPU 压测模块的测试：无 CUDA 环境下验证优雅降级，有 CUDA 时验证数值结构。"""

import pytest
import torch

from qc_cascade.bench_gpu import (
    cuda_report,
    run_pilot,
    to_markdown,
)

HAS_CUDA = torch.cuda.is_available()


def test_cuda_report_never_raises():
    info = cuda_report()
    assert "cuda_available" in info
    assert "torch" in info
    if not info["cuda_available"]:
        assert "reason" in info  # 不可用时必须给出原因，不能静默


def test_run_pilot_degrades_without_cuda():
    if HAS_CUDA:
        pytest.skip("本机有 CUDA，走真实测量路径")
    payload = run_pilot(iters=1, warmup=1)
    assert payload["error"]
    assert payload["cuda"]["cuda_available"] is False
    text = to_markdown(payload)
    assert "CUDA 不可用" in text


def test_gpu_report_requires_explicit_reason(monkeypatch):
    monkeypatch.setattr(torch.cuda, "is_available", lambda: False)
    payload = {"generated_at": "x", "cuda": cuda_report(), "error": "CUDA 不可用，未执行任何测量"}
    assert "reason" in payload["cuda"]
    assert payload["cuda"]["device_count"] == 0


def _synthetic_payload():
    lat = {"n": 10, "mean": 12.0, "p50": 11.5, "p95": 12.5, "p99": 13.0, "max": 13.2}
    return {
        "generated_at": "2026-12-10T00:00:00+00:00",
        "machine": {"platform": "test", "cpu_threads": 4},
        "fp16_fidelity": {"detector_relative_error_by_output": [0.0002, 0.0002, 0.0002],
                          "detector_outputs": [[1, 6, 80, 80]],
                          "classifier_top1_agreement_confident": 0.98,
                          "classifier_confident_samples": "12/16",
                          "classifier_logit_relative_error": 0.0002},
        "cuda": {"name": "RTX Test", "total_memory_gb": 8.0, "capability": "12.0",
                 "sm_count": 20, "torch": "2.15.0+cu128", "torch_cuda": "12.8",
                 "cuda_available": True, "device_count": 1},
        "detector": [{"model": "yolox_s_scale", "size": 640, "params_m": 9.86, "batch": 1,
                      "dtype": "fp32", "latency_ms": lat, "per_image_ms": 12.5, "throughput_img_s": 80.0}],
        "classifier": [{"model": "mobilenetv3_small", "crop": 128, "batch": 32,
                        "dtype": "fp16", "latency_ms": lat, "per_image_ms": 0.39}],
        "cascade_e2e": {"size": 640, "candidates": 32, "crop": 128, "det_ms": lat,
                        "cls_ms": lat, "e2e_ms": lat, "roi_ms": lat,
                        "logits_shape": [32, 6], "cpu_baseline_p95_ms": 226.7,
                        "speedup_vs_cpu": 18.14},
        "pipeline": {"size": 640, "candidates": 32, "serial_ms": lat,
                     "two_stream_ms": lat, "gain_pct": 3.2},
        "cpu_reference": {"cascade_p95_ms": 226.7, "det_p95_ms": 173.8,
                          "det_int8_416_ms": 14.55},
    }


def test_markdown_includes_cpu_baseline_comparison():
    text = to_markdown(_synthetic_payload())
    assert "RTX Test" in text
    assert "端到端级联" in text
    assert "226.7" in text
    assert "18.14×" in text
    assert "双流" in text


def test_markdown_marks_throughput_for_batches():
    payload = _synthetic_payload()
    payload["detector"].append({"model": "yolox_s_scale", "size": 640, "params_m": 9.86,
                                "batch": 32, "dtype": "fp16", "latency_ms":
                                {"n": 5, "mean": 60.0, "p50": 60.0, "p95": 62.0,
                                 "p99": 63.0, "max": 63.5},
                                "per_image_ms": 1.94, "throughput_img_s": 516.1})
    text = to_markdown(payload)
    assert "516.1" in text
    assert "| 检测 | 640 | 32 | fp16 |" in text
