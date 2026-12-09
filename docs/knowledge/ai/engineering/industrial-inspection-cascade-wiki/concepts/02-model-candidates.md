---
okf_version: "0.2"
type: Concept
id: "industrial-inspection-model-candidates"
title: "模型候选：检测、分类、无监督三条线与许可证红绿灯"
category: "ai"
description: "工业质检 MVP 的候选模型全景：检测线（YOLOX/RT-DETR/torchvision 系）、分类线（timm 骨干）、无监督异常检测线（PatchCore 等），以及许可证红绿灯、三档组合推荐与数据集许可陷阱。"
tags: [模型选型, YOLOX, RT-DETR, timm, PatchCore, 许可证]
status: "verified"
date: "2026-12-09"
last_verified: "2026-12-09"
security_level: "public"
maturity: "L1-draft"
source: "https://huggingface.co/PekingU/rtdetr_r50vd | https://github.com/huggingface/pytorch-image-models | https://www.ultralytics.com/license"
---

# 模型候选：三条线 + 许可证红绿灯

## 1. 检测线候选

| 候选 | 实现位置 | 许可证 | 参数量量级 | 适配场景 | MVP 评价 |
|---|---|---|---|---|---|
| **YOLOX-S / M / L** | `megvii-model/YOLOX` | Apache-2.0 | 9M / 25M / 54M | anchor-free、解耦头，工程成熟、导出友好 | ✅ **快启首选**：许可干净、依赖少、可完全自持 |
| **RT-DETR-R18 / R50** | HF Transformers（`PekingU/rtdetr_*`）、Ultralytics 封装 | Apache-2.0 权重（HF 侧） | R50 约 43M（F-003） | 免 NMS、密集小目标友好、长宽比极端的缺陷 | ✅ 备选，训练显存比 YOLOX 高 |
| **RT-DETRv2** | HF Transformers | Apache-2.0 | 同量级 | v2 增加选择性多尺度与离散采样算子 | ⏳ 可作为第二阶段升级 |
| **Faster R-CNN (ResNet50-FPN)** | `torchvision.models.detection` | BSD-3-Clause | 约 41M | 小数据集稳、two-stage 天然带 ROI 特征 | ✅ **保守保底**：许可最干净、改造成本最低；速度慢 |
| **DETR (ResNet-50)** | HF `facebook/detr-resnet-50` | Apache-2.0 | 约 41M | 研究基线 | ❌ 收敛慢（数百 epoch），不适合 2 周 MVP |
| **RTMDet / ATSS 等** | MMDetection | Apache-2.0 | 视配置 | 需要丰富 trick 与消融 | ⚠️ 依赖重，MVP 期引入成本高 |
| **YOLOv8 / YOLO11 / YOLO26** | `ultralytics` | **AGPL-3.0**（默认）；闭源商用需企业许可（F-002） | n/s 级 2.6M~9.4M | 生态最好、一条命令训完 | ⚠️ **许可地雷**：见 §4 |

> **为什么把许可放在参数量前面**：MVP 阶段换检测框架的代价 ≈ 重写训练脚本 + 重做导出 + 重跑基线（1~2 周）；而许可问题通常在"要交付给客户/装进设备"那一刻才暴露，此时改动已经传到下游。**选型当天就要定许可**，不要留给法务。

## 2. 分类线候选（`timm` 生态，均为 Apache-2.0）

| 骨干 | 参数量量级 | 224 输入 | 特点 | 适用 |
|---|---|---|---|---|
| `mobilenetv4_conv_small` | 约 3.8M | 单图 < 2 ms（GPU 量级） | 极致轻量，适合产线节拍紧 | 快启档 |
| `efficientnet_b0` | 约 5.3M | 约 2 ms | 性价比高、预训练权重成熟 | 快启/均衡档 |
| `resnet34` / `resnet50` | 21M / 25M | 约 3~5 ms | 最稳、社区资料最多 | 保守保底 |
| `convnext_tiny` | 约 28M | 约 3~4 ms | 精度普遍优于同量级 ResNet，纹理敏感 | **均衡档推荐** |
| `vit_small_patch16_224` | 约 22M | 约 3 ms | 需要更多数据/更强增广 | 数据充足时 |
| `DINOv2 ViT-S/14`（linear probe） | 约 21M | 约 5 ms | 自监督特征泛化强，适合少样本 | 稀有类/新类冷启动 |

> 速度为量级示意，须在你方硬件上实测。分类段的真实成本不在单图算力，而在**候选框数量**：检测段交 20 个候选时，分类段是 batch=20 的一次前向。

## 3. 无监督/异常检测线（冷启动期的主角）

| 方法 | 实现 | 许可 | 机制 | 用途 |
|---|---|---|---|---|
| **PatchCore** | `anomalib`、`amazon-research/patchcore-inspection` | Apache-2.0（anomalib） | 正常样本 patch 特征记忆库 + 最近邻距离（F-001） | 无缺陷标注时的粗筛与热力图 |
| PaDiM | `anomalib` | Apache-2.0 | 多元高斯统计 | 更轻、更快，精度略低 |
| EfficientAD | `anomalib` | Apache-2.0 | 学生-教师蒸馏，推理极快 | 节拍极紧的在线场景 |
| FastFlow | `anomalib` | Apache-2.0 | 归一化流 | 纹理均匀类 |

