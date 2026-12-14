"""数据集：YOLO 检测集与 ROI 分类集（需要 torch + torchvision）。"""

import numpy as np
import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("torchvision")

from PIL import Image  # noqa: E402

from qc_cascade.dataset import (  # noqa: E402
    RoiCropDataset,
    YoloDetectionDataset,
    detection_collate,
    list_pairs,
)
from qc_cascade.manifest import RoiRecord  # noqa: E402


def _write_case(root, stem, lines, width=64, height=48):
    images = root / "images"
    labels = root / "labels"
    images.mkdir(parents=True, exist_ok=True)
    labels.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(0)
    Image.fromarray(rng.integers(0, 255, (height, width, 3), dtype=np.uint8)).save(
        images / f"{stem}.png")
    (labels / f"{stem}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_detection_dataset_maps_labels_and_boxes(tmp_path):
    # 归一化框 (0.5,0.5,0.5,0.5) 在 64×48 上对应像素 (16,12)-(48,36)
    _write_case(tmp_path, "a", ["0 0.5 0.5 0.5 0.5"])
    dataset = YoloDetectionDataset(tmp_path / "images", tmp_path / "labels", 2)
    image, target = dataset[0]
    assert image.shape == (3, 48, 64)
    assert image.dtype == torch.float32
    assert float(image.max()) <= 1.0
    assert target["labels"].tolist() == [1]          # YOLO 0 → 检测标签 1
    assert target["boxes"].tolist() == [[16.0, 12.0, 48.0, 36.0]]


def test_detection_dataset_rejects_unknown_class(tmp_path):
    _write_case(tmp_path, "a", ["5 0.5 0.5 0.2 0.2"])
    dataset = YoloDetectionDataset(tmp_path / "images", tmp_path / "labels", 2)
    with pytest.raises(ValueError):
        _ = dataset[0]


def test_list_pairs_requires_matching_image(tmp_path):
    (tmp_path / "labels").mkdir()
    (tmp_path / "labels" / "orphan.txt").write_text("", encoding="utf-8")
    with pytest.raises(FileNotFoundError):
        list_pairs(tmp_path / "images", tmp_path / "labels")


def test_detection_collate_keeps_lists(tmp_path):
    _write_case(tmp_path, "a", ["0 0.5 0.5 0.2 0.2"])
    _write_case(tmp_path, "b", ["1 0.4 0.4 0.2 0.2"])
    dataset = YoloDetectionDataset(tmp_path / "images", tmp_path / "labels", 2)
    images, targets = detection_collate([dataset[0], dataset[1]])
    assert len(images) == len(targets) == 2
    assert targets[1]["labels"].tolist() == [2]


def test_roi_crop_maps_background_to_last_class(tmp_path):
    _write_case(tmp_path, "a", ["0 0.5 0.5 0.2 0.2"])
    records = [
        RoiRecord("a", (10.0, 10.0, 30.0, 30.0), 0, "tp", 0.9, 0.8),
        RoiRecord("a", (5.0, 5.0, 20.0, 20.0), -1, "fp", 0.2, 0.0),
    ]
    dataset = RoiCropDataset(tmp_path / "images", records, num_classes=2, crop_size=32)
    crop, label = dataset[0]
    assert crop.shape == (3, 32, 32)
    assert label.item() == 0
    _, background_label = dataset[1]
    assert background_label.item() == 1


def test_roi_crop_rejects_label_out_of_range(tmp_path):
    _write_case(tmp_path, "a", ["0 0.5 0.5 0.2 0.2"])
    records = [RoiRecord("a", (10.0, 10.0, 30.0, 30.0), 5, "tp", 0.9, 0.8)]
    dataset = RoiCropDataset(tmp_path / "images", records, num_classes=2, crop_size=16)
    with pytest.raises(ValueError):
        _ = dataset[0]
