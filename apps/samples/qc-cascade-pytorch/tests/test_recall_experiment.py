"""分辨率决策实验测试：标签解析、尺寸分档、可表示性数学、决策规则、召回统计。"""

from pathlib import Path

import pytest

from qc_cascade.recall_experiment import (
    DefectBox,
    bucket_of,
    cell_size_px,
    decide,
    min_resolvable_px,
    parse_yolo_label_file,
    recall_by_bucket,
    resolvable_coverage,
    size_histogram,
)


def _box(short_px: float, img=1280, cls=0) -> DefectBox:
    """造一个正方形缺陷，短边恰为 short_px 原图像素。"""
    side = short_px / img
    return DefectBox(cls, 0.5, 0.5, side, side, img, img)


def test_min_resolvable_scales_with_imgsz():
    # 1280 宽相机：416 输入缩放 0.325，一格 24.6 px，1.5 格 = 36.9 px
    assert min_resolvable_px(416, 1280) == pytest.approx(36.92, abs=0.01)
    assert min_resolvable_px(640, 1280) == pytest.approx(24.0, abs=0.01)
    assert min_resolvable_px(640, 640) == pytest.approx(12.0, abs=0.01)


def test_cell_size_px():
    assert cell_size_px(416, 1280) == pytest.approx(24.615, abs=0.01)
    assert cell_size_px(1280, 1280) == pytest.approx(8.0, abs=0.01)


def test_min_resolvable_rejects_bad_input():
    with pytest.raises(ValueError):
        min_resolvable_px(0, 1280)
    with pytest.raises(ValueError):
        min_resolvable_px(416, 0)


def test_bucket_boundaries():
    assert bucket_of(15.9) == "tiny(<16)"
    assert bucket_of(16) == "small(16-32)"
    assert bucket_of(31.9) == "small(16-32)"
    assert bucket_of(32) == "medium(32-64)"
    assert bucket_of(64) == "large(>=64)"


def test_parse_yolo_label_file(tmp_path):
    label = tmp_path / "a.txt"
    label.write_text("0 0.5 0.5 0.1 0.2\n1 0.25 0.25 0.05 0.05\n", encoding="utf-8")
    boxes = parse_yolo_label_file(label, 1000, 800)
    assert [b.cls_id for b in boxes] == [0, 1]
    assert boxes[0].short_side_px == pytest.approx(100.0)   # min(0.1*1000, 0.2*800)
    assert boxes[1].short_side_px == pytest.approx(40.0)


def test_parse_rejects_malformed(tmp_path):
    bad_fields = tmp_path / "b.txt"
    bad_fields.write_text("0 0.5 0.5 0.1\n", encoding="utf-8")
    with pytest.raises(ValueError):
        parse_yolo_label_file(bad_fields, 100, 100)
    bad_range = tmp_path / "c.txt"
    bad_range.write_text("0 1.5 0.5 0.1 0.1\n", encoding="utf-8")
    with pytest.raises(ValueError):
        parse_yolo_label_file(bad_range, 100, 100)


def test_size_histogram_counts():
    boxes = [_box(10), _box(20), _box(20), _box(40), _box(100)]
    hist = size_histogram(boxes)
    assert hist["tiny(<16)"] == 1
    assert hist["small(16-32)"] == 2
    assert hist["medium(32-64)"] == 1
    assert hist["large(>=64)"] == 1
    assert hist["total"] == 5


def test_coverage_drops_when_shrinking_input():
    boxes = [_box(30), _box(30), _box(50)]
    cov416 = resolvable_coverage(boxes, 416)
    cov640 = resolvable_coverage(boxes, 640)
    # 416 阈值 36.9px（只剩 50px 那个），640 阈值 24px（三个都能表示）
    assert cov416["overall_ratio"] == pytest.approx(1 / 3, abs=0.01)
    assert cov640["overall_ratio"] == pytest.approx(1.0, abs=0.01)


def test_decide_keep_large_when_drop_too_big():
    boxes = [_box(30)] * 8 + [_box(200)] * 2
    decision = decide({"416": resolvable_coverage(boxes, 416),
                       "640": resolvable_coverage(boxes, 640)})
    assert decision["verdict"] == "keep_large"
    assert decision["drop"] > 0.5


def test_decide_adopt_small_when_drop_tiny():
    boxes = [_box(120)] * 10
    decision = decide({"416": resolvable_coverage(boxes, 416),
                       "640": resolvable_coverage(boxes, 640)})
    assert decision["verdict"] == "adopt_small"


def test_decide_rejects_when_both_inputs_miss_defects():
    # 回归（实测踩过）：缺陷只有 20px，416 与 640 都覆盖不住 → 降幅 0 但谁都不能用
    boxes = [_box(20)] * 10
    cov = {"416": resolvable_coverage(boxes, 416), "640": resolvable_coverage(boxes, 640)}
    decision = decide(cov)
    assert decision["drop"] == 0.0
    assert decision["verdict"] == "insufficient_resolution"


def test_decide_absolute_floor_cannot_be_bypassed_by_max_drop():
    # 小输入绝对覆盖只剩 80%：即使把相对阈值放到 50%，也必须拒绝
    boxes = [_box(30)] * 8 + [_box(200)] * 2
    cov = {"416": resolvable_coverage(boxes, 416), "640": resolvable_coverage(boxes, 640)}
    assert decide(cov)["verdict"] == "keep_large"
    assert decide(cov, max_drop=0.5)["verdict"] == "keep_large"


def test_recall_by_bucket_matches_classes():
    gt = [DefectBox(0, 0.5, 0.5, 0.1, 0.1, 1000, 1000),      # 100px
          DefectBox(1, 0.2, 0.2, 0.1, 0.1, 1000, 1000)]      # 100px
    # 只预测对第一个（类别 0），第二个漏检；类别不匹配的不算命中
    pred = [(450, 450, 550, 550, 0), (150, 150, 250, 250, 0)]
    stats = recall_by_bucket(gt, pred)
    assert stats["large(>=64)"]["gt"] == 2
    assert stats["large(>=64)"]["hit"] == 1
    assert stats["large(>=64)"]["recall"] == 0.5


def test_recall_by_bucket_ignores_reused_predictions():
    gt = [DefectBox(0, 0.5, 0.5, 0.2, 0.2, 1000, 1000),
          DefectBox(0, 0.5, 0.5, 0.2, 0.2, 1000, 1000)]      # 两个完全重叠的真值
    pred = [(400, 400, 600, 600, 0)]                          # 只有一个预测
    stats = recall_by_bucket(gt, pred)
    assert stats["large(>=64)"]["hit"] == 1


def test_recall_empty_gt():
    stats = recall_by_bucket([], [])
    assert all(item["recall"] is None for item in stats.values())