**在级联里的两个位置**：

1. **替代检测段**（当缺陷无固定形态、无法画框标注）：PatchCore 热力图 → 阈值 → 连通域 → 得到候选框 → 交给分类段定性。此时分类器的作用变成"把异常转成类别"。
2. **前置否决**（当缺陷极稀疏、检测段误报多）：PatchCore 先判"这张图有没有异常"，异常图再走完整级联，可大幅降低误报与算力。

## 4. 许可证红绿灯（务必逐项确认）

| 组件 | 默认许可 | 商用闭源可用？ | 处置 |
|---|---|---|---|
| Ultralytics YOLO（v5/v8/11/26） | AGPL-3.0 | ❌ 需企业许可（F-002） | 买许可，或换 YOLOX / RT-DETR / torchvision |
| YOLOX | Apache-2.0 | ✅ | 首选 |
| HF RT-DETR 权重 | Apache-2.0 | ✅ | 备选 |
| torchvision（检测/分类） | BSD-3-Clause | ✅ | 保底 |
| `timm` | Apache-2.0 | ✅ | 分类段默认 |
| `anomalib` | Apache-2.0 | ✅ | 冷启动默认 |
| **MVTec AD 数据集** | CC BY-NC-SA 4.0（非商用） | ❌ 不能用于商用训练/验证交付 | 只作方法验证；生产数据自采 |
| **DAGM 2007 / VisA / NEU-DET 等公开缺陷集** | 各自条款不一 | ⚠️ 逐个核对 | 同上，仅方法验证 |

> **反直觉点**：AGPL-3.0 的传染性是"通过网络提供服务也触发"。质检系统常以"边缘盒子 + 云端看板"交付，这种形态恰好落在 AGPL 的触发面上；而"我们把模型转成 ONNX 了，所以不受影响"是错误认知——AGPL 约束的是源码分发与网络服务，不因格式转换而消失。

## 5. 三档组合推荐

| 档位 | 检测段 | 分类段 | 适用 | 端到端节拍（示意） |
|---|---|---|---|---|
| **A 快启档**（2 周 MVP） | YOLOX-S @ 640 | `mobilenetv4_conv_small` / `efficientnet_b0` @ 224 | 类别 3~8、样本每类 ≥ 100、单工位 | 单图 10~20 ms |
| **B 均衡档**（推荐默认） | YOLOX-M 或 RT-DETR-R18 @ 640~800 | `convnext_tiny` @ 224~384 | 类别 8~20、含细粒度等级、小目标 | 单图 25~45 ms |
| **C 高精度档** | RT-DETR-R50 / Faster R-CNN R50-FPN @ 800~1024 | `vit_small` / DINOv2 linear probe | 缺陷极小、需要多属性、允许 80 ms+ | 单图 60~120 ms |

**升级路径**：A → B 只换骨干与输入分辨率，数据契约与级联代码不变；B → C 需要重做输入分辨率与候选框外扩参数，须重跑标定。

## 6. 洞察

| 维度 | 内容 |
|---|---|
| **现象** | 团队按 GitHub star 数与 COCO mAP 选型，落地后发现"模型在公开集上 SOTA，在本厂数据上不如 ResNet34" |
| **根因** | 工业缺陷与 COCO 的域差极大（纹理、小目标、低对比度、类别定义依赖工艺），ImageNet/COCO 预训练带来的迁移收益远小于预期；选型权重应放在**许可、可改造性、数据效率**上 |
| **影响** | 选到许可受限或难以改造的框架，导致 1~2 周返工，且错过产线窗口 |
| **建议** | 用"许可 ✅ + 能在一周内跑通自有数据 + 骨干可替换"作为三条硬门槛先筛，再用精度排序；把精度比拼放在 B 档阶段做 |

## 7. 本章事实（可核验）

| 编号 | 事实 | 信源 |
|---|---|---|
| F-005 | `timm` 提供统一 `create_model` 接口与 ImageNet 预训练权重，覆盖 ConvNeXt、EfficientNet、MobileNetV4、ViT 等家族 | S04 |
| F-006 | RT-DETRv2 在 RT-DETR 基础上引入选择性多尺度特征提取与离散采样算子 | S03 |
| F-007 | Ultralytics 官方许可证页将"内部业务工具、私有公司应用、嵌入式设备、SaaS 后端"明确列入需要企业许可的场景 | S02 |
| F-008 | PatchCore 官方实现与 `anomalib` 均提供可直接调用的工业异常检测基线 | S01, S05 |
| F-009 | Ultralytics 官方对比文档给出 RT-DETRv2 与 YOLO11 在 COCO mAP 与推理延迟上的对照口径 | S06 |
