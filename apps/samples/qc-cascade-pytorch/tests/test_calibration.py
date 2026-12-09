"""联合标定测试：单点统计、网格最优、成本单调性、候选数约束。"""

import numpy as np
import pytest

from qc_cascade.calibration import (
    WorkPoint,
    calibrate_joint,
    evaluate_workpoint,
    loss_surface,
)

DET = [0.9, 0.8, 0.2]
CLS = [0.9, 0.3, 0.9]
FLAG = [True, True, False]


def test_evaluate_workpoint_counts():
    wp = evaluate_workpoint(DET, CLS, FLAG, n_gt=2, n_images=2,
                            tau_det=0.5, tau_cls=0.5, cost_fn=200.0, cost_fp=2.0)
    assert wp.fn == 1          # 第二个缺陷被分类段否掉
    assert wp.fp == 0          # 唯一的非缺陷候选在 τ_det 之前就被丢弃
    assert wp.recall == pytest.approx(0.5)
    assert wp.cand_per_image == pytest.approx(1.0)
    assert wp.loss == pytest.approx(200.0)


def test_evaluate_workpoint_counts_false_accept():
    wp = evaluate_workpoint([0.9, 0.2], [0.9, 0.9], [True, False], n_gt=1, n_images=1,
                            tau_det=0.1, tau_cls=0.5, cost_fn=10.0, cost_fp=1.0)
    assert wp.fn == 0 and wp.fp == 1
    assert wp.loss == pytest.approx(1.0)


def test_validation_errors():
    with pytest.raises(ValueError):
        evaluate_workpoint([0.9], [0.9, 0.1], [True], n_gt=1, n_images=1,
                           tau_det=0.1, tau_cls=0.5, cost_fn=1.0, cost_fp=1.0)
    with pytest.raises(ValueError):
        evaluate_workpoint([0.9], [0.9], [True], n_gt=0, n_images=1,
                           tau_det=0.1, tau_cls=0.5, cost_fn=1.0, cost_fp=1.0)
    with pytest.raises(ValueError):
        calibrate_joint(DET, CLS, FLAG, n_gt=2, n_images=2, cost_fn=0.0)


def test_calibrate_joint_returns_global_minimum():
    best, rows = calibrate_joint(DET, CLS, FLAG, n_gt=2, n_images=2,
                                 cost_fn=200.0, cost_fp=2.0)
    assert best.loss == pytest.approx(min(r.loss for r in rows))
    assert isinstance(best, WorkPoint)
    assert len(rows) == 23 * 18


def test_cost_matrix_shifts_workpoint():
    """成本矩阵改变工作点；但"往哪调"取决于哪一段有区分度。

    本用例里两个候选的检测分与分类概率完全相同——分类段无法区分，检测段也无法区分，
    因此成本矩阵只能通过 τ_cls 决定"全收"还是"全拒"，τ_det 不动。
    """
    det = [0.3, 0.3]
    cls = [0.9, 0.9]
    flag = [True, False]
    high_fn, _ = calibrate_joint(det, cls, flag, n_gt=1, n_images=1,
                                 cost_fn=1000.0, cost_fp=1.0)
    low_fn, _ = calibrate_joint(det, cls, flag, n_gt=1, n_images=1,
                                cost_fn=1e-4, cost_fp=1.0)
    assert high_fn.recall == pytest.approx(1.0)
    assert low_fn.recall == pytest.approx(0.0)
    assert high_fn.tau_cls < low_fn.tau_cls   # 高漏检成本 → 分类阈值下探
    assert high_fn.fn == 0 and low_fn.fn == 1  # 各自在自己的成本口径下做了相反的取舍


def test_det_threshold_is_the_candidate_count_knob():
    """τ_det 实质是"候选数/节拍"旋钮：分类段能区分时，压到很低也不产生过杀。

    这是本工程最重要的一个约定：精确率与召回的取舍发生在 τ_cls，
    τ_det 的职责是"多交候选但不超预算"（配合 max_cand_per_image 与 topk）。
    """
    det = [0.55] * 10 + [0.15] * 10
    cls = [0.95] * 10 + [0.05] * 10
    flag = [True] * 10 + [False] * 10
    best, _ = calibrate_joint(det, cls, flag, n_gt=10, n_images=10,
                              cost_fn=200.0, cost_fp=2.0)
    assert best.recall == pytest.approx(1.0)
    assert best.fn == 0 and best.fp == 0
    assert best.tau_det <= 0.15     # 检测段压到最低分之下：只买召回
    assert best.tau_cls > 0.05      # 精确率由分类阈值承担（只需高于误报概率）
    assert best.cand_per_image == pytest.approx(2.0)


def test_candidate_budget_is_respected():
    rng = np.random.default_rng(0)
    det = rng.random(200) * 0.6
    cls = rng.random(200)
    flag = rng.random(200) < 0.2
    best, rows = calibrate_joint(det, cls, flag, n_gt=40, n_images=10,
                                 max_cand_per_image=3.0)
    feasible_losses = [r.loss for r in rows if r.cand_per_image <= 3.0]
    assert best.cand_per_image <= 3.0
    assert best.loss == pytest.approx(min(feasible_losses))


def test_loss_surface_roundtrip():
    _, rows = calibrate_joint(DET, CLS, FLAG, n_gt=2, n_images=2,
                              det_grid=[0.1, 0.5], cls_grid=[0.2, 0.8])
    det_vals, cls_vals, surface = loss_surface(rows)
    assert surface.shape == (2, 2)
    assert list(det_vals) == [0.1, 0.5]
    assert list(cls_vals) == [0.2, 0.8]
    assert not np.isnan(surface).any()
