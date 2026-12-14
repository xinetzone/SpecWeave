"""检测段训练：YOLO 标注 → FasterRCNN 微调 → 权重包（含验证集召回）。

用法：
    python -m qc_cascade.train_det --images data/synthetic/images \
        --labels data/synthetic/labels --out artifacts/detector.pt --epochs 8

边界：这是"把链路跑通"的最小训练器——单进程、无增强策略、无学习率调度。
真实产线仍需按调研包第 04 章的配方接数据增强、难例挖掘与更长训练。
"""

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import torch
from torch.utils.data import DataLoader, Subset

from .dataset import YoloDetectionDataset, detection_collate
from .evaluate import greedy_match
from .models import build_detector, resolve_device
from .split import split_indices
from .weights import save_checkpoint


def _to_device(targets, device):
    return [{key: value.to(device) for key, value in target.items()} for target in targets]


@torch.no_grad()
def evaluate_detection_recall(model, loader, device, *, iou_thr: float = 0.5):
    """按 IoU 一对一匹配统计检测段召回，返回 (命中数, 真值数)。"""
    model.eval()
    matched = total = 0
    for images, targets in loader:
        images = [image.to(device) for image in images]
        outputs = model(images)
        for output, target in zip(outputs, targets):
            gt_boxes = target["boxes"]
            total += len(gt_boxes)
            matches = greedy_match(
                output["boxes"].detach().cpu(),
                output["scores"].detach().cpu(),
                gt_boxes,
                iou_thr=iou_thr,
            )
            matched += len(matches)
    return matched, total


def train_detector(
    images_dir,
    labels_dir,
    out_path,
    *,
    num_defect_classes: int = 3,
    arch: str = "fasterrcnn_mobilenet_v3_large_fpn",
    epochs: int = 8,
    batch_size: int = 2,
    lr: float = 0.005,
    momentum: float = 0.9,
    weight_decay: float = 5e-4,
    val_ratio: float = 0.25,
    seed: int = 0,
    device: str = "auto",
    pretrained_backbone: bool = False,
    min_size: int = 320,
    max_size: int = 480,
    max_iters: int = 0,
    log=print,
) -> dict:
    """训练检测段并保存权重包，返回元数据。"""
    torch.manual_seed(seed)
    dev = resolve_device(device)
    dataset = YoloDetectionDataset(images_dir, labels_dir, num_defect_classes)
    train_idx, val_idx = split_indices(len(dataset), val_ratio, seed)
    if not train_idx:
        raise ValueError("训练集为空")

    train_loader = DataLoader(
        Subset(dataset, train_idx), batch_size=batch_size, shuffle=True,
        collate_fn=detection_collate, num_workers=0)
    val_loader = None
    if val_idx:
        val_loader = DataLoader(
            Subset(dataset, val_idx), batch_size=batch_size, shuffle=False,
            collate_fn=detection_collate, num_workers=0)

    model = build_detector(
        arch,
        num_classes=1 + int(num_defect_classes),
        pretrained_backbone=pretrained_backbone,
        min_size=min_size,
        max_size=max_size,
    ).to(dev)
    optimizer = torch.optim.SGD(
        [p for p in model.parameters() if p.requires_grad],
        lr=lr, momentum=momentum, weight_decay=weight_decay)

    started = time.perf_counter()
    history = []
    for epoch in range(1, epochs + 1):
        model.train()
        total_loss, steps = 0.0, 0
        for step, (images, targets) in enumerate(train_loader, 1):
            images = [image.to(dev) for image in images]
            targets = _to_device(targets, dev)
            loss_dict = model(images, targets)
            loss = sum(loss_dict.values())
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total_loss += float(loss.detach())
            steps += 1
            if max_iters and step >= max_iters:
                break
        entry = {
            "epoch": epoch,
            "loss": round(total_loss / max(steps, 1), 4),
        }
        if val_loader is not None:
            matched, total = evaluate_detection_recall(model, val_loader, dev)
            entry["val_matched"] = matched
            entry["val_gt"] = total
            entry["val_recall"] = round(matched / total, 4) if total else None
        history.append(entry)
        log(f"[det] epoch {epoch}/{epochs} loss={entry['loss']}"
            + (f" val_recall={entry.get('val_recall')}" if val_loader is not None else ""))

    meta = {
        "source": "qc_cascade.train_det",
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "kind": "detector",
        "arch": arch,
        "num_classes": 1 + int(num_defect_classes),
        "num_defect_classes": int(num_defect_classes),
        "classes": ["__background__"] + [f"defect_{i}" for i in range(num_defect_classes)],
        "det_args": {"min_size": int(min_size), "max_size": int(max_size),
                     "pretrained_backbone": bool(pretrained_backbone)},
        "train": {
            "epochs": epochs,
            "batch_size": batch_size,
            "lr": lr,
            "momentum": momentum,
            "weight_decay": weight_decay,
            "val_ratio": val_ratio,
            "seed": seed,
            "max_iters": max_iters,
            "n_train": len(train_idx),
            "n_val": len(val_idx),
        },
        "metrics": {"history": history},
        "elapsed_s": round(time.perf_counter() - started, 3),
    }
    save_checkpoint(out_path, model, meta=meta)
    log(f"[det] 权重已写入 {Path(out_path)}")
    return meta


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="检测段训练（FasterRCNN 微调）")
    parser.add_argument("--images", required=True)
    parser.add_argument("--labels", required=True)
    parser.add_argument("--out", default="artifacts/detector.pt")
    parser.add_argument("--num-defect-classes", type=int, default=3)
    parser.add_argument("--arch", default="fasterrcnn_mobilenet_v3_large_fpn")
    parser.add_argument("--epochs", type=int, default=8)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--lr", type=float, default=0.005)
    parser.add_argument("--val-ratio", type=float, default=0.25)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--pretrained-backbone", action="store_true",
                        help="使用 ImageNet 预训练骨干（需联网或本地缓存）")
    parser.add_argument("--min-size", type=int, default=320)
    parser.add_argument("--max-size", type=int, default=480)
    parser.add_argument("--max-iters", type=int, default=0,
                        help="每个 epoch 的最大迭代数（0 表示不限，冒烟用）")
    args = parser.parse_args(argv)

    meta = train_detector(
        args.images,
        args.labels,
        args.out,
        num_defect_classes=args.num_defect_classes,
        arch=args.arch,
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        val_ratio=args.val_ratio,
        seed=args.seed,
        device=args.device,
        pretrained_backbone=args.pretrained_backbone,
        min_size=args.min_size,
        max_size=args.max_size,
        max_iters=args.max_iters,
    )
    print(json.dumps({k: meta[k] for k in ("arch", "num_classes", "metrics", "elapsed_s")},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
