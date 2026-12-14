"""两段级联推理模块：检测段 → 裁剪（letterbox）→ 分类段 → 二维阈值决策。

本模块依赖 torch；纯几何/标定/指标逻辑在 geometry/calibration/metrics 中，
不导入 torch，便于在无 GPU 环境跑测试。
"""

import torch
import torch.nn.functional as F

from .geometry import expand_box
from .models import IMAGENET_MEAN, IMAGENET_STD

DEFAULT_MEAN = IMAGENET_MEAN
DEFAULT_STD = IMAGENET_STD


def letterbox_patch(img: torch.Tensor, box, size: int = 224) -> torch.Tensor:
    """从已归一化的 (3,H,W) 图像中裁剪一块并 letterbox 到 size×size。

    先补成正方形再缩放，避免细长缺陷（划痕、裂纹）被拉伸变形。
    """
    _, h, w = img.shape
    x1, y1, x2, y2 = (int(round(float(v))) for v in box)
    x1, y1 = max(x1, 0), max(y1, 0)
    x2, y2 = min(x2, w - 1), min(y2, h - 1)
    if x2 < x1 or y2 < y1:
        raise ValueError("裁剪框无效")
    patch = img[:, y1:y2 + 1, x1:x2 + 1]
    ph, pw = patch.shape[-2], patch.shape[-1]
    side = max(ph, pw, 1)
    canvas = torch.zeros((img.shape[0], side, side), dtype=img.dtype, device=img.device)
    top, left = (side - ph) // 2, (side - pw) // 2
    canvas[:, top:top + ph, left:left + pw] = patch
    return F.interpolate(canvas.unsqueeze(0), size=(size, size),
                         mode="bilinear", align_corners=False, antialias=True).squeeze(0)


class CascadeInference(torch.nn.Module):
    """检测段 + 分类段的级联包装。

    detector 需为 torchvision 风格：输入 List[Tensor(3,H,W)]，输出
    List[{"boxes": (K,4) xyxy 像素坐标, "scores": (K,), "labels": (K,)}]。
    classifier 输入 (N,3,size,size)，输出 (N,num_classes) logits，最后一个类是背景。
    """

    def __init__(self, detector, classifier, *, num_classes: int,
                 det_thr: float = 0.15, cls_thr: float = 0.62,
                 topk: int = 32, expand_ratio: float = 0.15,
                 crop_size: int = 224):
        super().__init__()
        if num_classes < 1:
            raise ValueError("num_classes 必须 ≥ 1")
        if topk < 1:
            raise ValueError("topk 必须 ≥ 1")
        self.detector = detector
        self.classifier = classifier
        self.num_classes = num_classes
        self.det_thr = det_thr
        self.cls_thr = cls_thr
        self.topk = topk
        self.expand_ratio = expand_ratio
        self.crop_size = crop_size

    @torch.no_grad()
    def forward(self, images):
        if len(images) == 0:
            return []
        self.detector.eval()
        self.classifier.eval()
        detections = self.detector(images)
        if len(detections) != len(images):
            raise RuntimeError("检测器输出数量与输入图像数量不一致")
        results = []
        for img, det in zip(images, detections):
            _, h, w = img.shape
            boxes = det["boxes"].detach()
            scores = det["scores"].detach()
            order = torch.argsort(scores, descending=True)[: self.topk]
            boxes, scores = boxes[order], scores[order]
            keep = scores >= self.det_thr
            boxes, scores = boxes[keep], scores[keep]

            patches = [
                letterbox_patch(img, expand_box(b.tolist(), w, h, self.expand_ratio),
                                self.crop_size)
                for b in boxes
            ]
            if patches:
                logits = self.classifier(torch.stack(patches))
                probs = logits.softmax(dim=-1)
                cls_scores, cls_ids = probs.max(dim=-1)
                accepted = cls_scores >= self.cls_thr
            else:
                probs = torch.zeros((0, self.num_classes),
                                    dtype=boxes.dtype, device=boxes.device)
                cls_scores = torch.zeros(0, dtype=boxes.dtype, device=boxes.device)
                cls_ids = torch.zeros(0, dtype=torch.long, device=boxes.device)
                accepted = torch.zeros(0, dtype=torch.bool, device=boxes.device)

            results.append({
                "boxes": boxes,
                "det_scores": scores,
                "cls_probs": probs,
                "cls_scores": cls_scores,
                "cls_ids": cls_ids,
                "accepted": accepted,
            })
        return results
