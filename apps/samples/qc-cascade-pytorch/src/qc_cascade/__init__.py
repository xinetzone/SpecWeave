"""qc-cascade：工业质检 MVP 的「检测 + 分类」两段级联参考实现。

四个不依赖 torch 的核心模块（geometry / calibration / metrics / manifest）承载
级联的全部决策逻辑；cascade / models 只在需要真跑推理时导入 torch。
"""

from .calibration import WorkPoint, calibrate_joint, evaluate_workpoint, loss_surface
from .geometry import box_iou, clip_box, expand_box, iou_matrix, letterbox_offsets
from .manifest import RoiRecord, build_roi_records, jitter_box
from .metrics import CascadeMetrics, attribute, compute_cascade_metrics

__all__ = [
    "CascadeMetrics",
    "RoiRecord",
    "WorkPoint",
    "attribute",
    "box_iou",
    "build_roi_records",
    "calibrate_joint",
    "clip_box",
    "compute_cascade_metrics",
    "evaluate_workpoint",
    "expand_box",
    "iou_matrix",
    "jitter_box",
    "letterbox_offsets",
    "loss_surface",
]

__version__ = "0.1.0"
