"""p2_head / YOLOXSP2 的测试：候选数、几何公式、变体形状与降级。"""

import pytest
import torch

from qc_cascade.p2_head import to_markdown
from qc_cascade.yolox_s import (
    YOLOXS,
    YOLOXSP2,
    candidate_count,
    count_params,
    min_resolvable_px,
)


def test_candidate_count_matches_known_values():
    assert candidate_count(640, (8, 16, 32)) == 8400          # 80²+40²+20²
    assert candidate_count(640, (4, 8, 16, 32)) == 34000      # +160²
    assert candidate_count(416, (8, 16, 32)) == 3549          # 52²+26²+13²
    assert candidate_count(800, (8, 16, 32)) == 13125         # 100²+50²+25²
    assert candidate_count(801, (8,)) == 101 ** 2             # ceil


def test_candidate_count_is_positive():
    # 曾经踩过：-(-size // s) ** 2 由于运算符优先级返回负数
    for size in (320, 416, 640, 800):
        assert candidate_count(size, (4, 8, 16, 32)) > 0


def test_min_resolvable_px_formula():
    # 1280×960 相机：1.5 × stride × 1280 / imgsz
    assert min_resolvable_px((1280, 960), 640, 8) == 24.0
    assert min_resolvable_px((1280, 960), 640, 4) == 12.0
    assert min_resolvable_px((1280, 960), 416, 8) == 36.9
    assert min_resolvable_px((1280, 960), 800, 4) == 9.6


def test_yoloxsp2_has_p2_output_and_more_params():
    base = YOLOXS(num_classes=1).eval()
    p2 = YOLOXSP2(num_classes=1).eval()
    with torch.no_grad():
        out_base = base(torch.randn(1, 3, 128, 128))
        out_p2 = p2(torch.randn(1, 3, 128, 128))
    assert len(out_base) == 3 and len(out_p2) == 4
    assert out_p2[0].shape[-2] == 32        # stride 4
    assert out_p2[1].shape[-2] == 16        # stride 8，与 base 的 P3 对齐
    assert count_params(p2) > count_params(base)


def test_markdown_renders_matrix():
    payload = {
        "camera": {"width": 1280, "height": 960},
        "rows": [
            {"size": 640, "variant": "base", "params_m": 9.86, "candidates": 8400,
             "min_resolvable_px": 24.0, "torch_cpu_fp32_ms": 134.1,
             "torch_cpu_fp32_min_ms": 134.1, "ort_int8_static_ms": 26.8,
             "ort_int8_static_min_ms": 26.8, "ort_cuda_ms": None},
            {"size": 640, "variant": "p2", "params_m": 10.12, "candidates": 34000,
             "min_resolvable_px": 12.0, "torch_cpu_fp32_ms": 275.0,
             "torch_cpu_fp32_min_ms": 275.0, "ort_int8_static_ms": 33.6,
             "ort_int8_static_min_ms": 33.6, "ort_cuda_ms": None},
        ],
    }
    text = to_markdown(payload)
    assert "1280×960" in text
    assert "34000" in text
    assert "26.8 ms" in text
    assert "-" in text          # ORT-CUDA 未测显示为占位
