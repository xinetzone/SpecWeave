"""几何工具测试：外扩、IoU、letterbox 偏移。"""

import numpy as np
import pytest

from qc_cascade.geometry import (
    box_iou,
    clip_box,
    expand_box,
    iou_matrix,
    letterbox_offsets,
)


def test_expand_box_uses_ratio():
    x1, y1, x2, y2 = expand_box((100, 100, 200, 200), img_w=640, img_h=480, ratio=0.1,
                                min_margin=0)
    assert (x1, y1, x2, y2) == pytest.approx((90.0, 90.0, 210.0, 210.0))


def test_expand_box_min_margin_dominates_for_tiny_box():
    x1, y1, x2, y2 = expand_box((100, 100, 104, 104), img_w=640, img_h=480, ratio=0.1,
                                min_margin=8)
    assert (x1, y1, x2, y2) == pytest.approx((92.0, 92.0, 112.0, 112.0))


def test_expand_box_clamps_to_image():
    x1, y1, x2, y2 = expand_box((0, 0, 10, 10), img_w=640, img_h=480, ratio=1.0,
                                min_margin=8)
    assert x1 == 0.0 and y1 == 0.0
    assert x2 <= 639.0 and y2 <= 479.0


def test_expand_box_normalizes_reversed_box():
    forward = expand_box((10, 10, 30, 30), 640, 480)
    reversed_box = expand_box((30, 30, 10, 10), 640, 480)
    assert forward == pytest.approx(reversed_box)


def test_expand_box_rejects_bad_image_size():
    with pytest.raises(ValueError):
        expand_box((0, 0, 1, 1), img_w=0, img_h=10)


def test_box_iou_identical_and_disjoint():
    assert box_iou((0, 0, 10, 10), (0, 0, 10, 10)) == pytest.approx(1.0)
    assert box_iou((0, 0, 10, 10), (20, 20, 30, 30)) == 0.0


def test_box_iou_half_overlap():
    # 交叠 1/3：面积 100 + 100 - 66.67
    iou = box_iou((0, 0, 10, 10), (5, 0, 15, 10))
    assert iou == pytest.approx(50.0 / 150.0)


def test_iou_matrix_shape_and_values():
    matrix = iou_matrix([[0, 0, 10, 10]], [[0, 0, 10, 10], [20, 20, 30, 30]])
    assert matrix.shape == (1, 2)
    assert matrix[0, 0] == pytest.approx(1.0)
    assert matrix[0, 1] == pytest.approx(0.0)


def test_iou_matrix_handles_empty():
    assert iou_matrix([], [[0, 0, 1, 1]]).shape == (0, 1)
    assert iou_matrix([[0, 0, 1, 1]], []).shape == (1, 0)


def test_iou_matrix_matches_scalar():
    boxes = np.array([[0, 0, 10, 10], [5, 5, 20, 20]], dtype=float)
    matrix = iou_matrix(boxes, boxes)
    assert matrix[0, 1] == pytest.approx(box_iou((0, 0, 10, 10), (5, 5, 20, 20)))


def test_letterbox_offsets_keeps_long_side():
    scale, pad_x, pad_y = letterbox_offsets(width=200, height=100, size=224)
    assert scale == pytest.approx(224 / 200)
    assert pad_x == pytest.approx(0.0)
    assert pad_y == pytest.approx((224 - 100 * 224 / 200) / 2)


def test_letterbox_offsets_rejects_empty():
    with pytest.raises(ValueError):
        letterbox_offsets(0, 10, 224)


def test_clip_box_stays_inside():
    assert clip_box((-5, -5, 700, 700), 640, 480) == (0.0, 0.0, 639.0, 479.0)
