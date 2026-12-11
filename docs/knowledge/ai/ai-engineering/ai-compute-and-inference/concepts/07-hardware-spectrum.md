---
id: "ai-compute-and-inference-07-hardware-spectrum"
type: Tutorial
title: "五种 AI 芯片：一条用通用性换效率的阶梯"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/concepts/07-hardware-spectrum.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wx-18-five-arch
    - id: wx-11-cpu-gpu-tpu
---

# 五种 AI 芯片：一条用通用性换效率的阶梯

## 五种架构，一个坐标轴

文章的核心判断是：五种架构在**灵活性、并行能力、内存访问方式**三者之间做出根本不同的取舍 [F-075](../references/facts.md)。把它们排成一条阶梯，读起来最省力：

```
通用 ←——————————————————————————————→ 专用
CPU     GPU      TPU      NPU      LPU
```

主轴只有一句话：**每进一步专用化，都以牺牲通用性换取效率** [F-081](../references/facts.md)。

| 架构 | 为谁而做 | 关键结构 | 内存策略 | 典型场景 |
|---|---|---|---|---|
| CPU | 通用计算 | 少数强核 + 多层缓存 | 片外 DRAM | 操作系统、数据库、逻辑密集 [F-052](../references/facts.md) |
| GPU | 同构海量并行 | 数千小核，SIMT | HBM，高带宽高延迟 | 训练与通用推理 [F-053](../references/facts.md) |
| TPU | 矩阵乘法 | MAC 网格（脉动阵列），**编译器调度** | 片上缓冲 + HBM | 神经网络训练/推理 [F-054](../references/facts.md) [F-076](../references/facts.md) |
| NPU | 边缘推理 | 神经计算引擎 + MAC 阵列 + 片上 SRAM | **低功耗系统内存**，非 HBM | 手机、可穿戴、IoT [F-077](../references/facts.md) |
| LPU | 极低延迟推理 | 权重全在片上 SRAM，**无缓存未命中** | 无片外关键路径 | 低延迟生成（Groq） [F-079](../references/facts.md) |

## 三个容易被忽略的分野

### 1. TPU 与 GPU 的真正差别是「谁调度」

GPU 由硬件调度线程束——调度器决定下一组跑谁；TPU 的执行**由编译器控制而非硬件调度** [F-076](../references/facts.md)。

这个差别带来一个非常具体的后果：

> **GPU 能在运行时适应你，TPU 只能在编译时适应你。**

所以模型频繁改动、算子边缘奇异时，GPU 更省心；模型结构稳定、大批量同构时，TPU 的单位效率更高。这不是性能差异，是**变更频率的差异**。

### 2. NPU 的约束是「瓦特」，不是「FLOPS」

NPU 用低功耗系统内存而不是 HBM，目标是在**个位数瓦特**的功耗预算内跑推理 [F-077](../references/facts.md)；Apple Neural Engine 与 Intel 的 NPU 都走这条路线 [F-078](../references/facts.md)。

把 NPU 当「小号 GPU」去比 FLOPS 是错的——它的设计方程式是「每瓦能跑多少推理」，因为在手机上，热与电池是硬墙。

### 3. LPU 拿容量换确定性

LPU 把片外内存完全移出关键路径，所有权重放在片上 SRAM，执行完全确定、由编译器调度，因此**不会发生缓存未命中，也没有运行时调度开销** [F-079](../references/facts.md)。

代价是单芯片容量有限——跑大模型可能需要连接数百颗芯片 [F-080](../references/facts.md)。

**这个取舍的本质**：它把「延迟的方差」压到接近零。对于需要稳定 P99 的交互式产品，这可能比峰值吞吐更值钱；对于跑大模型训练，容量墙则无法绕开。

## 选型判据：先问三句

用 [knowledge-map](../references/knowledge-map.md) 的 T-9，选型对话按这个顺序走：

1. **谁调度？** 编译器（TPU/LPU）→ 图必须相对静态；硬件（GPU）→ 图可以动态。
2. **预算是瓦特还是美元？** 端侧看瓦特（NPU），云端看每 Token 成本（GPU/TPU）。
3. **要峰值还是要尾部？** 要 P99 稳定看「确定性」（LPU/TPU），要通用性与生态看 GPU。

> 三问都不问就比 FLOPS，等于用「马力」选卡车——不看载重、路况和油费。

## 与前后文的接口

- 五种架构的「为什么」→ [04](04-why-accelerators.md)
- GPU 内部细节 → [05](05-gpu-anatomy.md)
- TPU 第八代双芯片 → [06](06-tpu-architecture.md)
- LPU 的「无缓存未命中」为什么重要 → [08](08-inference-two-phases.md) 的解码瓶颈

## 反模式

- ❌ 「专用芯片一定更快」——专用化只对**匹配的负载**更快，对不匹配的负载可能慢一个数量级。
- ❌ 用训练芯片做低延迟推理——训练优化吞吐，推理优化延迟，方向相反（[06](06-tpu-architecture.md) 已用 8t/8i 证明厂商自己都承认）。
- ❌ 把「生态」当软性指标——换芯片要改代码的成本，往往比芯片本身的价差大。
