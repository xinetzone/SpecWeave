"""输入分辨率决策：416 vs 640 的"可表示性"分析与召回对比骨架。

两段式设计：

- **阶段 1（不需要权重，标注齐全即可做）**：用标签的缺陷尺寸直方图 + 特征图网格，
  判断某个输入尺寸下"哪些缺陷根本不可能被表示"，给出可表示覆盖率。
- **阶段 2（有训练好的权重时）**：同一批验证图在 416 / 640 上跑推理，比每类召回，
  验证阶段 1 的预测。

为什么阶段 1 有价值：单阶段检测器最细的格子是 stride 8，输入缩放到 S 后，
原图 d 像素的缺陷只占 d·S/(8·max(W,H)) 个格子。小于 1.5 个格子基本学不出来——
这是几何事实，不需要训练就能判定，能提前避免"训练完才发现 416 根本看不见小缺陷"。
"""

from dataclasses import dataclass
from pathlib import Path

import numpy as np

# 缺陷短边分档（原图像素）
BUCKETS = ((0, 16, "tiny(<16)"), (16, 32, "small(16-32)"),
           (32, 64, "medium(32-64)"), (64, 10 ** 9, "large(>=64)"))


@dataclass(frozen=True)
class DefectBox:
    cls_id: int
    cx: float
    cy: float
    w: float
    h: float          # YOLO 归一化
    img_w: int = 0
    img_h: int = 0

    @property
    def short_side_px(self) -> float:
        if self.img_w <= 0 or self.img_h <= 0:
            raise ValueError("缺少图像尺寸，无法换算像素边长")
        return float(min(self.w * self.img_w, self.h * self.img_h))


def parse_yolo_label_file(path, img_w: int, img_h: int) -> list[DefectBox]:
    """解析单个 YOLO txt（`cls cx cy w h`，归一化）。空文件返回空列表。"""
    if img_w <= 0 or img_h <= 0:
        raise ValueError("img_w/img_h 必须为正数")
    boxes = []
    for line_no, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 5:
            raise ValueError(f"{path}:{line_no} 期望 5 个字段，实际 {len(parts)}")
        cls_id = int(float(parts[0]))
        cx, cy, w, h = (float(v) for v in parts[1:])
        for name, value in (("cx", cx), ("cy", cy), ("w", w), ("h", h)):
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{path}:{line_no} 的 {name}={value} 超出 [0,1]")
        boxes.append(DefectBox(cls_id, cx, cy, w, h, img_w, img_h))
    return boxes


def bucket_of(short_side_px: float) -> str:
    for low, high, name in BUCKETS:
        if low <= short_side_px < high:
            return name
    return BUCKETS[-1][2]


def min_resolvable_px(imgsz: int, max_side: int, stride: int = 8, cells: float = 1.5) -> float:
    """在给定输入尺寸下，缺陷短边至少多少原图像素才够 `cells` 个特征格。"""
    if imgsz <= 0 or max_side <= 0:
        raise ValueError("imgsz/max_side 必须为正数")
    if stride <= 0 or cells <= 0:
        raise ValueError("stride/cells 必须为正数")
    scale = imgsz / max_side
    return cells * stride / scale


def cell_size_px(imgsz: int, max_side: int, stride: int = 8) -> float:
    """一个 stride-8 特征格对应多少原图像素。"""
    return stride * max_side / imgsz


def size_histogram(boxes) -> dict:
    hist = {name: 0 for _, _, name in BUCKETS}
    for box in boxes:
        hist[bucket_of(box.short_side_px)] += 1
    hist["total"] = len(boxes)
    return hist


def resolvable_coverage(boxes, imgsz: int, *, stride: int = 8,
                        cells: float = 1.5) -> dict:
    """按分档统计"几何上可表示"的缺陷占比（不是模型召回，是可表示上限）。"""
    stats = {name: {"total": 0, "resolvable": 0} for _, _, name in BUCKETS}
    for box in boxes:
        threshold = min_resolvable_px(imgsz, max(box.img_w, box.img_h), stride, cells)
        item = stats[bucket_of(box.short_side_px)]
        item["total"] += 1
        if box.short_side_px >= threshold:
            item["resolvable"] += 1
    total = sum(v["total"] for v in stats.values())
    resolvable = sum(v["resolvable"] for v in stats.values())
    return {
        "imgsz": imgsz,
        "min_resolvable_px": round(min_resolvable_px(
            imgsz, max(max(b.img_w, b.img_h) for b in boxes)) if boxes else 0.0, 1),
        "buckets": {k: {**v, "ratio": round(v["resolvable"] / v["total"], 3) if v["total"] else None}
                    for k, v in stats.items()},
        "overall_ratio": round(resolvable / total, 3) if total else None,
    }


