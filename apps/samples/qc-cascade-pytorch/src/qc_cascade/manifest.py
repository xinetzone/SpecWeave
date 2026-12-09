"""ROI 清单构造：把"检测器真实输出"变成分类器的训练数据（detector-in-the-loop）。"""

from dataclasses import asdict, dataclass

import numpy as np

from .geometry import clip_box, iou_matrix

BACKGROUND_ID = -1


@dataclass(frozen=True)
class RoiRecord:
    image_id: str
    box: tuple[float, float, float, float]
    label: int
    source: str  # tp / fp / gt_jitter / background
    det_score: float
    iou: float

    def as_dict(self) -> dict:
        return asdict(self)


def jitter_box(box, img_w: int, img_h: int, rng: np.random.Generator,
               shift: float = 0.10, scale: float = 0.10):
    """对框施加平移/缩放抖动，模拟检测器的定位误差。"""
    x1, y1, x2, y2 = (float(v) for v in box)
    w, h = x2 - x1, y2 - y1
    cx, cy = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    cx += float(rng.uniform(-shift, shift)) * w
    cy += float(rng.uniform(-shift, shift)) * h
    f = 1.0 + float(rng.uniform(-scale, scale))
    w, h = max(w * f, 1.0), max(h * f, 1.0)
    return clip_box((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), img_w, img_h)


def build_roi_records(
    image_id: str,
    det_boxes,
    det_scores,
    gt_boxes,
    gt_ids,
    *,
    img_w: int,
    img_h: int,
    iou_thr: float = 0.5,
    background_id: int = BACKGROUND_ID,
    rng: np.random.Generator | None = None,
    n_background: int = 0,
) -> list[RoiRecord]:
    """按四源配比构造 ROI 清单。

    - 候选与真值 IoU ≥ iou_thr：记为 tp，标签取真值类别
    - 其余候选：记为 fp，标签取 background_id（分类器必须学会否决它们）
    - 每个真值额外产生一条 gt_jitter 记录（无真值时跳过）
    - n_background > 0 时追加随机背景裁剪
    """
    rng = rng or np.random.default_rng(0)
    det_boxes = np.asarray(det_boxes, dtype=float).reshape(-1, 4)
    det_scores = np.asarray(det_scores, dtype=float).reshape(-1)
    gt_boxes = np.asarray(gt_boxes, dtype=float).reshape(-1, 4)
    gt_ids = list(gt_ids)
    if len(det_boxes) != len(det_scores):
        raise ValueError("det_boxes 与 det_scores 数量必须一致")
    if len(gt_boxes) != len(gt_ids):
        raise ValueError("gt_boxes 与 gt_ids 数量必须一致")

    records: list[RoiRecord] = []
    matched_gt: set[int] = set()

    order = np.argsort(-det_scores)
    for idx in order:
        box = det_boxes[idx]
        if len(gt_boxes):
            ious = iou_matrix(box[None, :], gt_boxes)[0]
            j = int(ious.argmax())
            best = float(ious[j])
        else:
            j, best = -1, 0.0
        if best >= iou_thr and j not in matched_gt:
            matched_gt.add(j)
            records.append(RoiRecord(image_id, tuple(box.tolist()), int(gt_ids[j]),
                                     "tp", float(det_scores[idx]), best))
        else:
            records.append(RoiRecord(image_id, tuple(box.tolist()), int(background_id),
                                     "fp", float(det_scores[idx]), best))

    for j, gt in enumerate(gt_boxes):
        jittered = jitter_box(gt, img_w, img_h, rng)
        records.append(RoiRecord(image_id, tuple(float(v) for v in jittered),
                                 int(gt_ids[j]), "gt_jitter", 1.0, 1.0))

    for _ in range(max(0, n_background)):
        w = float(rng.uniform(0.05, 0.25)) * img_w
        h = float(rng.uniform(0.05, 0.25)) * img_h
        x1 = float(rng.uniform(0, max(img_w - w, 1)))
        y1 = float(rng.uniform(0, max(img_h - h, 1)))
        box = clip_box((x1, y1, x1 + w, y1 + h), img_w, img_h)
        records.append(RoiRecord(image_id, tuple(box), int(background_id),
                                 "background", 0.0, 0.0))
    return records
