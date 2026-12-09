"""ROI 清单构造测试：四源配比、确定性抖动、边界。"""

import numpy as np
import pytest

from qc_cascade.manifest import build_roi_records, jitter_box


def _records(**kwargs):
    defaults = dict(
        image_id="img001",
        det_boxes=[[10, 10, 30, 30], [200, 200, 240, 240]],
        det_scores=[0.9, 0.7],
        gt_boxes=[[10, 10, 30, 30]],
        gt_ids=[1],
        img_w=640,
        img_h=480,
    )
    defaults.update(kwargs)
    return build_roi_records(**defaults)


def test_tp_and_fp_split():
    records = _records()
    sources = [r.source for r in records]
    assert sources.count("tp") == 1
    assert sources.count("fp") == 1
    assert sources.count("gt_jitter") == 1
    tp = next(r for r in records if r.source == "tp")
    fp = next(r for r in records if r.source == "fp")
    assert tp.label == 1 and tp.iou >= 0.5
    assert fp.label == -1 and fp.iou < 0.5


def test_background_records_are_added():
    records = _records(n_background=3)
    assert [r.source for r in records].count("background") == 3
    for r in records:
        if r.source == "background":
            assert r.label == -1


def test_no_gt_yields_no_jitter_but_fp_kept():
    records = _records(gt_boxes=[], gt_ids=[])
    assert [r.source for r in records].count("gt_jitter") == 0
    assert [r.source for r in records].count("fp") == 2


def test_records_are_deterministic_for_same_seed():
    a = _records(rng=np.random.default_rng(42))
    b = _records(rng=np.random.default_rng(42))
    assert [r.as_dict() for r in a] == [r.as_dict() for r in b]


def test_detections_sorted_by_score():
    records = _records(det_scores=[0.7, 0.9])
    assert records[0].det_score >= records[1].det_score


def test_duplicate_match_marks_second_as_fp():
    """两个候选命中同一个真值：只允许第一个成为 tp，第二个必须是 fp。"""
    records = build_roi_records(
        "img002",
        det_boxes=[[10, 10, 30, 30], [11, 11, 31, 31]],
        det_scores=[0.9, 0.8],
        gt_boxes=[[10, 10, 30, 30]],
        gt_ids=[2],
        img_w=640,
        img_h=480,
    )
    sources = [r.source for r in records]
    assert sources.count("tp") == 1
    assert sources.count("fp") == 1


def test_jitter_box_stays_inside_image():
    rng = np.random.default_rng(3)
    for _ in range(200):
        x1, y1, x2, y2 = jitter_box((10, 20, 50, 90), 640, 480, rng)
        assert 0 <= x1 < x2 <= 639
        assert 0 <= y1 < y2 <= 479


def test_validation_errors():
    with pytest.raises(ValueError):
        build_roi_records("i", [[0, 0, 5, 5]], [0.9, 0.8], [], [], img_w=100, img_h=100)
    with pytest.raises(ValueError):
        build_roi_records("i", [[0, 0, 5, 5]], [0.9], [[0, 0, 5, 5]], [], img_w=100, img_h=100)
