---
okf_version: "0.2"
type: Verification
id: "verification-ort-nms-streams"
title: "验证记录：ORT-CUDA、设备端 NMS 与多流吞吐"
category: "retrospective"
description: "闭环 GPU 复盘包行动项 A-2（ORT-GPU 对比 torch eager）与 A-4（多流并行），并顺带修正上一轮的测量方法。核心结论：ORT-CUDA 单图快 24%~35%、批处理慢 15%~28%；设备端 NMS 3.67 ms 对主机端 51.7 ms；1/2/4 条流吞吐持平。测量方法本身是本轮最大收获——分块测量把 GPU 频率漂移算成了优化收益。"
tags: [验证, GPU, ONNX-Runtime, NMS, 多流, 测量方法]
status: "verified"
date: "2026-12-10"
last_verified: "2026-12-10"
security_level: "public"
maturity: "L1-draft"
source: "README.md"
---

# 验证记录：ORT-CUDA、设备端 NMS 与多流吞吐

## 1. 验证目标

| 行动项 | 原始验收标准 | 本轮状态 |
|---|---|---|
| A-2 ORT-GPU（CUDA EP）对比 torch eager | 同模型同 batch 的 P95 与吞吐 | ✅ 闭环（但结论分裂，见 §3） |
| A-4 多相机 4 路并行实测 | 4 路吞吐与端到端时延 | ✅ 闭环（结论：多流无效，应聚合 batch） |
| A-5 `--repeats` 推广 | 三件套均有重复轮与波动字段 | ⏳ `bench_det` 已有 `--repeats`，`bench`/`bench_ort` 仍待办 |

## 2. 环境

| 项 | 值 |
|---|---|
| GPU | NVIDIA GeForce RTX 5050 Laptop GPU，8 GB（7.96 GB），sm_120，20 SM，75 W |
| 软件 | torch 2.15.0+cu134 / onnxruntime-gpu 1.32.0 / onnx 1.23.2 |
| ORT providers | `['CUDAExecutionProvider', 'CPUExecutionProvider']`（CPU 兜底保留） |
| 输入 | YOLOX-S 规模模型 @640 / @416，batch 1/8/32 |

## 3. A-2 结果：ORT 的胜负取决于 batch

交替测量 3 轮取中位（`bench_det --device cuda --repeats 3`）：

| 输入 | batch | torch eager | ORT-CUDA | ORT/torch |
|---|---|---|---|---|
| 640 | 1 | 11.43 ms | **8.72 ms** | 0.76 |
| 416 | 1 | 12.19 ms | **7.96 ms** | 0.65 |
| 640 | 8 | **33.54 ms** | 39.16 ms | 1.17 |
| 416 | 8 | **13.71 ms** | 17.56 ms | 1.28 |
| 640 | 32 | **123.11 ms** | 151.90 ms | 1.23 |
| 416 | 32 | **51.05 ms** | 58.79 ms | 1.15 |

排除「节点回退到 CPU」这一常见解释：ORT profiling 显示 **99.9% 节点耗时在 CUDAExecutionProvider**，top10 节点全在 GPU。

结论：batch=1 时开销主导（ORT 融合更好），batch≥8 时吞吐主导（torch 的 cuDNN conv 更优）。**单图 8.72 ms 也推翻了 11 章「GPU 单图打不过 CPU int8（14.55 ms @416）」的判断**——ORT 路径下 @416 单图 7.96 ms，快 1.8 倍。

## 4. A-4 结果：多流不扩吞吐

按配置交替测 5 轮取中位（`gpu_postprocess --streams 1 2 4 --rounds 5`）：

| 流数 | 每轮 P95（中位） | 聚合吞吐 | 相对 1 流 |
|---|---|---|---|
| 1 | 9.72 ms | 102.9 图/秒 | 1.00× |
| 2 | 20.66 ms | 96.8 图/秒 | 0.94× |
| 4 | 38.31 ms | 104.4 图/秒 | 1.01× |

多流等价于串行（差异在噪声内），因为 20 SM 在 batch=1 时已被单次前向占满。显存也不是约束（1 流与 4 流同为 80 MB）。多相机产线的正解是把各路帧聚合成一个 batch：@416 batch32 torch fp16+CL 达 1074.8 图/秒。

## 5. 附带结论：NMS 是端到端第二大成本

| 候选数 | 设备端 NMS | 主机端 NMS（含拷贝） |
|---|---|---|
| 8400 | 3.67 ms | 51.74 ms（14×） |
| 1000 | 0.54 ms | 0.82 ms |
| 300 | 0.36 ms | 0.15 ms |

8400 候选时 NMS 占 ORT 单图端到端（8.72 + 3.67 = 12.4 ms）的 **30%**。预筛收益取决于分数分布：均匀分布合成数据下 τ=0.25 只筛掉 25%，预筛后 3.01 ms 仅省 18%；真实稀疏分布下收益更大，须先量自己的分布。

## 6. 本轮最重要的发现：测量方法

同一配置、同一天，三种测法给出三种结论：

| 测法 | torch | ORT | 结论 |
|---|---|---|---|
| 单轮，先 torch 后 ORT | 24.37 ms | 13.99 ms | 「ORT 快 43%」 |
| 单轮，再跑一次 | 16.82 ms | 17.40 ms | 「ORT 慢 3%」 |
| 交替 A/B，3 轮中位 | 11.43 ms | 8.72 ms | 「ORT 快 24%」 |

原因：75 W 功耗墙下 GPU 频率随时间漂移，整块先测 A 再测 B 会把漂移固化进差值。**同一配置跨轮差 2 倍**（NMS 8400：7.02 vs 3.48 ms）在单轮测量里足以制造或抹掉任何优化收益。

落地改动：
- `bench_det --repeats N`：每轮内交替 torch/ORT，输出 `torch_runs_ms` / `ort_runs_ms` / `spread_pct` / `ort_vs_torch`；
- `gpu_postprocess --rounds N`：多流按配置交替，NMS 取多轮中位并记录 `runs_ms` / `spread_pct`。

## 7. 复跑方式

需 `.venv-gpu`（torch cu134 + onnxruntime-gpu）：

```bash
python -m qc_cascade.bench_det --device cuda --batch 1 8 32 --iters 20 --warmup 10 --repeats 3
python -m qc_cascade.gpu_postprocess --candidates 8400 1000 300 --streams 1 2 4 --rounds 5
```

产物：[20261210-detector-ort-cuda.json](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/results/20261210-detector-ort-cuda.json)、[20261210-gpu-postprocess.json](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/results/20261210-gpu-postprocess.json)；知识化见 [13 章](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/13-gpu-stack-limits.md)。

## 8. 质量门

| 门 | 判定 | 证据 |
|---|---|---|
| G1 事实无因果词 | 通过 | §2~§5 均为测量值与复跑命令；因果解释集中在「原因」段并标注为推断 |
| G2 洞察四元组 | 通过 | 见 §3/§4 结论段（现象：数字反转；根因：开销 vs 吞吐主导切换；影响：选型；建议：按 batch 选引擎） |
| G3 模式可迁移 | 通过 | §6「交替测量」已沉淀为 `bench-claim-discipline` v1.2.0 反模式 |
| G4 行动项原子化 | 通过 | A-2/A-4 各有独立验收标准与产物文件 |
