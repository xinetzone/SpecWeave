---
id: "ai-compute-and-inference-06-tpu-architecture"
type: Tutorial
title: "TPU 的架构：训练与推理为什么会分家"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/concepts/06-tpu-architecture.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wx-06-tpu-arch
    - id: google-cloud-tpu
    - id: google-cloud-next-26
---

# TPU 的架构：训练与推理为什么会分家

## 先读这条状态提示

> ⚠️ **第八代 TPU 已发布，官方状态为「即将推出」。** 核验时点 Google Cloud 页面对 TPU 8t / 8i / 8tx / 8i Max 四款系统全部标注「即将推出」，唯一「已全面推出」的是第七代 Ironwood [F-066](../references/facts.md)。第三方报道亦称两款 8 代芯片采用 2nm、目标 2027 年末量产。
>
> 文章原文用「过去 TPU 是一种芯片干所有事，现在分成两款」的在售口吻叙述 [F-061](../references/facts.md)，**这是本包最重要的一处状态误读**（V-13）。本页一律按「已发布、未 GA」表述；要做采购或迁移规划，请以 Ironwood 为当前可用基线。

## 分化的理由：两种负载的经济模型不同

一句话：**训练买吞吐，推理买延迟。**

| | TPU 8t（训练） | TPU 8i（推理） |
|---|---|---|
| 优化目标 | 最大吞吐量 | 最低延迟 |
| 典型负载 | 万亿参数预训练、密集计算 | Agentic AI、思维链、MoE 路由 |
| 规模 | 单 Superpod **9,600** 芯片 | 单 Pod **1,152** 芯片 |
| 相对上代 | 每 Pod 算力近 **3 倍** | 性价比 **+80%** |
| 关键手段 | SparseCore 卸载、FP4、Virgo 拓扑、RDMA 直连存储 | 片上 SRAM ×3（384MB）、CAE、Boardfly ICI |

数据来源：官方 TPU 8t / 8i 规格卡与 Cloud Next 纪要 [F-063](../references/facts.md) [F-064](../references/facts.md) [F-073](../references/facts.md) [F-074](../references/facts.md) [F-065](../references/facts.md) [F-066](../references/facts.md)。

**「分家但不断栈」是关键设计**：两款芯片共享软件栈、共用主机与冷却方案，开发者不用改代码 [F-067](../references/facts.md)。共同底座包括 [F-068](../references/facts.md)：

- **Axion ARM 主机**：用自研 ARM CPU 替代 x86，消除主机侧瓶颈。
- **第四代液冷**：与 Ironwood 同源，冷板直接贴在功耗芯片上。
- **同一套软件栈**：Pallas、MOSAIC、PyTorch、JAX、Keras，底层由 XLA 转换。官方软件栈还列出 TorchTPU、OpenXLA、MaxText、Tunix、vLLM、SGLang [F-069](../references/facts.md)。

> 这条「共用软件栈」比规格更值得记：它意味着**硬件分化不传递到代码层**。反过来说，如果某个平台换芯片就要改代码，那它的专用化收益会被迁移成本吃掉——这正是 [07](07-hardware-spectrum.md) 里 LPU 路线要付的账单。

## TPU 8t：为训练而生的五项

| 改进 | 解决什么 | 核验 |
|---|---|---|
| SparseCore 把集合通信卸载出去 | 消除「零运算」带来的空转瓶颈 | 文章口径 |
| TPU/MXU 重叠与均衡扩展 | 让量化、softmax、层归一化与矩阵乘重叠执行，拉满 FLOPS | 文章口径 |
| 原生 FP4（从 FP8 降到 4-bit） | MXU 吞吐翻倍，缓解内存带宽 | ⚠️ 官方摘要未列，方向一致 [V-15](../references/verification.md) |
| Virgo 扁平两层交换 + 多平面 | 替代传统多层网络 | ✅ 拓扑经官方确认 [F-071](../references/facts.md)；「4 倍」⚠️ [V-14](../references/verification.md) |
| TPU 经 RDMA 直连 NIC 与存储 | 绕过 CPU 与 DRAM，存储带宽翻倍 | 文章口径 |

## TPU 8i：为推理而生的三项

| 改进 | 解决什么 | 核验 |
|---|---|---|
| 大容量片上 SRAM（384MB，上代 3 倍） | 让更多 KV 缓存留在片上，减少核心等数据 | ✅ [F-074](../references/facts.md) |
| CAE（Chiplet 上的集合通信加速引擎） | 替代 SparseCore 做集合通信，加速解码与思维链 | ✅ 引擎存在 [F-072](../references/facts.md)；「4 个」「5 倍」⚠️ |
| Boardfly ICI（板内全连接，替代 3D 环面） | 支持最多 1,152 芯片，降低 All-to-All 延迟 | ✅ 1,152 证实；拓扑名与「50%」⚠️ |

### 为什么「把 KV 缓存留在片上」是推理的核心动作

回到 [05](05-gpu-anatomy.md) 的存储层级：解码阶段每步都要读全部 KV 缓存。缓存放在片外，就要走 L2 → 全局内存的慢路径；放在片上 SRAM，就绕开了这条慢路径 [F-074](../references/facts.md)。

这就是 8i 把 SRAM 做到 3 倍的真实动机——**不是「内存更大」，而是「更少的解码步被显存延迟卡住」**。同一个逻辑在软件层的对应物是前缀缓存与分页注意力（[09](09-kv-cache.md)）：硬件和软件在解同一道题，只是层级不同。

## 第八代已经不止两款

官方称第八代已扩展为**四款**系统，并称这是首次在同一年内推出四款 [F-065](../references/facts.md)：

- **8t**：大规模预训练与嵌入密集型负载。
- **8i**：训练后与推理优化，服务大型 MoE 低延迟推理。
- **8tx**：安全与机密推理，面向受监管企业与政府，也适合小规模训练。
- **8i Max**：计算、SRAM、HBM 带宽均为 8i 两倍，面向超长上下文，单机架密度最高。

文章写「首次提供两种版本」在 2026-11-21 成立，核验时点已不完整（V-12）。**引用产品线时务必带上核验日期**。

## 三个判断

1. **训练/推理分家的动因是成本，不是性能**。同一块芯片同时服务两种负载，意味着在任一侧都不是最优。分家的代价是双份设计成本与双份验证——只有当规模大到两侧需求都足够极端时才划算。
2. **专用化到极致会撞上「模型变化」**：编译器调度的数据流对固定图很友好，但 MoE 路由、动态思维链长度都在改变图的形状。8i 专门点名「MoE 路由」与「思维链」正说明这一点——**它在为「不那么静态的推理」重新特化**。
3. **不要用「第几代」代替「状态」**。第八代已发布但未 GA，第七代已 GA；这两句话的信息量比「第八代更强」大得多。

## 反模式

- ❌ 把发布会参数写成在售能力（V-13 就是这个错误）。
- ❌ 认为 SRAM 变大就等于「上下文可以无限长」——片上加倍只推迟了瓶颈。
- ❌ 用「TPU 更快」做选型结论——先问模型结构是否静态、是否要改代码（[07](07-hardware-spectrum.md) 的 T-9）。
