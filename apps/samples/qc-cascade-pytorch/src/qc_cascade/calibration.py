"""二维阈值联合标定：以业务成本矩阵为目标函数，输出候选级最优工作点。"""

from dataclasses import asdict, dataclass

import numpy as np


@dataclass(frozen=True)
class WorkPoint:
    """一个级联工作点及其在该点上的候选级统计。"""

    tau_det: float
    tau_cls: float
    fn: int
    fp: int
    cand_per_image: float
    loss: float
    recall: float

    def as_dict(self) -> dict:
        return asdict(self)


def _as_arrays(det_scores, cls_probs, is_defect):
    det = np.asarray(det_scores, dtype=float).reshape(-1)
    probs = np.asarray(cls_probs, dtype=float).reshape(-1)
    flags = np.asarray(is_defect, dtype=bool).reshape(-1)
    if not (len(det) == len(probs) == len(flags)):
        raise ValueError("det_scores / cls_probs / is_defect 长度必须一致")
    return det, probs, flags


def evaluate_workpoint(
    det_scores,
    cls_probs,
    is_defect,
    *,
    n_gt: int,
    n_images: int,
    tau_det: float,
    tau_cls: float,
    cost_fn: float,
    cost_fp: float,
) -> WorkPoint:
    """评估单个工作点。`is_defect` 是候选级标签，不是图像级。"""
    det, probs, flags = _as_arrays(det_scores, cls_probs, is_defect)
    if n_gt <= 0:
        raise ValueError("n_gt 必须为正数（没有任何缺陷实例时无法计算召回）")
    if n_images <= 0:
        raise ValueError("n_images 必须为正数")
    kept = det >= tau_det
    accepted = kept & (probs >= tau_cls)
    fn = int(n_gt - (accepted & flags).sum())
    fp = int((accepted & ~flags).sum())
    return WorkPoint(
        tau_det=float(tau_det),
        tau_cls=float(tau_cls),
        fn=fn,
        fp=fp,
        cand_per_image=float(kept.sum() / n_images),
        loss=float(cost_fn * fn + cost_fp * fp),
        recall=float((accepted & flags).sum() / n_gt),
    )


def calibrate_joint(
    det_scores,
    cls_probs,
    is_defect,
    *,
    n_gt: int,
    n_images: int,
    cost_fn: float = 200.0,
    cost_fp: float = 2.0,
    det_grid=None,
    cls_grid=None,
    max_cand_per_image: float = 32.0,
) -> tuple[WorkPoint, list[WorkPoint]]:
    """在 (tau_det, tau_cls) 二维网格上做期望损失最小化。

    返回 (最优工作点, 全部工作点)。当候选数约束无法满足时退化为不加约束的最优。
    """
    if cost_fn <= 0 or cost_fp < 0:
        raise ValueError("cost_fn 必须为正、cost_fp 不能为负")
    det_grid = np.linspace(0.05, 0.60, 23) if det_grid is None else np.asarray(det_grid, float)
    cls_grid = np.linspace(0.10, 0.95, 18) if cls_grid is None else np.asarray(cls_grid, float)

    rows = [
        evaluate_workpoint(
            det_scores,
            cls_probs,
            is_defect,
            n_gt=n_gt,
            n_images=n_images,
            tau_det=float(td),
            tau_cls=float(tc),
            cost_fn=cost_fn,
            cost_fp=cost_fp,
        )
        for td in det_grid
        for tc in cls_grid
    ]
    feasible = [r for r in rows if r.cand_per_image <= max_cand_per_image] or rows
    best = min(feasible, key=lambda r: (r.loss, -r.recall))
    return best, rows


def loss_surface(rows: list[WorkPoint]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """把工作点列表还原成二维损失曲面，便于画工作点图。

    返回 (det_grid, cls_grid, loss)，loss 形状为 (len(det_grid), len(cls_grid))。
    """
    if not rows:
        raise ValueError("rows 不能为空")
    det_vals = np.unique([r.tau_det for r in rows])
    cls_vals = np.unique([r.tau_cls for r in rows])
    index = {(r.tau_det, r.tau_cls): r.loss for r in rows}
    surface = np.full((len(det_vals), len(cls_vals)), np.nan)
    for i, td in enumerate(det_vals):
        for j, tc in enumerate(cls_vals):
            surface[i, j] = index.get((td, tc), np.nan)
    return det_vals, cls_vals, surface
