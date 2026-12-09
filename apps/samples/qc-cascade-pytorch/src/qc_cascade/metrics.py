"""端到端指标与漏检/过杀归因：回答"这次漏检该修哪一段"。"""

from dataclasses import dataclass

import numpy as np

from .geometry import iou_matrix

BACKGROUND_ID = -1


@dataclass(frozen=True)
class CascadeMetrics:
    r_det: float
    r_cls_det: float
    r_cascade: float
    fpr: float
    cand_per_image: float

    def as_dict(self) -> dict:
        return {
            "r_det": self.r_det,
            "r_cls_det": self.r_cls_det,
            "r_cascade": self.r_cascade,
            "fpr": self.fpr,
            "cand_per_image": self.cand_per_image,
        }


def compute_cascade_metrics(
    det_scores,
    cls_probs,
    is_defect,
    *,
    n_gt: int,
    n_images: int,
    tau_det: float,
    tau_cls: float,
) -> CascadeMetrics:
    """计算级联五项指标。

    约定：一个缺陷实例最多对应一个候选（由候选构造阶段保证），因此
    `R_det` 可以直接用"命中缺陷的候选数 / 缺陷实例数"。
    """
    det = np.asarray(det_scores, dtype=float).reshape(-1)
    probs = np.asarray(cls_probs, dtype=float).reshape(-1)
    flags = np.asarray(is_defect, dtype=bool).reshape(-1)
    if not (len(det) == len(probs) == len(flags)):
        raise ValueError("det_scores / cls_probs / is_defect 长度必须一致")
    if n_gt <= 0 or n_images <= 0:
        raise ValueError("n_gt 与 n_images 必须为正数")

    kept = det >= tau_det
    accepted = kept & (probs >= tau_cls)
    tp_det = int((kept & flags).sum())
    tp_acc = int((accepted & flags).sum())
    n_neg = int((~flags).sum())
    fp_acc = int((accepted & ~flags).sum())
    return CascadeMetrics(
        r_det=tp_det / n_gt,
        r_cls_det=(tp_acc / tp_det) if tp_det else 0.0,
        r_cascade=tp_acc / n_gt,
        fpr=(fp_acc / n_neg) if n_neg else 0.0,
        cand_per_image=float(kept.sum() / n_images),
    )


def attribute(
    det_boxes,
    det_scores,
    gt_boxes,
    gt_ids,
    *,
    cls_probs=None,
    pred_ids=None,
    tau_det: float = 0.15,
    tau_cls: float = 0.62,
    iou_high: float = 0.5,
    iou_low: float = 0.3,
    background_id: int = BACKGROUND_ID,
) -> dict:
    """把每个缺陷实例的去向归到五类之一。

    返回形如 {"a_det_miss": n, "b_poor_box": n, "c_cls_background": n,
              "d_wrong_class": n, "ok": n}，五项之和等于缺陷实例数。
    """
    det_boxes = np.asarray(det_boxes, dtype=float).reshape(-1, 4)
    gt_boxes = np.asarray(gt_boxes, dtype=float).reshape(-1, 4)
    det_scores = np.asarray(det_scores, dtype=float).reshape(-1)
    gt_ids = list(gt_ids)
    if len(gt_ids) != len(gt_boxes):
        raise ValueError("gt_ids 与 gt_boxes 长度必须一致")
    if cls_probs is None:
        cls_probs = np.ones(len(det_boxes), dtype=float)
    if pred_ids is None:
        pred_ids = np.full(len(det_boxes), background_id, dtype=int)
    cls_probs = np.asarray(cls_probs, dtype=float).reshape(-1)
    pred_ids = np.asarray(pred_ids).reshape(-1)

    stats = {"a_det_miss": 0, "b_poor_box": 0, "c_cls_background": 0,
             "d_wrong_class": 0, "ok": 0}
    if len(gt_boxes) == 0:
        return stats

    kept = det_scores >= tau_det
    ious = iou_matrix(det_boxes, gt_boxes)  # (n_det, n_gt)
    best_iou = ious.max(axis=0) if len(det_boxes) else np.zeros(len(gt_boxes))
    best_idx = ious.argmax(axis=0) if len(det_boxes) else np.zeros(len(gt_boxes), dtype=int)
    best_kept = kept[best_idx] if len(det_boxes) else np.zeros(len(gt_boxes), dtype=bool)

    for j, gt_id in enumerate(gt_ids):
        b_iou = float(best_iou[j])
        if not best_kept[j] or b_iou < iou_low:
            stats["a_det_miss"] += 1
        elif b_iou < iou_high:
            stats["b_poor_box"] += 1
        else:
            i = int(best_idx[j])
            pred = int(pred_ids[i])
            prob = float(cls_probs[i])
            if pred == background_id or prob < tau_cls:
                stats["c_cls_background"] += 1
            elif pred != int(gt_id):
                stats["d_wrong_class"] += 1
            else:
                stats["ok"] += 1
    return stats
