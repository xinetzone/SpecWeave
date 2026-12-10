---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-edge-vision-gpu-path-20261210-verification-fp16"
title: "验证记录：fp16 在真实权重下的保真度"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-gpu-path-20261210/verification-fp16.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/12-fp16-fidelity.md"
---

# 验证记录：fp16 在真实权重下的保真度（闭环 A-1）

> 本文件是对 [README](README.md) §5 行动项 A-1 的闭环记录，方法学见
> [12 章](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/12-fp16-fidelity.md)。

## 1. 验证目标与判据（先定判据，后做实验）

| 级别 | 判据（代码内写死） |
|---|---|
| safe | Top-1 一致率 ≥99% **且** logits 相对误差 ≤1e-2 **且** 检出数无变化 |
| conditional | Top-1 一致率 ≥95% |
| unsafe | Top-1 一致率 <95% |

判据先落进 `verdict()`，避免拿到数字再找阈值。

## 2. 测试条件

| 项 | 设置 |
|---|---|
| 分类权重 | `mobilenet_v3_small` ImageNet V1（真实权重，9.8 MB） |
| 检测权重 | `fasterrcnn_mobilenet_v3_large_fpn` COCO V1（真实权重，74 MB） |
| 图像 | 32 张本地真实图片（按 sha256 去重，排除 cdp-profile 等噪声目录） |
| 对照 | 同输入同权重 fp32 vs `torch.autocast('cuda', float16)` |
| 复跑 | `python -m qc_cascade.fp16_fidelity --images <dir> --limit 32` |

## 3. 结果

| 指标 | 数值 |
|---|---|
| 分类 Top-1 一致率 | **96.88%**（31/32） |
| 唯一翻转样本的 fp32 间隔 | **0.0538**（全集中位 0.8663） |
| Top-5 重叠率 | 97.50% |
| logits 相对误差 | 1.086e-2 |
| softmax JS 散度 | 1.7e-4 |
| 最大类概率漂移 | 2.52% |
| 检测检出数变化 | 1 张图 19 → 18（τ=0.5） |
| 最大置信度漂移 | 3.07% |
| 检测框匹配（IoU≥0.9） | 53 对，平均 IoU 0.995，类别一致率 100% |
| τ 附近易翻转框 | 4 个 |

**判定：conditional**（一致率与 logits 误差两条不达标，检出数亦发生变化）。

## 4. 结论与落地要求

- fp16 的**回归头稳健**（IoU 0.995），风险全在**置信度轴**（3% 漂移即改变 τ 附近判定）；
- 分类翻转只发生在近并列样本（间隔 0.05），属"本就该人工复核"的那类；
- 采用 fp16 必须：① 用 fp16 输出重标定 `τ_det`/`τ_cls`；② 判决间隔 <0.1 转人工；③ 分类段保持 fp32（它本来就只要 0.29~0.58 ms）。

## 5. 意外发现：小样本给假安全

同代码只改图片数量：

| 样本量 | Top-1 | 判定 |
|---|---|---|
| 3 张 | 100.00% | safe |
| 32 张 | 96.88% | conditional |

若只跑 3 张就宣布"fp16 安全"，产线会在边界样本上改判而无人知晓。已把这条写回
`bench-claim-discipline` Skill（反模式第 7 条 + Gotcha）。

## 6. 遗留

- 本结论的权重是 ImageNet/COCO，**不是缺陷类别**；自有数据训练后须按同一脚本复跑；
- 分类段更大骨干（efficientnet_b0、convnext_tiny）未测，fp16 敏感性可能不同；
- 检测段只测了 COCO FasterRCNN，YOLOX 结构在拿到自有权重后需单独验证。
