"""模型工厂：把"选哪个检测器/分类器"收敛成两个函数，方便按档位替换骨干。"""

import torch


def build_detector(name: str = "fasterrcnn_mobilenet_v3_large_fpn",
                   num_classes: int = 2, pretrained_backbone: bool = True):
    """构建检测段。默认走 torchvision（BSD-3），可用 YOLOX/RT-DETR 自行替换。

    注意：COCO 权重的类别数与自定义类别数互斥，因此这里固定
    `weights=None` + ImageNet 预训练骨干，检测头随机初始化。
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
    if name == "fasterrcnn_mobilenet_v3_large_fpn":
        return fasterrcnn_mobilenet_v3_large_fpn(
            weights=None, weights_backbone=backbone, num_classes=num_classes)
    if name == "fasterrcnn_resnet50_fpn_v2":
        return fasterrcnn_resnet50_fpn_v2(
            weights=None, weights_backbone=None, num_classes=num_classes)
    raise ValueError(f"未登记的检测器：{name}（可在本模块内扩展）")


def build_classifier(name: str = "efficientnet_b0", num_classes: int = 6,
                     pretrained: bool = True):
    """构建分类段。优先 timm；timm 缺失时回退到 torchvision。"""
    if num_classes < 2:
        raise ValueError("分类段至少需要 2 类（含背景），num_classes 需 ≥ 2")
    try:
        import timm
    except ImportError:
        timm = None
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