def decide(coverage_by_size: dict, *, max_drop: float = 0.02,
           min_coverage: float = 0.98) -> dict:
    """按覆盖率给结论。

    两条判据缺一不可：
    - **绝对线**：小输入自身的覆盖率必须 ≥ `min_coverage`，否则"下降很小"毫无意义
      （两个输入都只有 33% 可见时，drop=0 却谁都不能用——这是实测踩过的坑）。
    - **相对线**：大→小的覆盖率下降 ≤ `max_drop`。
    """
    sizes = sorted(coverage_by_size, key=lambda s: int(s))
    if len(sizes) < 2:
        raise ValueError("至少需要两个输入尺寸才能比较")
    large_ratio = coverage_by_size[sizes[-1]]["overall_ratio"]
    small_ratio = coverage_by_size[sizes[0]]["overall_ratio"]
    if large_ratio is None or small_ratio is None:
        raise ValueError("没有缺陷样本，无法判定")

    drop = large_ratio - small_ratio
    if small_ratio < min_coverage and large_ratio < min_coverage:
        verdict = "insufficient_resolution"
        advice = ("两个输入都覆盖不住，需提高输入/相机分辨率、加 P2 头或用切片推理，"
                  "而不是在小输入之间选")
    elif small_ratio < min_coverage or drop > max_drop:
        verdict = "keep_large"
        advice = "小输入会丢失可表示性，保持大输入或改用 GPU 换回延迟预算"
    else:
        verdict = "adopt_small"
        advice = "可以降到小输入，再用阶段 2 的实测召回确认"
    return {
        "large_size": sizes[-1], "small_size": sizes[0],
        "large_ratio": large_ratio, "small_ratio": small_ratio,
        "drop": round(drop, 3), "max_drop": max_drop, "min_coverage": min_coverage,
        "verdict": verdict, "advice": advice,
    }


def recall_by_bucket(gt_boxes, pred_boxes, iou_thr: float = 0.5) -> dict:
    """阶段 2 用：按尺寸分档统计召回（同类别 + IoU≥阈值算命中，贪心一对一）。"""
    from .geometry import iou_matrix

    stats = {name: {"gt": 0, "hit": 0} for _, _, name in BUCKETS}
    if len(gt_boxes) == 0:
        return {k: {**v, "recall": None} for k, v in stats.items()}

    gt_arr = np.asarray([[(b.cx - b.w / 2) * b.img_w, (b.cy - b.h / 2) * b.img_h,
                          (b.cx + b.w / 2) * b.img_w, (b.cy + b.h / 2) * b.img_h]
                         for b in gt_boxes], dtype=float)
    pred_arr = (np.asarray([p[:4] for p in pred_boxes], dtype=float).reshape(-1, 4)
                if len(pred_boxes) else np.zeros((0, 4), dtype=float))
    pred_cls = [int(p[4]) for p in pred_boxes] if len(pred_boxes) else []
    used = set()
    for i, gt in enumerate(gt_boxes):
        name = bucket_of(gt.short_side_px)
        stats[name]["gt"] += 1
        best, best_j = 0.0, -1
        for j, pred in enumerate(pred_arr):
            if j in used or pred_cls[j] != gt.cls_id:
                continue
            score = float(iou_matrix(gt_arr[i:i + 1], pred.reshape(1, 4))[0, 0])
            if score > best:
                best, best_j = score, j
        if best >= iou_thr and best_j >= 0:
            used.add(best_j)
            stats[name]["hit"] += 1
    return {k: {**v, "recall": round(v["hit"] / v["gt"], 3) if v["gt"] else None}
            for k, v in stats.items()}
