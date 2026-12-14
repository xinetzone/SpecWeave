"""torch 数据集：YOLO 检测数据集 + ROI 分类裁剪数据集。

决策逻辑（标签解析、几何、ROI 清单）都在无 torch 的模块里；本模块只负责
"把磁盘上的图变成张量"和"把 ROI 记录变成分类样本"。
"""

from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset

from .cascade import letterbox_patch
from .geometry import clip_box, expand_box
from .recall_experiment import parse_yolo_label_file

IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png", ".bmp")


def find_image(images_dir, stem: str) -> Path | None:
    """按 stem + 后缀白名单查找图像；找不到返回 None。"""
    images_dir = Path(images_dir)
    for suffix in IMAGE_SUFFIXES:
        candidate = images_dir / f"{stem}{suffix}"
        if candidate.exists():
            return candidate
    return None


def list_pairs(images_dir, labels_dir) -> list[tuple[Path, Path]]:
    """列出 (图像, 标签) 对；标签找不到同名图像直接报错（宁停不猜）。"""
    images_dir, labels_dir = Path(images_dir), Path(labels_dir)
    if not labels_dir.is_dir():
        raise FileNotFoundError(f"标签目录不存在：{labels_dir}")
    pairs = []
    for label_path in sorted(labels_dir.glob("*.txt")):
        image_path = find_image(images_dir, label_path.stem)
        if image_path is None:
            raise FileNotFoundError(f"{label_path.name} 找不到同名图像（{images_dir}）")
        pairs.append((image_path, label_path))
    if not pairs:
        raise FileNotFoundError(f"标签目录里没有 *.txt：{labels_dir}")
    return pairs


def read_rgb(path) -> torch.Tensor:
    """读成 (3,H,W) 的 float32 0~1 张量。"""
    with Image.open(path) as image:
        array = np.array(image.convert("RGB"), dtype=np.uint8)
    return torch.from_numpy(array).permute(2, 0, 1).float() / 255.0


class YoloDetectionDataset(Dataset):
    """检测段数据集：YOLO 标签 → torchvision detection 目标。

    `num_defect_classes` 是缺陷类别数（不含背景）。YOLO 的 cls `0..K-1` 映射为
    `1..K`，0 留给 torchvision 的背景类。
    """

    def __init__(self, images_dir, labels_dir, num_defect_classes: int):
        if num_defect_classes < 1:
            raise ValueError("num_defect_classes 必须 ≥ 1")
        self.pairs = list_pairs(images_dir, labels_dir)
        self.num_defect_classes = int(num_defect_classes)

    def __len__(self) -> int:
        return len(self.pairs)

    def __getitem__(self, index):
        image_path, label_path = self.pairs[index]
        image = read_rgb(image_path)
        _, height, width = image.shape
        boxes, labels = [], []
        for box in parse_yolo_label_file(label_path, width, height):
            if not 0 <= box.cls_id < self.num_defect_classes:
                raise ValueError(
                    f"{label_path.name} 类别 {box.cls_id} 超出 "
                    f"num_defect_classes={self.num_defect_classes}")
            cx, cy = box.cx * width, box.cy * height
            bw, bh = box.w * width, box.h * height
            x1, y1, x2, y2 = clip_box(
                (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), width, height)
            boxes.append([x1, y1, x2, y2])
            labels.append(box.cls_id + 1)
        target = {
            "boxes": torch.tensor(boxes, dtype=torch.float32).reshape(-1, 4),
            "labels": torch.tensor(labels, dtype=torch.int64),
        }
        return image, target


def detection_collate(batch):
    """torchvision detection 的 collate：图像与目标都保持 list。"""
    images, targets = zip(*batch)
    return list(images), list(targets)


class RoiCropDataset(Dataset):
    """分类段数据集：ROI 记录 → letterbox 裁剪块（未做像素归一化）。

    归一化在 `NormalizedClassifier` 里做，训练与推理共用同一个包装。
    `RoiRecord.label == -1` 表示背景，映射到最后一类。
    """

    def __init__(self, images_dir, records, *, num_classes: int,
                 crop_size: int = 224, expand_ratio: float = 0.15,
                 cache_images: bool = True):
        if num_classes < 2:
            raise ValueError("num_classes 必须 ≥ 2（含背景）")
        self.images_dir = Path(images_dir)
        self.records = list(records)
        self.num_classes = int(num_classes)
        self.crop_size = int(crop_size)
        self.expand_ratio = float(expand_ratio)
        self.cache_images = cache_images
        self._cache: dict[str, torch.Tensor] = {}

    def __len__(self) -> int:
        return len(self.records)

    def _image(self, image_id: str) -> torch.Tensor:
        if self.cache_images and image_id in self._cache:
            return self._cache[image_id]
        path = find_image(self.images_dir, image_id)
        if path is None:
            raise FileNotFoundError(f"找不到图像：{image_id}（{self.images_dir}）")
        image = read_rgb(path)
        if self.cache_images:
            self._cache[image_id] = image
        return image

    def __getitem__(self, index):
        record = self.records[index]
        image = self._image(record.image_id)
        _, height, width = image.shape
        box = expand_box(record.box, width, height, self.expand_ratio)
        crop = letterbox_patch(image, box, self.crop_size)
        label = self.num_classes - 1 if record.label < 0 else int(record.label)
        if not 0 <= label < self.num_classes:
            raise ValueError(f"标签 {record.label} 超出 num_classes={self.num_classes}")
        return crop, torch.tensor(label, dtype=torch.int64)
