"""几何工具：纯 Python/NumPy 实现，不依赖 torch，可在无 GPU 的机器上直接测试。"""

import numpy as np

Box = tuple[float, float, float, float]


def expand_box(
    box: Box,
    img_w: int,
    img_h: int,
    ratio: float = 0.15,
    min_margin: float = 8.0,
) -> Box:
    """按宽高比例外扩检测框，并裁剪到图像范围内。

    ratio 控制相对外扩，min_margin 保证小目标也有足够上下文。两者取大值，
    避免"框很小 → 外扩后仍然没有上下文"的退化。
    """
    if img_w <= 0 or img_h <= 0:
        raise ValueError("img_w/img_h 必须为正数")
    x1, y1, x2, y2 = (float(v) for v in box)
    if x2 < x1 or y2 < y1:
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)
    mx = max((x2 - x1) * ratio, min_margin)
    my = max((y2 - y1) * ratio, min_margin)
    return (
        max(x1 - mx, 0.0),
        max(y1 - my, 0.0),
        min(x2 + mx, float(img_w - 1)),
        min(y2 + my, float(img_h - 1)),
    )


def box_iou(a: Box, b: Box) -> float:
    """两个 xyxy 框的 IoU。"""
    ax1, ay1, ax2, ay2 = (float(v) for v in a)
    bx1, by1, bx2, by2 = (float(v) for v in b)
    inter_w = max(0.0, min(ax2, bx2) - max(ax1, bx1))
    inter_h = max(0.0, min(ay2, by2) - max(ay1, by1))
    inter = inter_w * inter_h
    area_a = max(0.0, ax2 - ax1) * max(0.0, ay2 - ay1)
    area_b = max(0.0, bx2 - bx1) * max(0.0, by2 - by1)
    union = area_a + area_b - inter
    return float(inter / union) if union > 0 else 0.0


def iou_matrix(boxes_a, boxes_b) -> np.ndarray:
    """批量 IoU：返回 (len(boxes_a), len(boxes_b)) 矩阵。"""
    a = np.asarray(boxes_a, dtype=float).reshape(-1, 4)
    b = np.asarray(boxes_b, dtype=float).reshape(-1, 4)
    if a.size == 0 or b.size == 0:
        return np.zeros((len(a), len(b)), dtype=float)
    ax1, ay1, ax2, ay2 = (a[:, i][:, None] for i in range(4))
    bx1, by1, bx2, by2 = (b[:, i][None, :] for i in range(4))
    inter_w = np.clip(np.minimum(ax2, bx2) - np.maximum(ax1, bx1), 0, None)
    inter_h = np.clip(np.minimum(ay2, by2) - np.maximum(ay1, by1), 0, None)
    inter = inter_w * inter_h
    area_a = np.clip(ax2 - ax1, 0, None) * np.clip(ay2 - ay1, 0, None)
    area_b = np.clip(bx2 - bx1, 0, None) * np.clip(by2 - by1, 0, None)
    union = area_a + area_b - inter
    return np.where(union > 0, inter / np.where(union > 0, union, 1.0), 0.0)


def letterbox_offsets(width: int, height: int, size: int) -> tuple[float, float, float]:
    """letterbox 后的缩放比例与左上填充偏移（用于把框坐标映射回裁剪图）。

    先把长边缩放到 size，再居中补零到 size×size。
    """
    if width <= 0 or height <= 0:
        raise ValueError("width/height 必须为正数")
    scale = size / max(width, height)
    pad_x = (size - width * scale) / 2.0
    pad_y = (size - height * scale) / 2.0
    return scale, pad_x, pad_y


def clip_box(box: Box, img_w: int, img_h: int) -> Box:
    """把框裁剪到图像范围内（不改变宽高比例）。"""
    x1, y1, x2, y2 = (float(v) for v in box)
    return (
        min(max(x1, 0.0), float(img_w - 1)),
        min(max(y1, 0.0), float(img_h - 1)),
        min(max(x2, 0.0), float(img_w - 1)),
        min(max(y2, 0.0), float(img_h - 1)),
    )
