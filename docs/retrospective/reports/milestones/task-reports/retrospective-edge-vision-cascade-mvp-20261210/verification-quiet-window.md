---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-edge-vision-cascade-mvp-20261210-verification-quiet-window"
title: "等来一段空闲机器：四件待办一次性做完，其中两件改了结论"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-cascade-mvp-20261210/verification-quiet-window.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/07-edge-latency-benchmark.md"
---

# 等来一段空闲机器：四件待办一次性做完

> **一句话**：四件"卡在机器空窗期"的待办做完后，**两件改了结论**——`int8 只是打平` 被改成
> `取决于骨干`，`B 档 4.6 秒` 被改成 `2.5 秒`；另外两件给了新数据（fp16 长跑、P2 逆序查明）。

## 1. 窗口条件

16:18 采样：外部进程 CPU 合计 <5%（`tgrep` 22.9% 单核 ≈ 全机 1.4%，其余 <3%）。
判据沿用 07 章 §6：**离散度 ≤15% 才算可发布**。本轮四组数据的离散度：1.5%~6.4%（除一格 30.8%）。

## 2. 四件事与结果

| # | 待办 | 结果 | 结论是否变化 |
|---|---|---|---|
| 1 | 07 章安静基线复测（A-5 复测侧） | A 档 271.8 ms（+20%）、B 档 **2495 ms（-46%）** | **是**：B 档"4.6 秒"偏高，改 2.5 秒 |
| 2 | 08 章分类段复测 | int8÷ORTfp32：mobilenet 1.44~2.07×（更慢）、efficientnet 0.67~0.89×（更快） | **是**：`int8 只是打平` → `取决于骨干` |
| 3 | 10 章 800+P2 逆序复核 | 640+P2 由 275.0 → 112.3 ms，**顺序恢复正常** | 方向不变，逆序归因为测量环境 |
| 4 | 14 章 fp16 长跑 | **stable**：25.23 ms、1316 图/秒、0/20 功耗墙 | 新增结论：fp16 更快且更稳 |

## 3. 两处结论修正

### 3.1 `int8 只是打平` → `取决于骨干`

| 骨干 | int8 静态 ÷ ORT fp32 | 离散 | 结论 |
|---|---|---|---|
| `mobilenetv3_small` | 1.44 ~ 2.07 | 7.6%~10.5% | int8 更慢 |
| `efficientnet_b0` | 0.67 ~ 0.89 | 4.1%~13.0% | int8 快 1.1~1.5× |

机制：mobilenet 前向以 depthwise 卷积为主，ORT 的 int8 depthwise kernel 调度不占优；
efficientnet 普通卷积占比高，int8 GEMM 收益能兑现。

**首轮数据其实已经是同一模式**（mobilenet 4.91 vs 3.27 更慢、efficientnet 42.46 vs 62.28 更快），
当时用一句"没有稳定的 int8 加速"抹平了方向性差异——这是**把异质样本平均成一个数**的典型错误。

### 3.2 `B 档 4.6 秒` → `2.5 秒`

B 档是首轮最后一个测的组合，前面所有组合的热与内存都压在它身上。复测（同组合连跑 3 轮）得 2495 ms。
结论方向不变（2.5 秒依然是 50~80 ms 预算的 30 倍），但**引用倍率时不能用 4.6 秒**。

## 4. 一个新结论：fp16 长跑更快且更稳

| 指标 | fp32 @416 b32 | **fp16+CL @416 b32** |
|---|---|---|
| 稳态 P95 | 50.29 ms | **25.23 ms** |
| 吞吐 | 636.3 图/秒 | **1316.1 图/秒** |
| 跨窗离散 | 5.6% | **1.6%** |
| 功耗墙采样 | 18/20 | **0/20** |
| 温度 | 68~74 ℃ | 65~71 ℃ |
| 判定 | stable | **stable** |

fp32 时功耗墙是硬约束；fp16 下每张图算力减半，墙变成余量，温度还低 3℃。
**"更快"和"更稳"这次同向**，所以 11 章推荐的 fp16 路径在长跑层面也站得住。

## 5. 顺带修掉两个自己的坑

1. **交替测量在多组合批测里有害**：上一轮默认 `interleaved`，A 档三轮 [247, 492, 556] ms；
   改 `grouped` 后 [271]+离散 1.6%。原因：重组合（3~4 秒/帧）把热与内存带进轻组合的下一轮。
   现在 `--order` 可选，默认 grouped；interleaved 只留给同量级对比（bench_ort 的四变体）。
2. **时钟变化的方向语义**：fp16 长跑首采样点撞上空闲态（600 MHz），"首末变化 +376%"被原逻辑
   一律写成告警，让 stable 结论看起来可疑。改为只看末段是否下降——下降才是劣化。

## 6. 复验

```
一致性巡检通过：industrial-inspection-cascade-wiki     # 事实台账 1~96 无重号无缺号
152 passed, 1 skipped                                  # apps/samples/qc-cascade-pytorch
```

四份产物均在 `bench/results/` 且带 `note` 标注测量状态；旧的首轮产物保留，不做覆盖。

## 7. 仍未闭环

| 项 | 原因 |
|---|---|
| 真实缺陷数据上的召回（MVP A-1/A-2） | 需要用户提供数据与权重 |
| 目标工控机锁频（GPU A-3） | 需要管理员权限 |
| fp16 在更大骨干（convnext_tiny）与 YOLOX 结构上的保真度 | 未测，与"分类段选谁"绑定，优先级低 |

## 关联

- 调研包：[07 章 §6](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/07-edge-latency-benchmark.md) · [14 章 §2.1](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/14-long-run-stability.md)
- 上一轮：[测量口径统一（A-5）](verification-repeats-a5.md)
