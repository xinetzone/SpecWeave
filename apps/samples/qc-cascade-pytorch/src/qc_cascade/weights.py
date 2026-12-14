"""权重包：state_dict + 元数据，加载时按元数据重建结构。

文件格式（`torch.save` 的 dict）::

    {
        "format_version": 1,
        "meta": {"kind": "detector" | "classifier", "arch": ..., "num_classes": ...},
        "state_dict": {...},
    }

为什么把 meta 一起存：骨干名、类别数、crop_size、归一化均值都决定结构与输入
约定。只存 state_dict 时，"换台机器加载"只能靠猜，猜错往往在推理时才炸。
"""

from pathlib import Path

import torch

from .models import (
    IMAGENET_MEAN,
    IMAGENET_STD,
    NormalizedClassifier,
    build_classifier,
    build_detector,
)

FORMAT_VERSION = 1
KINDS = ("detector", "classifier")


def save_checkpoint(path, model, *, meta: dict) -> Path:
    """保存权重包；meta 至少要有 kind/arch/num_classes。"""
    path = Path(path)
    if not isinstance(meta, dict) or meta.get("kind") not in KINDS:
        raise ValueError(f"meta 必须包含 kind ∈ {KINDS}")
    if "arch" not in meta or "num_classes" not in meta:
        raise ValueError("meta 必须包含 arch 与 num_classes")
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "format_version": FORMAT_VERSION,
            "meta": dict(meta),
            "state_dict": model.state_dict(),
        },
        path,
    )
    return path


def load_checkpoint(path, *, map_location="cpu") -> dict:
    """读取并校验权重包，返回原始 payload。"""
    payload = torch.load(Path(path), map_location=map_location, weights_only=False)
    if not isinstance(payload, dict):
        raise ValueError(f"{path} 不是权重包（期望 dict）")
    missing = [key for key in ("format_version", "meta", "state_dict") if key not in payload]
    if missing:
        raise ValueError(f"{path} 缺少字段：{missing}")
    if int(payload["format_version"]) != FORMAT_VERSION:
        raise ValueError(
            f"{path} 的格式版本 {payload['format_version']} 与当前 {FORMAT_VERSION} 不一致")
    meta = payload["meta"]
    if not isinstance(meta, dict) or meta.get("kind") not in KINDS:
        raise ValueError(f"{path} 的 meta.kind 非法：{meta!r}")
    return payload


def build_detector_from_checkpoint(path, *, map_location="cpu"):
    """按权重包重建检测器，返回 (model, meta)。"""
    payload = load_checkpoint(path, map_location=map_location)
    meta = payload["meta"]
    if meta["kind"] != "detector":
        raise ValueError(f"{path} 是 {meta['kind']} 权重，不是检测器")
    det_args = dict(meta.get("det_args") or {})
    model = build_detector(
        meta["arch"],
        num_classes=int(meta["num_classes"]),
        pretrained_backbone=False,
        min_size=det_args.get("min_size"),
        max_size=det_args.get("max_size"),
    )
    model.load_state_dict(payload["state_dict"])
    model.eval()
    return model, meta


def build_classifier_from_checkpoint(path, *, map_location="cpu"):
    """按权重包重建分类器（含归一化包装），返回 (model, meta)。"""
    payload = load_checkpoint(path, map_location=map_location)
    meta = payload["meta"]
    if meta["kind"] != "classifier":
        raise ValueError(f"{path} 是 {meta['kind']} 权重，不是分类器")
    backbone = build_classifier(
        meta["arch"],
        num_classes=int(meta["num_classes"]),
        pretrained=False,
        backend=meta.get("backend", "auto"),
    )
    backbone.load_state_dict(payload["state_dict"])
    preprocess = dict(meta.get("preprocess") or {})
    model = NormalizedClassifier(
        backbone,
        preprocess.get("mean", IMAGENET_MEAN),
        preprocess.get("std", IMAGENET_STD),
    )
    model.eval()
    return model, meta
