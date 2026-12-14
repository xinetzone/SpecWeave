"""训练冒烟：1 epoch / 1 iter 验证"能训、能存、能重建"，不验证收敛。"""

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("torchvision")

from PIL import Image  # noqa: E402

from qc_cascade.train_cls import train_classifier  # noqa: E402
from qc_cascade.train_det import train_detector  # noqa: E402
from qc_cascade.weights import (  # noqa: E402
    build_classifier_from_checkpoint,
    build_detector_from_checkpoint,
)


def _write_dataset(tmp_path, n=3):
    images = tmp_path / "images"
    labels = tmp_path / "labels"
    images.mkdir(parents=True, exist_ok=True)
    labels.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(0)
    for index in range(n):
        stem = f"img_{index}"
        Image.fromarray(rng.integers(0, 255, (48, 64, 3), dtype=np.uint8)).save(
            images / f"{stem}.png")
        (labels / f"{stem}.txt").write_text("0 0.5 0.5 0.25 0.25\n", encoding="utf-8")
    return images, labels


def test_detector_training_smoke(tmp_path):
    images, labels = _write_dataset(tmp_path)
    out = tmp_path / "detector.pt"
    meta = train_detector(
        images, labels, out,
        num_defect_classes=1, epochs=1, batch_size=1, val_ratio=0.34, seed=0,
        device="cpu", pretrained_backbone=False, min_size=64, max_size=64,
        max_iters=1, log=lambda *_: None,
    )
    assert meta["num_classes"] == 2
    assert out.exists()
    model, loaded = build_detector_from_checkpoint(out)
    assert loaded["kind"] == "detector"
    preds = model([torch.rand(3, 48, 64)])
    assert len(preds) == 1


def test_classifier_training_smoke(tmp_path):
    images, labels = _write_dataset(tmp_path)
    out = tmp_path / "classifier.pt"
    meta = train_classifier(
        images, labels, out,
        detector_weights=None, num_defect_classes=1, arch="resnet18",
        backend="torchvision", epochs=1, batch_size=2, crop_size=32,
        val_ratio=0.34, seed=0, device="cpu", max_iters=1, log=lambda *_: None,
    )
    assert meta["num_classes"] == 2
    assert meta["data"]["n_records"] > 0
    assert out.exists()
    model, loaded = build_classifier_from_checkpoint(out)
    assert loaded["kind"] == "classifier"
    logits = model(torch.rand(2, 3, 32, 32))
    assert logits.shape == (2, 2)
