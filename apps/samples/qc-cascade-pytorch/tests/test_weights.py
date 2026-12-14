"""权重包：保存/加载/结构重建与元数据校验。"""

import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("torchvision")

from qc_cascade.models import NormalizedClassifier, build_classifier  # noqa: E402
from qc_cascade.weights import (  # noqa: E402
    build_classifier_from_checkpoint,
    load_checkpoint,
    save_checkpoint,
)


def _backbone():
    return build_classifier("resnet18", num_classes=3, pretrained=False, backend="torchvision")


def _meta(kind="classifier"):
    return {
        "kind": kind,
        "arch": "resnet18",
        "backend": "torchvision",
        "num_classes": 3,
        "classes": ["a", "b", "background"],
        "crop_size": 32,
    }


def test_classifier_roundtrip_restores_outputs(tmp_path):
    backbone = _backbone()
    path = save_checkpoint(tmp_path / "c.pt", backbone, meta=_meta())
    loaded, meta = build_classifier_from_checkpoint(path)
    assert meta["classes"] == ["a", "b", "background"]
    crops = torch.rand(2, 3, 32, 32)
    reference = NormalizedClassifier(backbone).eval()
    with torch.no_grad():
        assert torch.allclose(loaded(crops), reference(crops), atol=1e-6)


def test_save_requires_kind_and_structure_fields(tmp_path):
    with pytest.raises(ValueError):
        save_checkpoint(tmp_path / "x.pt", _backbone(), meta={"kind": "classifier", "arch": "resnet18"})
    with pytest.raises(ValueError):
        save_checkpoint(tmp_path / "x.pt", _backbone(), meta={"kind": "other", "arch": "r", "num_classes": 3})


def test_load_rejects_plain_state_dict(tmp_path):
    path = tmp_path / "bad.pt"
    torch.save({"foo": 1}, path)
    with pytest.raises(ValueError):
        load_checkpoint(path)


def test_load_rejects_version_mismatch(tmp_path):
    path = tmp_path / "bad-version.pt"
    torch.save({"format_version": 99, "meta": {"kind": "classifier"}, "state_dict": {}}, path)
    with pytest.raises(ValueError):
        load_checkpoint(path)


def test_build_classifier_rejects_detector_checkpoint(tmp_path):
    path = save_checkpoint(tmp_path / "d.pt", _backbone(), meta=_meta(kind="detector"))
    with pytest.raises(ValueError):
        build_classifier_from_checkpoint(path)
