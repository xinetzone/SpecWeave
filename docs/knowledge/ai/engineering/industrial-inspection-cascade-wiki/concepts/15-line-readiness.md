---
okf_version: "0.2"
type: Concept
id: "industrial-inspection-line-readiness"
title: "产线就绪判定：把 11~14 章的实测结论压成一条命令"
category: "ai"
description: "把前面各章散落的边界条件（长跑判定、离散度、热降频、NMS 位置与候选数、锁频、节拍预算、P99 缓冲）合成一个可执行门禁：`check-line-readiness.py` 读长跑产物 + 部署配置，输出 commit_ok / needs_adjust / cannot_commit 与逐项修复建议，退出码 0/2/3 可直接接 CI 与交接验收。本章给出六项检查的阈值来源、真实判定示例（含 4 路 30 fps 场景差 72.4 ms 的结论）与三条"这个工具不能做什么"。"
tags: [产线就绪, 门禁, 节拍承诺, P99, 缓冲系数, 交接验收, 边缘质检]
status: "verified"
date: "2026-12-10"
last_verified: "2026-12-10"
security_level: "public"
maturity: "L1-draft"
source: "../../../../../../apps/samples/qc-cascade-pytorch/src/qc_cascade/line_readiness.py"
---

# 产线就绪判定：把 11~14 章的实测结论压成一条命令

> **一句话**：前面每一章都得出了一个"边界"，但它们散落在七份文档里，落地时没人会逐条对照。`check-line-readiness.py` 把它们压成六项检查 + 三态结论 + 退出码：**能不能承诺节拍，一条命令给答案，不能就说清差多少、该改哪一条。**

## 1. 为什么需要一个门禁

前面四轮的结论分别否定了四种"想当然"：

| 章 | 否定的直觉 | 留下的边界 |
|---|---|---|
| [11](11-gpu-path.md) | "上卡单图就快" | 收益在批处理；单图与 CPU int8 同级 |
| [12](12-fp16-fidelity.md) | "fp16 只省显存" | 置信度漂移 3.07% 会改判 τ 附近样本 |
| [13](13-gpu-stack-limits.md) | "换引擎就更快、多流能扩吞吐" | ORT 单图赢/批处理输；多流 0.94~1.01× |
| [14](14-long-run-stability.md) | "轻载更稳、跑热就稳" | 串行单图离散度 182%，批处理 5.6% |

问题在于：**这四条边界要靠人记住并逐条自查**。交接时最常发生的不是"不知道"，而是"漏了一条"——尤其是 NMS 位置、候选数上限、锁频状态这类"配置项"，它们不在代码里也不在压测报告里。

## 2. 六项检查与阈值来源

| 检查项 | 通过条件 | 阈值出处 |
|---|---|---|
| `LONG_RUN` | 至少一份长跑产物判定 `stable` | 14 章四档判定 |
| `SPREAD` | 基准配置跨窗 P95 离散度 ≤ 100% | 14 章（单图 182% 判 unusable，批处理 5.6% 判 stable） |
| `THERMAL` | 基准配置无 `sw_thermal` / `hw_slowdown` 采样点 | 14 章 F-066：功耗墙稳压**不计**，热降频才算 |
| `NMS` | 候选数 ≤ 1000 **且** NMS 在设备端 | 13 章：8400 候选设备端 3.67 ms / 主机端 51.74 ms |
| `CLOCK` | 批处理路径免检；串行单图必须已锁频 | 14 章 F-064：dGPU 在间隙掉到 307 MHz |
| `BUDGET` | 承诺 P99（= P99 最大 × 1.2）≤ 单帧预算 | 14 章：批处理 P99 67.2 ms ≈ P95×1.34 |

承诺值口径写死在代码里：`commit_p99 = P99_max × 1.2`，同时报 `P95_median × 1.5` 供排产参考。**用 P99 而不是 P95**，因为堵料由尾延迟决定（14 章 P99 最高 67 ms，是 P95 中位的 4~6 倍）。

## 3. 真实判定示例

### 3.1 单相机 80 ms 预算，混入两份长跑

```bash
python scripts/check-line-readiness.py \
  --long-run bench/results/20261210-long-run-torch-416x32.json \
  --long-run bench/results/20261210-long-run-ort-640x1-clean.json \
  --beat-ms 80
```

结果：`needs_adjust`（退出码 2）。基准自动选中 `torch:416x32`（stable 优先）：
P95 中位 50.29 ms、P99 最大 67.21 ms、离散度 5.6% → 承诺 P99 **80.7 ms**，超预算 0.7 ms。

