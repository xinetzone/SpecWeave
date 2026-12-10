---
okf_version: "0.2"
type: Concept
id: "industrial-inspection-classifier-int8-pilot"
title: "分类段 int8 试点：int8 不是杠杆，ONNX Runtime 才是"
category: "ai"
description: "按「分类段 int8 + k≤8 + crop 128」做实测：五种配置下的 torch/ORT fp32/动态 int8/静态 int8 延迟、量化保真度指标的退化陷阱，以及端到端投影为何仍停在 186 ms——瓶颈已彻底落在检测段。"
tags: [int8, 量化, ONNX Runtime, 试点, 延迟, 工业质检]
status: "verified"
date: "2026-12-10"
last_verified: "2026-12-10"
security_level: "public"
maturity: "L1-draft"
source: "../../../../../../apps/samples/qc-cascade-pytorch/bench/results/20261210-classifier-int8.json"
---

# 分类段 int8 试点：结论与预期相反

> **一句话**：试点做完了，但它推翻了试点本身的假设——**int8 量化没有加速（动态量化甚至慢 8 倍），真正的收益来自 ONNX Runtime 本身（同精度下 2.5~3 倍）**；而分类段压到 3~5 ms 之后，端到端仍停在 **186 ms**，因为 174 ms 在检测段。要破 100 ms，下一步必须动检测段，不是继续压分类器。

## 1. 试点设定

| 项 | 值 |
|---|---|
| 目标 | 验证"分类段 int8 + k≤8 + crop=128"能否把端到端压到 100 ms 内 |
| 硬件 | Intel Core Ultra 9 285H（16 核），32 GB，Windows 11 |
| 线程 | torch 与 ORT 均 4 线程（`intra_op_num_threads=4`） |
| 软件 | PyTorch 2.15.0+cpu / torchvision 0.29.2+cpu / onnxruntime 1.32.0 / onnx 1.23.2 |
| 变体 | torch fp32、ORT fp32、ORT int8 动态量化、ORT int8 静态量化（MinMax 校准，32 张校准裁剪） |
| 骨干 | `mobilenetv3_small`、`efficientnet_b0` |
| 裁剪尺寸 | 128、224；候选数 k ∈ {1, 4, 8} |
| 权重 | 随机初始化（只测延迟与算子行为） |
| 脚本 | [bench_ort.py](../../../../../../apps/samples/qc-cascade-pytorch/src/qc_cascade/bench_ort.py) · [原始 JSON](../../../../../../apps/samples/qc-cascade-pytorch/bench/results/20261210-classifier-int8.json) |

## 2. 延迟实测（batch=k 的整块前向，ms，P95）

| 骨干 | crop | k | torch fp32 | ORT fp32 | int8 动态 | int8 静态 | 端到端投影 |
|---|---|---|---|---|---|---|---|
| mobilenetv3_small | 128 | 1 | 10.58 | **0.58** | 3.38 | 0.61 | 184.4 |
| mobilenetv3_small | 128 | 4 | 20.06 | 1.99 | 14.58 | 2.29 | 193.9 |
| mobilenetv3_small | 128 | 8 | 12.59 | **3.27** | 25.57 | 4.91 | **186.4** |
| mobilenetv3_small | 224 | 1 | 45.47 | 1.06 | 7.84 | 1.70 | 219.3 |
| mobilenetv3_small | 224 | 4 | 36.27 | 5.45 | 33.54 | 8.60 | 210.1 |
| mobilenetv3_small | 224 | 8 | 29.23 | 9.77 | 78.78 | 10.08 | 203.0 |
| efficientnet_b0 | 128 | 1 | 18.19 | 3.80 | 19.64 | 6.73 | 192.0 |
| efficientnet_b0 | 128 | 4 | 34.52 | 9.62 | 58.95 | 21.82 | 208.3 |
| efficientnet_b0 | 128 | 8 | 109.22 | 39.45 | 176.62 | 40.43 | 283.0 |
| efficientnet_b0 | 224 | 1 | 25.43 | 7.17 | 33.23 | 9.41 | 199.2 |
| efficientnet_b0 | 224 | 4 | 75.79 | 25.05 | 151.60 | 49.05 | 249.6 |
| efficientnet_b0 | 224 | 8 | 157.30 | 62.28 | 267.55 | 42.46 | 331.1 |

> 端到端投影 = 检测段 P95 173.8 ms（[07 章](07-edge-latency-benchmark.md)实测）+ 该行分类段延迟。短任务 + 4 线程下抖动可达 ±50%（例如 mobilenet@128 的 torch 列 k=1 比 k=8 还慢），**看数量级，不要抠个位数**。

## 3. 四条发现

### 3.1 动态量化掉进"反加速"陷阱

所有 12 个配置里，动态量化**没有一次**跑赢 ORT fp32，最差是 `mobilenetv3_small@224, k=8`：**78.78 ms vs 9.77 ms（慢 8 倍）**。机制上说得通：动态量化把权重压成 int8，但激活每次推理要现场量化/反量化，而这两步在 ORT CPU 上走的是标量实现，小 batch 场景下开销盖过了 int8 GEMM 的收益。

### 3.2 静态量化只是"打平"，不是"更快"

