---
okf_version: "0.2"
type: Reference
id: "industrial-inspection-source-inventory"
title: "信源登记：S01～S12"
category: "ai"
description: "本文档包引用的 12 个信源：链接、用途、可信度分级与本次采集核验状态（页面级抓取 / 检索级引用）。"
tags: [信源, 溯源, 证据等级]
status: "verified"
date: "2026-12-09"
last_verified: "2026-12-09"
security_level: "public"
maturity: "L1-draft"
source: "index.md#0-先看结论mvp-该-怎么搭"
---

# 信源登记

> **证据等级说明**：标记「页面级」表示本次调研对页面正文做了抓取核验；标记「检索级」表示仅通过检索结果确认其存在与主题，正文未逐页核对。检索级信源用于方向性判断与选型比较，**不作为逐条法务结论或精度数字的依据**。

| 编号 | 信源 | 类型 | 可信度 | 核验状态 | 用途 |
|---|---|---|---|---|---|
| S01 | [Towards Total Recall in Industrial Anomaly Detection（PatchCore, CVPR 2022）](https://arxiv.org/abs/2106.08265) | 论文（arXiv 摘要页） | A | 页面级 | F-001、F-008、F-013、F-018、F-020：MVTec AD 图像级 AUROC 最高 99.6%、像素级热力图、仅正常样本冷启动设定 |
| S02 | [Ultralytics License](https://www.ultralytics.com/license) | 厂商官方许可页 | A | 页面级 | F-002、F-007、F-022：AGPL-3.0 免费场景与企业许可触发场景清单 |
| S03 | [PekingU/rtdetr_r50vd（Hugging Face）](https://huggingface.co/PekingU/rtdetr_r50vd) · [PekingU/rtdetr_v2_r50vd](https://huggingface.co/PekingU/rtdetr_v2_r50vd) | 模型卡 | A | 检索级 | F-003、F-006：RT-DETR/R50 约 43M 参数、Apache-2.0 权重、RT-DETRv2 改进点 |
| S04 | [pytorch-image-models（timm）](https://github.com/huggingface/pytorch-image-models) · [timm collections](https://huggingface.co/timm/collections) | 官方仓库/模型库 | A | 检索级 | F-004、F-005、F-015、F-025：分类骨干家族、`create_model` 接口、Hub 权重 |
| S05 | [anomalib](https://github.com/open-edge-platform/anomalib)（原 openvinotoolkit/anomalib） | 官方仓库 | A | 检索级 | F-008、F-023：PatchCore/PaDiM/EfficientAD/FastFlow 统一实现；仓库归属已迁移，使用前核对最新地址 |
| S06 | [RTDETRv2 vs YOLO11 对比（Ultralytics 文档）](https://docs.ultralytics.com/compare/rtdetr-vs-yolo11) | 厂商文档 | B（厂商口径） | 检索级 | F-009：COCO mAP 与延迟对照口径；厂商自评，需第三方复核 |
| S07 | [Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks](https://arxiv.org/abs/1506.01497) | 论文 | A | 检索级（经典文献） | F-010、F-011：两阶段"候选 + 精判"范式与难例挖掘 |
| S08 | [torchvision models and pre-trained weights](https://pytorch.org/vision/stable/models.html) · [detection](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection) | 官方文档 | A | 检索级 | F-012、F-014：检测模型清单、输出格式、BSD-3-Clause 许可 |
| S09 | [PyTorch Docs: Automatic Mixed Precision](https://pytorch.org/docs/stable/amp.html) · [torch.onnx.export](https://pytorch.org/docs/stable/onnx.html) · [ONNX Runtime](https://onnxruntime.ai/docs/) | 官方文档 | A | 检索级 | F-016、F-017、F-026：`torch.amp` 接口、ONNX 导出约束、运行时后端 |
| S10 | [MVTec AD Dataset](https://www.mvtec.com/company/research/datasets/mvtec-ad) | 数据集官方页 | A | 检索级 | F-019：数据集许可为非商用（CC BY-NC-SA 4.0），**商用前须法务复核原文** |
| S11 | PSI（Population Stability Index）行业口径资料 | 行业方法 | C | 检索级 | F-021：分布漂移度量的通用阈值区间（0.1/0.2）为经验值，非标准 |
| S12 | [YOLOX（megvii-model/YOLOX）](https://github.com/Megvii-BaseDetection/YOLOX) | 官方仓库 | A | 检索级 | F-024：anchor-free + 解耦头、Apache-2.0 |

## 未采纳但被检索到的信源

| 来源 | 为何未采纳 |
|---|---|
| 各类 CSDN/博客园的"YOLOv11 工业质检方案""YOLO+Qwen3-VL-Seg 双模型闭环"等文章 | 二手转述、数字互相引用且无法回溯原始实验；只能作为"业界确实在做级联"的弱证据，不能作为精度或许可依据 |
| 厂商对比页中的绝对延迟数字 | 硬件、精度、batch 不一，跨厂商不可比 |

## 复核建议

1. **许可**：S02、S10 的许可条款在正式采购/交付前必须由法务看原文；本文只做工程风险提示。
2. **精度**：所有模型在自有数据上的实际表现，必须以本包 [04 章](../concepts/04-pytorch-implementation.md) 的评估流程实测，不接受公开集数字外推。
3. **时效**：`stale_after: 2027-06-09`，超期后许可与模型版本信息需重新核对。
