"""CLI：416 vs 640 的可表示性分析与召回对比。

阶段 1（无需权重）：
    python -m qc_cascade.recall_experiment --labels data/labels --images data/images \
        --imgsz 416 640
    python -m qc_cascade.recall_experiment --theory 1280x960 640x480 --imgsz 416 640 800

阶段 2（有预测结果时）：
    python -m qc_cascade.recall_experiment --recall gt.json pred.json
"""

import argparse
import json
from pathlib import Path

from .recall_experiment import (
    BUCKETS,
    cell_size_px,
    decide,
    min_resolvable_px,
    parse_yolo_label_file,
    recall_by_bucket,
    resolvable_coverage,
    size_histogram,
)

IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png", ".bmp")


def _image_size(path: Path) -> tuple[int, int]:
    from PIL import Image

    with Image.open(path) as img:
        return img.size  # (w, h)


def _find_image(images_dir: Path, stem: str) -> Path | None:
    for suffix in IMAGE_SUFFIXES:
        candidate = images_dir / f"{stem}{suffix}"
        if candidate.exists():
            return candidate
    return None


def collect_boxes(labels_dir: Path, images_dir: Path | None, src_size: tuple[int, int] | None):
    boxes = []
    for label_file in sorted(labels_dir.glob("*.txt")):
        if images_dir is not None:
            image = _find_image(images_dir, label_file.stem)
            if image is None:
                raise FileNotFoundError(f"{label_file.name} 找不到对应图像")
            img_w, img_h = _image_size(image)
        elif src_size is not None:
            img_w, img_h = src_size
        else:
            raise ValueError("必须提供 --images 或 --src-size")
        boxes.extend(parse_yolo_label_file(label_file, img_w, img_h))
    return boxes


def theory_table(camera_sizes, imgsz_list, strides=(8, 16), cells=1.5) -> str:
    rows = ["| 相机 | 输入 | 缩放比 | 一格对应原图 | stride8 最小可表示 | stride16 最小可表示 |",
            "|---|---|---|---|---|---|"]
    for cam_w, cam_h in camera_sizes:
        max_side = max(cam_w, cam_h)
        for imgsz in imgsz_list:
            scale = imgsz / max_side
            rows.append(
                f"| {cam_w}×{cam_h} | {imgsz} | {scale:.2f} | "
                f"{cell_size_px(imgsz, max_side, strides[0]):.1f} px | "
                f"{min_resolvable_px(imgsz, max_side, strides[0], cells):.1f} px | "
                f"{min_resolvable_px(imgsz, max_side, strides[1], cells):.1f} px |")
    return "\n".join(rows)


def stage1_report(boxes, imgsz_list) -> str:
    hist = size_histogram(boxes)
    lines = ["### 缺陷尺寸分布（原图像素短边）", "",
             "| 分档 | 数量 | 占比 |", "|---|---|---|"]
    for _, _, name in BUCKETS:
        count = hist[name]
        ratio = f"{count / hist['total']:.1%}" if hist["total"] else "-"
        lines.append(f"| {name} | {count} | {ratio} |")
    lines.append(f"| **合计** | {hist['total']} | 100% |")

    lines += ["", "### 各输入尺寸的可表示覆盖率（几何上限，非模型召回）", "",
              "| 输入 | 最小可表示短边 | 覆盖占比 |", "|---|---|---|"]
    coverage = {}
    for imgsz in imgsz_list:
        cov = resolvable_coverage(boxes, imgsz)
        coverage[str(imgsz)] = cov
        ratio = f"{cov['overall_ratio']:.1%}" if cov["overall_ratio"] is not None else "-"
        lines.append(f"| {imgsz} | {cov['min_resolvable_px']} px | {ratio} |")

    if len(imgsz_list) >= 2 and all(
            coverage[str(s)]["overall_ratio"] is not None for s in imgsz_list):
        decision = decide(coverage)
        lines += ["", "### 判定", "",
                  f"- 大输入 {decision['large_size']} 覆盖 {decision['large_ratio']:.1%}，"
                  f"小输入 {decision['small_size']} 覆盖 {decision['small_ratio']:.1%}，"
                  f"下降 {decision['drop']:.1%}（阈值 {decision['max_drop']:.0%}）",
                  f"- 结论：**{decision['verdict']}** —— {decision['advice']}"]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="416 vs 640 可表示性分析与召回对比")
    parser.add_argument("--labels", help="YOLO 标签目录（*.txt）")
    parser.add_argument("--images", help="图像目录（用于读取原始尺寸）")
    parser.add_argument("--src-size", help="统一图像尺寸，如 1280x960（无 --images 时必须给）")
    parser.add_argument("--imgsz", type=int, nargs="+", default=[416, 640])
    parser.add_argument("--theory", nargs="+", help="直接打印理论表，如 1280x960 640x480")
    parser.add_argument("--recall", nargs=2, metavar=("GT_JSON", "PRED_JSON"),
                        help="阶段 2：gt/pred JSON（[{cls,cx,cy,w,h}] 归一化）")
    args = parser.parse_args(argv)

    if args.theory:
        camera_sizes = [tuple(int(v) for v in item.lower().split("x")) for item in args.theory]
        print(theory_table(camera_sizes, args.imgsz))
        return 0

    if args.recall:
        from .recall_experiment import DefectBox

        gt_raw = json.loads(Path(args.recall[0]).read_text(encoding="utf-8"))
        pred_raw = json.loads(Path(args.recall[1]).read_text(encoding="utf-8"))
        gt = [DefectBox(int(d["cls"]), d["cx"], d["cy"], d["w"], d["h"],
                        d.get("img_w", 1), d.get("img_h", 1)) for d in gt_raw]
        pred = [(d["x1"], d["y1"], d["x2"], d["y2"], int(d["cls"])) for d in pred_raw]
        result = recall_by_bucket(gt, pred)
        print("| 分档 | GT | 命中 | 召回 |", "|---|---|---|---|")
        for name, item in result.items():
            print(f"| {name} | {item['gt']} | {item['hit']} | {item['recall']} |")
        return 0

    if not args.labels:
        parser.error("需要 --labels（或改用 --theory/--recall）")
    src_size = None
    if args.src_size:
        w, h = (int(v) for v in args.src_size.lower().split("x"))
        src_size = (w, h)
    boxes = collect_boxes(Path(args.labels), Path(args.images) if args.images else None, src_size)
    print(stage1_report(boxes, args.imgsz))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
