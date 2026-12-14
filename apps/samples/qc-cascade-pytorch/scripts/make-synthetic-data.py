#!/usr/bin/env python3
"""生成可复现的合成质检数据（PNG + YOLO 标签），用于打通训练→权重→评估链路。

边界：这不是数据增强工具，也不代表真实缺陷分布。只用高对比色块让整条链在
没有真实产线数据时也能跑通；据此得出的指标不能当作选型或验收依据。
"""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

COLORS = ((220, 40, 40), (40, 200, 60), (60, 70, 230), (230, 200, 40), (200, 60, 200))


def _background(rng, width: int, height: int) -> np.ndarray:
    """深色噪声底 + 低频纹理，避免检测器只学"亮色 = 缺陷"。"""
    base = rng.integers(28, 72, size=(height, width, 3), dtype=np.uint8)
    low = rng.integers(0, 40, size=(height // 16 + 1, width // 16 + 1, 3))
    low = np.repeat(np.repeat(low, 16, axis=0), 16, axis=1)[:height, :width]
    return np.clip(base.astype(np.int16) + low.astype(np.int16) - 20, 0, 255).astype(np.uint8)


def _make_image(rng, width: int, height: int, num_classes: int):
    """生成一张图与对应的 YOLO 标签（cls cx cy w h，归一化）。"""
    image = Image.fromarray(_background(rng, width, height))
    draw = ImageDraw.Draw(image)
    labels = []
    for _ in range(int(rng.integers(1, 4))):
        cls_id = int(rng.integers(0, num_classes))
        short = int(rng.integers(24, max(25, min(width, height) // 3)))
        aspect = float(rng.uniform(0.6, 1.8))
        w = short if aspect >= 1 else int(round(short * aspect))
        h = short if aspect < 1 else int(round(short / aspect))
        w = max(16, min(w, width - 8))
        h = max(16, min(h, height - 8))
        x1 = int(rng.integers(4, max(5, width - w - 3)))
        y1 = int(rng.integers(4, max(5, height - h - 3)))
        x2, y2 = x1 + w, y1 + h
        draw.rectangle([x1, y1, x2, y2], fill=COLORS[cls_id % len(COLORS)])
        labels.append((
            cls_id,
            (x1 + x2) / 2.0 / width,
            (y1 + y2) / 2.0 / height,
            (x2 - x1) / float(width),
            (y2 - y1) / float(height),
        ))
    return image, labels


def write_split(out_dir: Path, split: str, count: int, *, width: int, height: int,
                num_classes: int, seed: int) -> dict:
    images_dir = out_dir / "images"
    labels_dir = out_dir / "labels"
    images_dir.mkdir(parents=True, exist_ok=True)
    labels_dir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(seed)
    n_defects = 0
    for index in range(count):
        image, labels = _make_image(rng, width, height, num_classes)
        stem = f"{split}_{index:04d}"
        image.save(images_dir / f"{stem}.png")
        lines = [
            f"{cls} {cx:.6f} {cy:.6f} {bw:.6f} {bh:.6f}"
            for cls, cx, cy, bw, bh in labels
        ]
        (labels_dir / f"{stem}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
        n_defects += len(labels)
    return {"images": count, "defects": n_defects}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="生成合成质检数据（PNG + YOLO 标签）")
    parser.add_argument("--out", default="data/synthetic")
    parser.add_argument("--train", type=int, default=32)
    parser.add_argument("--val", type=int, default=12)
    parser.add_argument("--width", type=int, default=320)
    parser.add_argument("--height", type=int, default=240)
    parser.add_argument("--num-classes", type=int, default=3)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--clean", action="store_true", help="先清掉旧 png/txt")
    args = parser.parse_args(argv)

    if args.train < 1 or args.val < 0:
        parser.error("--train 必须 ≥ 1，--val 不能为负")
    if args.num_classes < 1:
        parser.error("--num-classes 必须 ≥ 1")
    if args.width < 64 or args.height < 64:
        parser.error("图像尺寸至少 64×64")

    out_dir = Path(args.out)
    if args.clean:
        for folder, pattern in (("images", "*.png"), ("labels", "*.txt")):
            target = out_dir / folder
            if target.is_dir():
                for path in target.glob(pattern):
                    path.unlink()

    manifest = {
        "source": "scripts/make-synthetic-data.py",
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "seed": args.seed,
        "size": [args.width, args.height],
        "num_defect_classes": args.num_classes,
        "note": "合成数据仅用于链路验证，指标不代表真实产线表现",
        "splits": {
            "train": write_split(out_dir, "train", args.train, width=args.width,
                                 height=args.height, num_classes=args.num_classes,
                                 seed=args.seed),
            "val": write_split(out_dir, "val", args.val, width=args.width,
                               height=args.height, num_classes=args.num_classes,
                               seed=args.seed + 1),
        },
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "dataset.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest["splits"], ensure_ascii=False, indent=2))
    print(f"[data] 已写入 {out_dir}（images/ + labels/ + dataset.json）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
