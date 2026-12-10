"""压测工具测试：只测可确定性验证的纯逻辑与时延记账（不测绝对耗时）。"""

import numpy as np
import pytest

torch = pytest.importorskip("torch")

from qc_cascade.bench import (  # noqa: E402
    interleaved,
    merge_repeats,
    order_items,
    pad_boxes,
    preprocess,
    run_combo,
    summarize,
    summarize_rounds,
    to_markdown,
)


class StubDetector:
    def __init__(self, n=3):
        self.n = n

    def eval(self):
        return self

    def __call__(self, images):
        out = []
        for img in images:
            _, h, w = img.shape
            boxes = torch.tensor([[1.0, 1.0, w / 2, h / 2]] * self.n)
            out.append({"boxes": boxes, "scores": torch.ones(self.n),
                        "labels": torch.ones(self.n)})
        return out


class StubClassifier:
    def eval(self):
        return self

    def __call__(self, crops):
        return torch.zeros(crops.shape[0], 6)


def test_summarize_reports_percentiles():
    stats = summarize(list(range(1, 101)))
    assert stats["n"] == 100
    assert stats["mean"] == pytest.approx(50.5)
    assert stats["p50"] == pytest.approx(50.5)
    assert stats["p95"] == pytest.approx(95.05, abs=0.2)
    assert stats["max"] == pytest.approx(100.0)


def test_summarize_rejects_empty():
    with pytest.raises(ValueError):
        summarize([])


def test_pad_boxes_truncates_and_pads():
    boxes = torch.tensor([[0.0, 0.0, 10.0, 10.0], [5.0, 5.0, 20.0, 20.0]])
    assert len(pad_boxes(boxes, 1, 100, 100)) == 1
    padded = pad_boxes(boxes, 5, 100, 100)
    assert len(padded) == 5
    assert torch.equal(padded[:2], boxes)


def test_pad_boxes_handles_empty_detection():
    empty = torch.zeros((0, 4))
    padded = pad_boxes(empty, 4, 100, 80)
    assert len(padded) == 4
    assert padded[0].tolist() == [0.0, 0.0, 99.0, 79.0]
    with pytest.raises(ValueError):
        pad_boxes(empty, 0, 100, 80)


def test_preprocess_normalizes_chw():
    raw = np.full((8, 6, 3), 255, dtype=np.uint8)
    out = preprocess(raw)
    assert out.shape == (3, 8, 6)
    assert torch.allclose(out, torch.tensor([(1.0 - 0.485) / 0.229,
                                             (1.0 - 0.456) / 0.224,
                                             (1.0 - 0.406) / 0.225]).view(3, 1, 1), atol=1e-4)


def test_run_combo_accounts_every_stage():
    result = run_combo("stub", StubDetector(3), StubClassifier(), height=64, width=96,
                       k=8, iters=3, warmup=1, crop_size=16)
    assert result.candidates == 8
    assert result.det_only_candidates == 3        # 真实候选数被如实记录
    for stage in (result.pre_ms, result.det_ms, result.cls_ms):
        assert stage["p50"] >= 0
    assert result.total_ms["p50"] >= max(result.pre_ms["p50"], result.det_ms["p50"],
                                         result.cls_ms["p50"])
    assert result.total_ms["n"] == 3


def test_run_combo_rejects_zero_iters():
    with pytest.raises(ValueError):
        run_combo("stub", StubDetector(1), StubClassifier(), height=32, width=32,
                  k=2, iters=0)


def test_to_markdown_contains_all_rows():
    result = run_combo("stub", StubDetector(2), StubClassifier(), height=64, width=96,
                       k=4, iters=2, warmup=1, crop_size=16).as_dict()
    payload = {"combos": [result], "candidate_sweep": [result]}
    text = to_markdown(payload)
    assert "| 组合 | 分辨率 | 候选数 |" in text
    assert "| 候选数 | 裁剪+分类 P95 | 端到端 P95 |" in text
    assert "stub" in text


# --- 多轮交替测量（A-5：早期章节的测量口径补齐） ---

def test_summarize_rounds_reports_median_and_spread():
    agg = summarize_rounds([10.0, 20.0, 30.0])
    assert agg["median"] == pytest.approx(20.0)
    assert agg["spread_pct"] == pytest.approx(100.0)      # (30-10)/20
    assert agg["rounds"] == [10.0, 20.0, 30.0]

    single = summarize_rounds([12.5])
    assert single["median"] == 12.5
    assert single["spread_pct"] == 0.0                    # 单轮不编造离散度

    with pytest.raises(ValueError):
        summarize_rounds([])


def test_summarize_rounds_uses_median_not_best():
    # 用最好值报数会把一次侥幸当结论：这里中位必须比最小值大
    agg = summarize_rounds([8.0, 8.0, 40.0])
    assert agg["median"] == 8.0
    assert agg["spread_pct"] > 300


def test_merge_repeats_keeps_schema_and_adds_fields():
    rows = [
        run_combo("stub", StubDetector(2), StubClassifier(), height=64, width=96,
                  k=4, iters=2, warmup=1, crop_size=16).as_dict()
        for _ in range(3)
    ]
    merged = merge_repeats(rows)
    assert merged["rounds"] == 3
    for stage in ("pre_ms", "det_ms", "cls_ms", "total_ms"):
        # 旧键位与含义不变（07/08/09 章引用的 JSON 结构仍有效）
        assert {"n", "mean", "p50", "p95", "p99", "max"} <= set(merged[stage])
        assert len(merged[stage]["p95_rounds"]) == 3
        assert merged[stage]["p95_spread_pct"] >= 0
    with pytest.raises(ValueError):
        merge_repeats([])


def test_interleaved_alternates_direction():
    items = ["a", "b", "c"]
    order = [item for _, _, item in interleaved(items, 3)]
    # 第 2 轮倒序，避免"后跑的条目独自吃掉降频"
    assert order == ["a", "b", "c", "c", "b", "a", "a", "b", "c"]
    keyed = [(r, key) for r, key, _ in interleaved(items, 2, key=str.upper)]
    assert keyed == [(0, "A"), (0, "B"), (0, "C"), (1, "C"), (1, "B"), (1, "A")]


def test_markdown_shows_spread_only_for_multi_round():
    rows = [run_combo("stub", StubDetector(2), StubClassifier(), height=64, width=96,
                      k=4, iters=2, warmup=1, crop_size=16).as_dict() for _ in range(2)]
    single = to_markdown({"combos": [rows[0]], "candidate_sweep": [], "repeats": 1})
    multi = to_markdown({"combos": [merge_repeats(rows)], "candidate_sweep": [], "repeats": 2})
    assert "跨轮离散" not in single
    assert "跨轮离散" in multi
    assert "2 轮同组合连跑" in multi          # 默认 grouped
    interleaved_text = to_markdown({"combos": [merge_repeats(rows)], "candidate_sweep": [],
                                    "repeats": 2, "order": "interleaved"})
    assert "2 轮轮次交替" in interleaved_text


def test_order_items_grouped_vs_interleaved():
    items = ["a", "b"]
    grouped_order = [i for _, _, i in order_items(items, 2, order="grouped")]
    # 同组合连跑：重组合不会把热/内存状态带进轻组合的下一轮
    assert grouped_order == ["a", "a", "b", "b"]
    inter_order = [i for _, _, i in order_items(items, 2, order="interleaved")]
    assert inter_order == ["a", "b", "b", "a"]
    with pytest.raises(ValueError):
        list(order_items(items, 1, order="random"))
