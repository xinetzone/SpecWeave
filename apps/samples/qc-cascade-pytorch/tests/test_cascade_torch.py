"""级联推理测试（需要 torch，未安装时整组跳过）。"""

import pytest

torch = pytest.importorskip("torch")

from qc_cascade.cascade import CascadeInference, letterbox_patch  # noqa: E402


class StubDetector:
    def __init__(self, boxes, scores):
        self.boxes = torch.tensor(boxes, dtype=torch.float32).reshape(-1, 4)
        self.scores = torch.tensor(scores, dtype=torch.float32)

    def eval(self):
        return self

    def __call__(self, images):
        return [
            {"boxes": self.boxes.clone(), "scores": self.scores.clone(),
             "labels": torch.ones(len(self.boxes), dtype=torch.long)}
            for _ in images
        ]


class StubClassifier:
    def eval(self):
        return self

    def __call__(self, crops):
        n = crops.shape[0]
        logits = torch.zeros(n, 3)
        logits[:, 0] = 3.0
        logits[:, 2] = -3.0
        return logits


def _image(h=64, w=96):
    return torch.rand(3, h, w)


def _model(boxes, scores, **kwargs):
    params = dict(num_classes=3, det_thr=0.10, cls_thr=0.50, topk=8, crop_size=16)
    params.update(kwargs)
    return CascadeInference(StubDetector(boxes, scores), StubClassifier(), **params)


def test_cascade_filters_by_threshold_and_accepts():
    model = _model([[5, 5, 30, 30], [40, 10, 80, 40], [1, 1, 4, 4]], [0.9, 0.5, 0.05])
    out = model([_image()])[0]
    assert len(out["boxes"]) == 2                     # 0.05 的候选被 τ_det 丢掉
    assert out["cls_probs"].shape == (2, 3)
    assert bool(out["accepted"].all())
    assert out["cls_ids"].tolist() == [0, 0]


def test_cascade_handles_empty_candidates():
    model = _model([[1, 1, 4, 4]], [0.01])
    out = model([_image()])[0]
    assert out["boxes"].shape == (0, 4)
    assert out["cls_probs"].shape == (0, 3)
    assert out["accepted"].tolist() == []
    assert out["cls_ids"].dtype == torch.long


def test_cascade_respects_topk_order():
    boxes = [[1, 1, 10, 10], [20, 1, 30, 10], [40, 1, 50, 10], [60, 1, 70, 10]]
    scores = [0.2, 0.9, 0.4, 0.7]
    model = _model(boxes, scores, topk=2)
    out = model([_image()])[0]
    assert out["det_scores"].tolist() == pytest.approx([0.9, 0.7])


def test_cascade_batch_returns_one_result_per_image():
    model = _model([[5, 5, 30, 30]], [0.9])
    outs = model([_image(), _image()])
    assert len(outs) == 2
    assert all(len(o["boxes"]) == 1 for o in outs)


def test_cascade_rejects_invalid_params():
    with pytest.raises(ValueError):
        CascadeInference(StubDetector([], []), StubClassifier(), num_classes=0)
    with pytest.raises(ValueError):
        CascadeInference(StubDetector([], []), StubClassifier(), num_classes=3, topk=0)


def test_letterbox_patch_shape_and_no_distortion():
    img = torch.rand(3, 100, 200)
    patch = letterbox_patch(img, (0, 0, 199, 9), size=32)   # 极细长区域
    assert patch.shape == (3, 32, 32)
    assert torch.isfinite(patch).all()


def test_letterbox_patch_rejects_invalid_box():
    with pytest.raises(ValueError):
        letterbox_patch(torch.rand(3, 10, 10), (5, 5, 2, 2), size=8)
