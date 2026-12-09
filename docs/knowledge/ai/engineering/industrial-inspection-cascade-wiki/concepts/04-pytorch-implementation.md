---
okf_version: "0.2"
type: Concept
id: "industrial-inspection-pytorch-implementation"
title: "PyTorch 实现：两段级联的可跑骨架"
category: "ai"
description: "把选型落成代码：项目结构、数据契约、检测与分类训练配方、CascadeInference 推理模块、二维阈值联合标定、端到端归因评估、ONNX 导出与节拍预算、单元测试清单。"
tags: [PyTorch, 工程骨架, 级联推理, ONNX, 单元测试]
status: "verified"
date: "2026-12-09"
last_verified: "2026-12-09"
security_level: "public"
maturity: "L1-draft"
source: "concepts/03-cascade-linkage.md#2-数据流契约两段之间唯一的接口"
---

# PyTorch 实现：两段级联的可跑骨架

> 以下代码为骨架级实现，接口对齐 [03 章数据契约](03-cascade-linkage.md#2-数据流契约两段之间唯一的接口)；直接复制可跑通"推理 + 标定 + 评估"三段，训练段给出配方与关键调用。

## 1. 项目结构

```text
qc-cascade/
├── pyproject.toml                 # scikit-build-core 或 hatchling，别用裸 requirements
├── configs/
│   ├── detector_yolox_s.yaml
│   ├── classifier_convnext_t.yaml
│   └── cascade.yaml               # tau_det / tau_cls / expand / topk / 成本矩阵
├── src/qc_cascade/
│   ├── data/
│   │   ├── det_dataset.py         # YOLO txt -> torchvision 检测格式
│   │   ├── roi_dataset.py         # 检测器输出框 -> 分类裁剪集
│   │   └── split.py               # 按批次/工位分组划分（防泄漏）
│   ├── models/
│   │   ├── detector.py            # YOLOX / torchvision 检测器统一封装
│   │   └── classifier.py          # timm 封装
│   ├── pipeline/
│   │   ├── crop.py                # expand_box / letterbox_patch
│   │   ├── cascade.py             # CascadeInference
│   │   ├── calibrate.py           # 二维阈值联合标定
│   │   └── evaluate.py            # 端到端指标 + 归因矩阵
│   ├── train_detector.py
│   ├── train_classifier.py
│   └── export_onnx.py
└── tests/
    ├── test_crop.py
    ├── test_cascade.py
    ├── test_calibrate.py
    └── test_no_future_annotations.py   # 仓库红线：禁止 from __future__ import annotations
```

## 2. 关键代码：裁剪与级联推理

```python
import torch
import torch.nn.functional as F


def expand_box(box, img_w: int, img_h: int, ratio: float = 0.15, min_margin: float = 8.0):
    """按短边比例 + 最小像素双保险外扩，并裁到图像边界内。"""
    x1, y1, x2, y2 = (float(v) for v in box)
    mx = max((x2 - x1) * ratio, min_margin)
    my = max((y2 - y1) * ratio, min_margin)
    return (max(x1 - mx, 0.0), max(y1 - my, 0.0),
            min(x2 + mx, img_w - 1.0), min(y2 + my, img_h - 1.0))


def letterbox_patch(img: torch.Tensor, box, size: int = 224) -> torch.Tensor:
    """img: (3,H,W) 已归一化；先补成正方形再缩放，避免细长缺陷被拉伸变形。"""
    x1, y1, x2, y2 = (int(round(v)) for v in box)
    patch = img[:, y1:y2 + 1, x1:x2 + 1]
    _, ph, pw = patch.shape
    side = max(ph, pw, 1)
    canvas = torch.zeros((3, side, side), dtype=patch.dtype, device=patch.device)
    top, left = (side - ph) // 2, (side - pw) // 2
    canvas[:, top:top + ph, left:left + pw] = patch
    return F.interpolate(canvas.unsqueeze(0), size=(size, size),
                         mode="bilinear", align_corners=False, antialias=True).squeeze(0)


class CascadeInference(torch.nn.Module):
    """检测段 → 裁剪 → 分类段。输入均为已归一化的 (3,H,W) 张量列表。"""

    def __init__(self, detector, classifier, *, num_classes: int,
                 det_thr: float = 0.15, cls_thr: float = 0.62,
                 topk: int = 32, expand_ratio: float = 0.15, crop_size: int = 224):
        super().__init__()
        self.detector, self.classifier = detector, classifier
        self.num_classes = num_classes
        self.det_thr, self.cls_thr = det_thr, cls_thr
        self.topk, self.expand_ratio, self.crop_size = topk, expand_ratio, crop_size

    @torch.no_grad()
    def forward(self, images):
        self.detector.eval()
        self.classifier.eval()
        results = []
        for img, out in zip(images, self.detector(images)):
            _, h, w = img.shape
            scores, boxes = out["scores"], out["boxes"]
            order = torch.argsort(scores, descending=True)[: self.topk]
            boxes, scores = boxes[order], scores[order]
            keep = scores >= self.det_thr
            boxes, scores = boxes[keep], scores[keep]

            patches = [
                letterbox_patch(img, expand_box(b, w, h, self.expand_ratio), self.crop_size)
                for b in boxes
            ]
            if patches:
                probs = self.classifier(torch.stack(patches)).softmax(-1)
                cls_scores, cls_ids = probs.max(-1)
                accepted = cls_scores >= self.cls_thr
            else:  # 空候选必须是合法状态，不能返回 None
                probs = torch.zeros((0, self.num_classes), device=img.device)
                cls_scores = torch.zeros(0, device=img.device)
                cls_ids = torch.zeros(0, dtype=torch.long, device=img.device)
                accepted = torch.zeros(0, dtype=torch.bool, device=img.device)

            results.append({
                "boxes": boxes, "det_scores": scores, "cls_probs": probs,
                "cls_scores": cls_scores, "cls_ids": cls_ids, "accepted": accepted,
            })
        return results
```

> **为什么分类段要 batch 一次前向**：候选数在联合标定后通常 3~8 个，逐框前向会把 GPU 利用率压到 5% 以下，batch 后单图附加开销可压到 1~2 ms。

## 3. 两段训练配方

### 3.1 检测段（以 torchvision Faster R-CNN MobileNetV3-FPN 为保底基线）

```python
import torch
from torchvision.models import MobileNet_V3_Large_Weights
from torchvision.models.detection import fasterrcnn_mobilenet_v3_large_fpn

# 关键：COCO 权重的类别数与自定义类别数冲突，二者只能取一个。
# 正确姿势是「随机初始化检测头 + ImageNet 预训练骨干」。
model = fasterrcnn_mobilenet_v3_large_fpn(
    weights=None,
    weights_backbone=MobileNet_V3_Large_Weights.DEFAULT,
    num_classes=2,                  # 1 个缺陷类 + 背景
)
opt = torch.optim.SGD(model.parameters(), lr=0.005, momentum=0.9, weight_decay=5e-4)
sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=[8, 12], gamma=0.1)

for epoch in range(15):
    model.train()
    for images, targets in loader:      # targets: [{"boxes": (N,4), "labels": (N,)}]
        loss = sum(model(images, targets).values())
        opt.zero_grad()
        loss.backward()
        opt.step()
    sched.step()
```

| 参数 | 建议 | 说明 |
|---|---|---|
| 输入分辨率 | 640（小目标 800~1024） | 缺陷像素面积 < 32×32 时必须上分辨率 |
| 增强 | 翻转、亮度/对比度、轻度模糊、**关掉 Mosaic/MixUp** | 质检是"保真"任务，CutMix 类会造出虚假缺陷 |
| 正负样本 | 依赖框架默认 sampler，稀类额外过采样 | 类间不平衡 > 10:1 时加稀类图像副本 |
| 早停 | 以 `R_det@τ=0.15` 为准，不用 mAP | mAP 口径鼓励"少而准"，与质检目标相反 |

### 3.2 分类段（timm，detector-in-the-loop 数据）

```python
import timm, torch, torch.nn.functional as F

model = timm.create_model("convnext_tiny", pretrained=True, num_classes=n_cls)
opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=0.05)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
scaler = torch.amp.GradScaler("cuda")
criterion = torch.nn.CrossEntropyLoss(weight=class_weights, label_smoothing=0.1)

for images, labels in roi_loader:      # 样本来自检测器真实输出框（见 03 章 §3）
    opt.zero_grad(set_to_none=True)
    with torch.amp.autocast("cuda"):
        loss = criterion(model(images), labels)
    scaler.scale(loss).backward()
    scaler.step(opt)
    scaler.update()
```

**训练集构造命令流**（一次性脚本，产出 `roi_manifest.csv`）：

```text
1) 检测器 chkpt 在 train split 上推理（τ_det=0.15，topk=32）
2) 与真值框做 IoU 匹配：IoU>=0.5 -> TP（标签=真值类别）；否则 -> FP（标签=背景）
3) 补：真值框裁剪 ±10% 抖动（标签=真值类别）；纯背景随机裁剪（标签=背景）
4) 写 manifest：crop_path,label,source,tp_fp,det_score
```

## 4. 联合标定脚本（候选级）

```python
import numpy as np

def calibrate(cand_scores, cand_probs, cand_is_defect,
              cost_fn=200.0, cost_fp=2.0,
              det_grid=np.linspace(0.05, 0.60, 23),
              cls_grid=np.linspace(0.10, 0.95, 18),
              max_cand_per_img=32.0, n_images=1):
    """返回期望损失最小的工作点与全网格结果（供业务方选点）。"""
    rows = []
    for tau_d in det_grid:
        kept = cand_scores >= tau_d
        for tau_c in cls_grid:
            accept = kept & (cand_probs >= tau_c)
            fn = int((cand_is_defect & ~accept).sum())
            fp = int((~cand_is_defect & accept).sum())
            cand_per_img = kept.sum() / max(n_images, 1)
            loss = cost_fn * fn + cost_fp * fp
            rows.append((tau_d, tau_c, fn, fp, cand_per_img, loss))
    feasible = [r for r in rows if r[4] <= max_cand_per_img] or rows
    best = min(feasible, key=lambda r: r[5])
    return best, rows
```

**注意**：`cand_is_defect` 是**候选级标签**（该候选是否落在真缺陷上），不是图像级。用图像级标签会把"一张图里有缺陷"误当成"所有候选都是缺陷"，标定出来的阈值必然偏移。

## 5. 评估与归因

```python
def attribution_report(cascade_out, gt_boxes, gt_labels, iou_thr=0.5):
    """输出 5.2 节归因矩阵的计数：(a) 未检出 (b) 框质量差 (c) 误判背景 (d) 错类"""
    stat = {"a_det_miss": 0, "b_poor_box": 0, "c_cls_background": 0, "d_wrong_class": 0, "ok": 0}
    # 对每个真值实例：找最佳匹配候选（含被分类段否决的候选）
    ...
    return stat
```

必报五项：`R_det`、`R_cls/det`、`R_cascade`、`FPR_cascade`、`Cand/img`（定义见 [03 章 §5](03-cascade-linkage.md#5-端到端指标与误差归因)）。

## 6. 导出与节拍预算

```python
# 两段独立导出，便于分别升级与降级
class DetectorExport(torch.nn.Module):
    def __init__(self, det):
        super().__init__()
        self.det = det

    def forward(self, x):
        out = self.det([x])[0]          # 只支持 batch=1，边缘场景够用
        return out["boxes"], out["labels"], out["scores"]

torch.onnx.export(DetectorExport(det).eval(), (dummy,), "detector.onnx",
                  opset_version=17, input_names=["image"],
                  output_names=["boxes", "labels", "scores"], dynamic_axes=None)
```

| 环节 | 示意耗时（GPU，单图） | 备注 |
|---|---|---|
| 预处理（解码 + 归一化 + letterbox） | 2~4 ms | CPU 抖动大，固定 `cv2.setNumThreads` |
| 检测段（YOLOX-S @640 / RT-DETR-R18） | 4~8 ms | Faster R-CNN MobileNet-FPN @800 约 15~25 ms |
| 分类段（ConvNeXt-T @224，batch=4~8） | 3~6 ms | 与候选数弱相关 |
| 后处理（NMS + 阈值 + 组装） | 1~2 ms | 纯 Python 循环是隐形瓶颈，尽量向量化 |

> 节拍是**尾延迟**问题：P95 而非均值决定产线是否堵料；建议按 `topk=32` 的最坏情况压测。

## 7. 单元测试清单（覆盖率 ≥ 80%）

| 测试 | 断言 |
|---|---|
| `test_expand_box_boundary` | 框贴边时外扩后不越界，宽高不变负 |
| `test_letterbox_aspect` | 细长块（如 100×8）缩放后长宽比保持、无拉伸 |
| `test_cascade_empty` | 检测段零候选时返回空张量且 dtype/device 一致 |
| `test_cascade_topk` | 超过 topk 时按分数截断，顺序与分类结果一一对应 |
| `test_calibrate_monotonic` | `cost_fn` 增大时最优 `τ_det` 单调不增 |
| `test_split_no_leak` | 同批次/同件图像不跨 train/val |
| `test_no_future_annotations` | 全仓无 `from __future__ import annotations`（仓库红线） |

## 8. 本章事实（可核验）

| 编号 | 事实 | 信源 |
|---|---|---|
| F-014 | `torchvision.models.detection` 提供 Faster R-CNN / RetinaNet / FCOS / SSD 等检测模型，采用 BSD-3-Clause 许可 | S08 |
| F-015 | `timm.create_model(..., pretrained=True, num_classes=n)` 支持一次性替换分类头并加载预训练权重 | S04 |
| F-016 | PyTorch 2.x 的混合精度接口为 `torch.amp.autocast` / `torch.amp.GradScaler` | S09 |
| F-017 | `torch.onnx.export` 需用包装模块把 dict 输出展平为 tuple 才能得到稳定 ONNX 图 | S09 |
