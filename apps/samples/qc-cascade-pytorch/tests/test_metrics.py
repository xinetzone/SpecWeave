"""端到端指标与归因测试。"""

import pytest

from qc_cascade.metrics import attribute, compute_cascade_metrics

GT = [[10.0, 10.0, 20.0, 20.0]]


def test_cascade_metrics_basic():
    m = compute_cascade_metrics([0.9, 0.8, 0.2], [0.9, 0.3, 0.9], [True, True, False],
                                n_gt=2, n_images=2, tau_det=0.5, tau_cls=0.5)
    assert m.r_det == pytest.approx(1.0)      # 两个缺陷都检出了
    assert m.r_cls_det == pytest.approx(0.5)  # 其中一个被分类段否掉
    assert m.r_cascade == pytest.approx(0.5)
    assert m.fpr == pytest.approx(0.0)
    assert m.cand_per_image == pytest.approx(1.0)
    assert set(m.as_dict()) == {"r_det", "r_cls_det", "r_cascade", "fpr", "cand_per_image"}


def test_cascade_metrics_false_positive_rate():
    m = compute_cascade_metrics([0.9, 0.9], [0.9, 0.9], [False, False],
                                n_gt=1, n_images=1, tau_det=0.1, tau_cls=0.5)
    assert m.r_cascade == 0.0
    assert m.fpr == pytest.approx(1.0)


def test_cascade_metrics_validation():
    with pytest.raises(ValueError):
        compute_cascade_metrics([0.9], [0.9, 0.1], [True], n_gt=1, n_images=1,
                                tau_det=0.1, tau_cls=0.5)
    with pytest.raises(ValueError):
        compute_cascade_metrics([0.9], [0.9], [True], n_gt=0, n_images=1,
                                tau_det=0.1, tau_cls=0.5)


def test_attribute_ok():
    stats = attribute(GT, [0.9], GT, [0], cls_probs=[0.9], pred_ids=[0])
    assert stats["ok"] == 1
    assert sum(stats.values()) == 1


def test_attribute_detection_miss_when_no_candidate():
    stats = attribute([], [], GT, [0])
    assert stats["a_det_miss"] == 1


def test_attribute_detection_miss_when_below_threshold():
    stats = attribute(GT, [0.05], GT, [0], cls_probs=[0.9], pred_ids=[0],
                      tau_det=0.15)
    assert stats["a_det_miss"] == 1


def test_attribute_poor_box():
    loose = [[10.0, 10.0, 16.3, 16.3]]  # IoU ≈ 0.40，落在 0.3~0.5 之间
    stats = attribute(loose, [0.9], GT, [0], cls_probs=[0.9], pred_ids=[0])
    assert stats["b_poor_box"] == 1


def test_attribute_rejected_by_classifier():
    stats = attribute(GT, [0.9], GT, [0], cls_probs=[0.3], pred_ids=[0])
    assert stats["c_cls_background"] == 1


def test_attribute_predicted_as_background():
    stats = attribute(GT, [0.9], GT, [0], cls_probs=[0.95], pred_ids=[-1])
    assert stats["c_cls_background"] == 1


def test_attribute_wrong_class():
    stats = attribute(GT, [0.9], GT, [0], cls_probs=[0.9], pred_ids=[3])
    assert stats["d_wrong_class"] == 1


def test_attribute_counts_match_gt_count():
    gt = [[10.0, 10.0, 20.0, 20.0], [100.0, 100.0, 140.0, 140.0]]
    stats = attribute([[10.0, 10.0, 20.0, 20.0]], [0.9], gt, [0, 1],
                      cls_probs=[0.9], pred_ids=[0])
    assert sum(stats.values()) == 2
    assert stats["ok"] == 1 and stats["a_det_miss"] == 1


def test_attribute_validation():
    with pytest.raises(ValueError):
        attribute(GT, [0.9], GT, [0, 1])