静态量化（MinMax 校准 + per-channel + QDQ）与 ORT fp32 基本持平：`mobilenetv3_small@128,k=8` 4.91 vs 3.27（略慢），`efficientnet_b0@224,k=8` 42.46 vs 62.28（略快）。**没有稳定的 int8 加速**，说明 ORT 1.32 的 CPU EP 在这批形状上没有把 int8 kernel 的优势打出来（也可能是 4 线程下并行度受限）。

### 3.3 真正的 3 倍收益来自 ONNX Runtime

同一 fp32 精度、同一批次：

| 配置 | torch fp32 | ORT fp32 | 倍率 |
|---|---|---|---|
| mobilenetv3_small@224, k=8 | 29.23 | 9.77 | **3.0×** |
| efficientnet_b0@224, k=8 | 157.30 | 62.28 | **2.5×** |
| efficientnet_b0@128, k=8 | 109.22 | 39.45 | **2.8×** |

结论很朴素：**先把执行后端从 torch eager 换成 ORT，再谈量化**。这也解释了为什么"int8 试点"看起来没成果——收益被后端替换提前吃掉了，量化本身是零和甚至负和。

### 3.4 分类段压到底，端到端也只到 186 ms

最好的一行（`mobilenetv3_small@128, k=8, ORT fp32`）分类段 3.27 ms，端到端 186.4 ms。相对 07 章的 225.9 ms 只降了 **17%**，因为 173.8 ms 在检测段——分类段已经从"第二大成本"变成"噪声"。

```mermaid
flowchart LR
    A["端到端 186 ms"] --> B["检测段 173.8 ms 93%"]
    A --> C["预处理 1.5 ms 1%"]
    A --> D["裁剪+分类 3.3 ms 2%"]
    B --> E["唯一剩余杠杆 目标机 GPU 或检测段 ONNX 化"]
    style B fill:#ffe6e6
    style D fill:#e8f5e9
    style E fill:#fff4e5
```

## 4. 保真度：这一栏现在不可信，必须用真实权重复测

试点输出了 argmax 一致率 **1.0**、最大 logits 偏移 **0~1e-4**。看着像"零损量化"，实际是**随机权重造成的退化**：随机初始化模型的 logits 动态范围极小（都挤在 0 附近），量化的舍入误差不足以改变 argmax。

> **反直觉点**：用一个没有训练过的模型测量化精度，永远会得到"几乎无损"的漂亮结果——因为它本来就没有可被破坏的判别结构。这类指标只有在真实权重 + 真实裁剪集上才有意义。

复测方式（已内置）：把 `quantize.fidelity_report(ref_logits, int8_logits)` 接到真实分类器与真实 ROI 裁剪集，报三个数——**argmax 一致率、每类置信度偏移、在级联工作点上的过杀率变化**。第三个才是业务口径，前两个只是诊断。

## 5. 对决策的更新

| 原判断（[07 章](07-edge-latency-benchmark.md) §4） | 实测后 | 处置 |
|---|---|---|
| "ONNX Runtime + int8 + 降 min_size ≈ 60~110 ms" | 分类段 ONNX fp32 已到 3~10 ms，int8 无增益；端到端 186 ms | 把"int8"从方案里划掉，保留 ORT |
| "换单阶段检测器（L3）30~60 ms" | 未测，仍是唯一能破 100 ms 的软件路径 | **下一步试点：检测段 ONNX** |
| 「GPU 单图 8.7~12.8 ms / 批处理 1074 图每秒」 | 已测（[11 章](11-gpu-path.md)、[13 章](13-gpu-stack-limits.md)） | 分类段单独上卡反而慢 16 倍，须挂进检测段批处理 |

**下一步试点建议（按性价比排序）**：

1. **检测段 ONNX 化**：`torchvision` FasterRCNN 的 RPN + 动态 NMS 对导出不友好，建议直接换单阶段（YOLOX-S / RT-DETR-R18）导出 ORT，实测 P95。这是唯一可能把 174 ms 压到 50 ms 以内的软件路径。
2. **目标机 GPU 实测**：同一份 `bench` 脚本，改 provider 即可（`CUDAExecutionProvider`）。
3. 若两条都失败：把 P95 预算改成"允许 200 ms"并调整产线节拍（如双工位并行），而不是继续折腾模型。

## 6. 本章事实（可核验）

| 编号 | 事实 | 信源 |
|---|---|---|
| F-031 | 本次实测：`mobilenetv3_small@128, k=8` 分类段 ORT fp32 P95 = 3.27 ms，torch fp32 = 12.59 ms | 实测（int8 试点 JSON） |
| F-032 | 本次实测：12 个配置中动态 int8 **无一**快于 ORT fp32；最差 `mobilenetv3_small@224,k=8` 78.78 ms vs 9.77 ms | 实测（int8 试点 JSON） |
| F-033 | 本次实测：静态 int8 与 ORT fp32 持平（最好 42.46 vs 62.28 ms，最差 4.91 vs 3.27 ms） | 实测（int8 试点 JSON） |
| F-034 | 本次实测：分类段降至 3.27 ms 后端到端仍为 186.4 ms，检测段占 93% | 实测（int8 试点 JSON + 07 章检测段数据） |
| F-035 | 随机初始化权重下 argmax 一致率为 1.0、logits 偏移 ≤1e-4，属退化结果，不能作为精度结论 | 实测 + 分析（logits 动态范围） |
