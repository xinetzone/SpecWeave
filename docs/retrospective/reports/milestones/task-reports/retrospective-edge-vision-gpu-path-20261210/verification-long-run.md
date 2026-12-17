---
okf_version: "0.2"
type: Verification
id: "verification-long-run"
title: "验证记录：10 分钟长跑稳定性（含锁频权限探测）"
category: "retrospective"
description: "闭环 GPU 复盘包行动项 A-3 的可做部分：在本机跑三次 10 分钟长跑（串行单图两轮、满载批处理一轮），量化延迟漂移、GPU 时钟摆动与降频类型。结论反转了直觉——轻载串行最不稳（P95 离散度 182%），满载批处理最稳（5.6%），75 W 功耗墙成了事实上的锁频器；锁频命令因无管理员权限被拒，目标工控机必须重测。"
tags: [验证, 长跑, 稳定性, GPU, 锁频, 尾延迟]
status: "verified"
date: "2026-12-10"
last_verified: "2026-12-10"
security_level: "public"
maturity: "L1-draft"
source: "README.md"
---

# 验证记录：10 分钟长跑稳定性（含锁频权限探测）

## 1. 验证目标（A-3 的可做部分）

| 原验收标准 | 本轮能做到 | 状态 |
|---|---|---|
| 目标工控机锁频 + ≥10 分钟持续负载复测，波动 <3% | 无目标工控机；在本机做 ≥10 分钟长跑并探测锁频权限 | ⏳ 长跑部分完成，锁频待目标机 |
| 稳定运行后的 P95 承诺值 | 三次 10 分钟长跑（20 窗 × 30 s，预热 5 s + 稳定期 60 s） | ✅ 完成 |
| 波动来源判定 | nvidia-smi 遥测（时钟/温度/功耗/降频类型）逐窗采样 | ✅ 完成 |

## 2. 三次长跑结果

| 指标 | 单图 ORT @640 b1（轮 1） | 单图 ORT @640 b1（轮 2，独占） | **批处理 torch @416 b32** |
|---|---|---|---|
| P50 中位 | 6.71 ms | 8.91 ms | 49.22 ms（1.54 ms/张） |
| P95 中位 | 11.03 ms | 16.26 ms | **50.29 ms** |
| P95 区间 | 8.31 ~ 28.41 | 9.74 ~ 33.84 | **50.12 ~ 52.92** |
| 跨窗离散度 | 182.3% | 148.3% | **5.6%** |
| P99 最高 | 65.47 ms | 56.59 ms | 67.21 ms |
| SM 时钟 | 1627 ~ 2835 MHz | **307** ~ 2790 MHz | **2632 ~ 2685 MHz** |
| 功耗 | 29.8 ~ 61.5 W | 19.9 ~ 53.8 W | **70.7 ~ 75.1 W** |
| 温度 | 59 ~ 70 ℃ | 58 ~ 68 ℃ | 68 ~ 74 ℃ |
| 降频 | 无 | 无 | 18/20 采样点 `sw_power_cap` |
| 判定 | unusable（+39.7%） | unusable（+16.3%） | **stable**（-0.1%） |
| 稳态吞吐 | — | — | **636.3 图/秒** |

## 3. 结论：轻载最不稳，功耗墙是唯一的锁频器

- 串行单图的推理间隙让 dGPU 回到空闲频率（遥测抓到 **307 MHz / 585 MHz**），下一批图重新爬升 → P95 无规律摆动；
- 满载批处理把频率钉在功耗墙对应的稳态（2632~2685 MHz，波动 2%），延迟离散度降到 5.6%；
- **温度与热降频全程不是根因**：58~74 ℃ 未触顶，`sw_thermal`/`hw_slowdown` 全程 Not Active；
- 「跑热了就稳定」与「独占机器能消除抖动」两条直觉都被否掉（两轮中位数差 33%，独占轮反而更差）。

## 4. 锁频权限探测

```bash
nvidia-smi -lgc 2100,2100
# The current user does not have permission to change clocks for GPU 00000000:01:00.0.
```

当前账户无权限。这条必须写进落地前置清单：**目标工控机上用有权限的账户验证 `-lgc` 生效后重测**。
无权限时的替代方案（本章实测有效）：让 GPU 持续满载（批处理 + 队列），功耗墙会自动稳压。

## 5. 工具与产物

- 工具：`python -m qc_cascade.long_run --minutes 10 --window-s 30 --settle-s 60 --engine ort|torch --size --batch`
- 四档判定写死在 `verdict()`：`stable` / `ramp`（尾段更快=前段是爬升期）/ `drift` / `unusable`；
  **功耗墙稳压型降频不计作劣化**（`power_cap_samples` 单独记录），热降频才算坏信号。
- 产物：[ort-640x1](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/results/20261210-long-run-ort-640x1.json)、
  [ort-640x1 独占轮](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/results/20261210-long-run-ort-640x1-clean.json)、
  [torch-416x32](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/bench/results/20261210-long-run-torch-416x32.json)
- 知识化：[14 章 长跑稳定性](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/concepts/14-long-run-stability.md)

## 6. 质量门

| 门 | 判定 | 证据 |
|---|---|---|
| G1 事实无因果词 | 通过 | §2 全为测量值；因果解释集中在 §3 并标注为推断 |
| G2 洞察四元组 | 通过 | 现象：单图 P95 离散度 182% vs 批处理 5.6%；根因：间隙掉频；影响：承诺值须取 P99 且优先批处理；建议：锁频或满载 + 长跑验收 |
| G3 模式可迁移 | 通过 | 「短压测不给承诺值」已沉淀为 `bench-claim-discipline` v1.3.0 的 S3.5 与反模式第 9/10 条 |
| G4 行动项原子化 | 通过 | A-3 拆为「本机长跑（已完成）」与「目标机锁频重测（待目标机）」两项，各有独立验收 |
