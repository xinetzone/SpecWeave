"""模型工厂：把"选哪个检测器/分类器"收敛成两个函数，方便按档位替换骨干。"""

import torch

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


class NormalizedClassifier(torch.nn.Module):
    """把 ImageNet 归一化封装进分类器，训练与推理共用同一个预处理。

    `CascadeInference` 只做裁剪与 letterbox，不做像素归一化；把归一化绑定在
    分类器包装上，避免"训练时归一了、推理时忘了"造成的分布漂移。
    """

    def __init__(self, backbone, mean=IMAGENET_MEAN, std=IMAGENET_STD):
        super().__init__()
        self.backbone = backbone
        self.register_buffer("mean", torch.tensor(mean, dtype=torch.float32).view(1, 3, 1, 1))
        self.register_buffer("std", torch.tensor(std, dtype=torch.float32).view(1, 3, 1, 1))

    def forward(self, crops):
        return self.backbone((crops - self.mean) / self.std)


def resolve_device(name: str = "auto") -> torch.device:
    """把 'auto'/'cpu'/'cuda' 解析成 torch.device。"""
    if name != "auto":
        return torch.device(name)
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def build_detector(name: str = "fasterrcnn_mobilenet_v3_large_fpn",
                   num_classes: int = 2, pretrained_backbone: bool = True,
                   min_size: int | None = None, max_size: int | None = None):
    """构建检测段。默认走 torchvision（BSD-3），可用 YOLOX/RT-DETR 自行替换。

    注意：COCO 权重的类别数与自定义类别数互斥，因此这里固定
    `weights=None` + ImageNet 预训练骨干，检测头随机初始化。

    `min_size/max_size` 为 None 时沿用 torchvision 默认（800/1333）；
    边缘节拍试点通常显式压到 320/480。
    """
    if num_classes < 2:
        raise ValueError("检测段至少要有 1 个缺陷类 + 背景，num_classes 需 ≥ 2")
    try:
        from torchvision.models import MobileNet_V3_Large_Weights
        from torchvision.models.detection import (
            fasterrcnn_mobilenet_v3_large_fpn,
            fasterrcnn_resnet50_fpn_v2,
        )
    except ImportError as exc:  # pragma: no cover - 依赖缺失路径
        raise ImportError("检测段需要 torchvision：pip install 'qc-cascade[torch]'") from exc

    backbone = MobileNet_V3_Large_Weights.DEFAULT if pretrained_backbone else None
    extra = {}
    if min_size is not None:
        extra["min_size"] = int(min_size)
    if max_size is not None:
        extra["max_size"] = int(max_size)
    if name == "fasterrcnn_mobilenet_v3_large_fpn":
        return fasterrcnn_mobilenet_v3_large_fpn(
            weights=None, weights_backbone=backbone, num_classes=num_classes, **extra)
    if name == "fasterrcnn_resnet50_fpn_v2":
        return fasterrcnn_resnet50_fpn_v2(
            weights=None, weights_backbone=None, num_classes=num_classes, **extra)
    raise ValueError(f"未登记的检测器：{name}（可在本模块内扩展）")


def build_classifier(name: str = "efficientnet_b0", num_classes: int = 6,
                     pretrained: bool = True, backend: str = "auto"):
    """构建分类段。优先 timm；timm 缺失时回退到 torchvision。

    `backend` 取 auto/timm/torchvision。加载权重时必须显式传训练时的 backend：
    timm 与 torchvision 的同名骨干 state_dict 不兼容，自动选择会让"换台机器
    加载权重"变成猜谜。
    """
    if backend not in ("auto", "timm", "torchvision"):
        raise ValueError(f"backend 必须是 auto/timm/torchvision，实际 {backend!r}")
    if num_classes < 2:
        raise ValueError("分类段至少需要 2 类（含背景），num_classes 需 ≥ 2")
    timm = None
    if backend in ("auto", "timm"):
        try:
            import timm
        except ImportError as exc:
            if backend == "timm":
                raise ImportError(
                    "backend='timm' 需要 timm：pip install 'qc-cascade[train]'") from exc
    if timm is not None:
        return timm.create_model(name, pretrained=pretrained, num_classes=num_classes)

    from torchvision import models
    if name in ("efficientnet_b0", "efficientnet-b0"):
        weights = models.EfficientNet_B0_Weights.DEFAULT if pretrained else None
        model = models.efficientnet_b0(weights=weights)
    elif name in ("resnet18", "resnet34"):
        weights = (models.ResNet18_Weights.DEFAULT if name == "resnet18"
                   else models.ResNet34_Weights.DEFAULT) if pretrained else None
        factory = models.resnet18 if name == "resnet18" else models.resnet34
        model = factory(weights=weights)
    else:
        raise ValueError(f"未登记的分类骨干：{name}（timm 未安装时仅支持 efficientnet_b0/resnet18/resnet34）")
    in_features = model.classifier[1].in_features if hasattr(model, "classifier") \
        else model.fc.in_features
    head = torch.nn.Linear(in_features, num_classes)
    if hasattr(model, "classifier"):
        model.classifier[1] = head
    else:
        model.fc = head
    return model
