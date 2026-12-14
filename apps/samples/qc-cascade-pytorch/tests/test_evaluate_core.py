"""评估判据（无 torch）：一对一匹配、候选表、联合标定。"""

import numpy as np
import pytest

from qc_cascade.evaluate import (
    Candidate,
    build_candidates,
    calibrate_candidates,
    greedy_match,
)


def test_greedy_match_is_one_to_one():
    det_boxes = [[0, 0, 10, 10], [0, 0, 10, 10], [50, 50, 60, 60]]
    det_scores = [0.9, 0.8, 0.7]
    gt_boxes = [[0, 0, 10, 10], [50, 50, 60, 60]]
    matches = greedy_match(det_boxes, det_scores, gt_boxes)
    assert matches == {0: 0, 2: 1}


def test_greedy_match_rejects_length_mismatch():
    with pytest.raises(ValueError):
        greedy_match([[0, 0, 1, 1]], [0.9, 0.8], [[0, 0, 1, 1]])


def test_candidates_use_background_probability_and_unique_gt():
    cls_probs = np.array([[0.7, 0.2, 0.1], [0.1, 0.2, 0.7]])
    candidates = build_candidates(
        "img", [[0, 0, 10, 10], [20, 20, 30, 30]], [0.9, 0.8],
        cls_probs, [[0, 0, 10, 10]], [0])
    assert candidates[0].is_defect and candidates[0].gt_id == 0
    assert candidates[0].cls_prob == pytest.approx(0.9)
    assert candidates[0].pred_id == 0
    assert not candidates[1].is_defect and candidates[1].gt_id is None
    assert candidates[1].pred_id == -1
    assert candidates[1].cls_prob == pytest.approx(0.3)


def test_candidates_reject_bad_probability_shape():
    with pytest.raises(ValueError):
        build_candidates("img", [[0, 0, 10, 10]], [0.9], np.ones((2, 3)),
                         [[0, 0, 10, 10]], [0])


def test_calibrate_candidates_prefers_no_false_positive():
    candidates = [
        Candidate("img", (0, 0, 5, 5), 0.9, 0.95, 0, True, 0),
        Candidate("img", (10, 10, 20, 20), 0.4, 0.10, -1, False, None),
    ]
    best, rows = calibrate_candidates(
        candidates, n_gt=1, n_images=1,
        det_grid=np.array([0.5]), cls_grid=np.array([0.5]))
    assert len(rows) == 1
    assert best.recall == pytest.approx(1.0)
    assert best.fp == 0
    assert best.fn == 0


def test_calibrate_candidates_rejects_empty_table():
    with pytest.raises(ValueError):
        calibrate_candidates([], n_gt=1, n_images=1)