**注意这个行为**：另一份串行单图产物（离散度 148.3%）**不会**拦住判定——它被判为"不是基准配置"，
因为已选方案是批处理。这是刻意的：门禁拦的是"所选配置不够用"，不是"仓库里还有烂数据"。

### 3.2 4 路相机 30 fps（每帧预算 8.3 ms）

```bash
python scripts/check-line-readiness.py \
  --long-run bench/results/20261210-long-run-torch-416x32.json --cameras 4 --fps 30
```

结果：`needs_adjust`，`BUDGET` 报 **承诺 80.7 ms 超预算 8.3 ms（差 72.4 ms）**。

这条最能说明工具的用处：**单机 4 路 30 fps 用 batch32 也接不住**——1074 图/秒的理论吞吐是 batch
摊薄后的数字，而"每帧 8.3 ms"要求的是端到端延迟，两者不是同一个量。想接住要么降帧率、要么加台机器。

### 3.3 交付评审时的反模式自查

```bash
python scripts/check-line-readiness.py --long-run ... --host-nms --candidates 8400
```

`NMS` 直接 `block`（主机端 51.74 ms 是设备端的 14 倍）。这条检查存在的理由很实际：YOLOX/Ultralytics
官方 demo 默认就在 numpy 里做 NMS，照抄进产线不报错、不变慢得出奇——只是永远达不到节拍。

## 4. 三条"这个工具不能做什么"

1. **不能替代长跑**：它读的是长跑产物；没有产物就返回 `cannot_commit` + `DATA` 阻断，不会替你猜。
2. **不能判定精度**：节拍与召回是两条独立验收线；本工具只管延迟，召回请走 [05 章](05-data-and-acceptance.md)与
   `check-resolution.py`。
3. **不能在没权限的机器上判定锁频**：`nvidia-smi -q -d CLOCK` 不可用时返回 `adjust`（`锁频状态未知`），
   而不是默认"没问题"——13/14 章的教训是**默认为安全比报错更贵**。

## 5. 与其他门禁的分工

| 门禁 | 回答什么 | 退出码 |
|---|---|---|
| `check-resolution.py` | 输入能不能降到 416（精度面） | 0 / 2 / 3 |
| `check-line-readiness.py` | 当前配置能不能承诺节拍（延迟面） | 0 / 2 / 3 |
| `long_run` | 稳态延迟与漂移（数据面） | 0 / 2 |
| `pytest` | 决策链与工具自身正确性 | 0 / 1 |

四者互不替代：**精度够但节拍不够**、**节拍够但抖动太大**、**抖动可接受但配置是反模式**，都是独立失败模式。

## 6. 三个反直觉发现

1. **"有 stable 就能承诺"是错的**：还要过离散度、NMS 位置、锁频、预算四关；本例中 stable 的配置仍因超预算 0.7 ms 被拦。
2. **多份产物里怎么挑基准，决定结论**：自动选 batch 最大的 stable 配置，等于把"能批处理就别串行"写进了判定逻辑。
3. **4 路 30 fps 与 1074 图/秒不矛盾**：前者约束端到端延迟（8.3 ms/帧），后者是批摊薄吞吐——**同一台机器可以吞吐达标而延迟不达标**，这是最容易被"吞吐数字"骗过去的地方。

## 7. 本章事实（可核验）

| 编号 | 事实 |
|---|---|
| F-069 | `check-line-readiness.py` 对 `torch-416x32` 长跑 + 80 ms 预算给出 `needs_adjust`：承诺 P99 80.7 ms，超 0.7 ms，退出码 2。 |
| F-070 | 同一产物按 4 路 × 30 fps 折算（每帧 8.3 ms）判 `needs_adjust`，差 72.4 ms。 |
| F-071 | `--host-nms` 触发 `NMS` 阻断（依据 13 章 51.74 ms vs 3.67 ms），退出码 3。 |
| F-072 | 基准配置自动优先取 batch 更大的 `stable` 长跑；其它配置不参与阻断判定。 |
| F-073 | 锁频探测不可用时结论为 `adjust`（状态未知），不默认为通过。 |

---

**上游**：[11](11-gpu-path.md) · [12](12-fp16-fidelity.md) · [13](13-gpu-stack-limits.md) · [14](14-long-run-stability.md)
**下游**：交接验收清单 · CI 门禁（退出码）
