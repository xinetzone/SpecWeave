---
okf_version: "0.2"
id: "ai-compute-and-inference-bundle"
type: bundle
title: "从智能到算力：AI 算力栈与推理工程教程"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/index.toml"
description: 公众号「屁屁好看走得快」专辑「科技&心智」27 篇（24 篇可读）的核验转化教程——具身/物理 AI 分野、GPT-2→6 五代拐点、四档模型价目与 272K 跳档、五阶段生产线、矩阵乘法驱动下的 CPU/GPU/TPU/NPU/LPU 光谱、预填充与解码的相反瓶颈、KV Cache 显存经济学、Agent 五部件与记忆、Coding Agent 九步循环与九层上下文
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wechat-album
    - id: wechat-article
    - id: openai-docs
    - id: openai-pricing
    - id: llmapi-prices
    - id: google-cloud-tpu
    - id: google-cloud-next-26
    - id: nvidia-cosmos
---

# 从智能到算力：AI 算力栈与推理工程教程

> **类型**：科普专辑核验转化教程（公众号文章 → 官方文档/价目表交叉核验）
> **信源**：微信公众号「屁屁好看走得快」专辑「科技&心智」，27 篇（2026-07-07~2026-12-10），24 篇可读；另有 7 个独立核验源（OpenAI 文档与价目表、Google Cloud TPU、Cloud Next 纪要、第三方价目汇总、NVIDIA 模型报道）
> **采集协议**：`wechat-public-okf`（公开文章 → OKF），失败清单见 [source-manifest.md](references/source-manifest.md)
> **方法论编排**：`seven-concepts-cmd` 场景 4（知识沉淀）R → I → E → V → C
> **P0 核验**：24 项 ✅12 / ⚠️6 / ❌2 / ◻️4，见 [verification.md](references/verification.md)

## 这份教程解决什么

网上的 AI 科普大多停在「有这回事」：知道有 GPU、知道有 KV Cache、知道 Agent 有记忆。但**为什么**、**什么时候会踩坑**、**同一个现象背后是不是同一个机制**，很少被串起来。

本包把 27 篇零散科普重排成一条**可自检的因果链**：智能的定义决定预算方向 → 模型层决定用哪个 SKU 与花多少钱 → 算力层解释为什么非要专用芯片 → 推理层给出成本与延迟的账本 → 系统层落到 Agent 的护栏与记忆。

## 三处必读限定（先读）

> 1. **第八代 TPU 已发布、未 GA**。文章用「现在分成两款」的在售口吻写 TPU 8t/8i；官方四款第八代系统全部标注「即将推出」，唯一「已全面推出」的是第七代 Ironwood [F-066](references/facts.md)。且产品线已从两款扩至四款（新增 8tx、8i Max）[F-065](references/facts.md)。见 V-12 / V-13。
> 2. **长上下文有两重账单**：显存与带宽随长度线性增长，**且**跨过 272K 后整单输入按 2 倍计 [F-033](references/facts.md)。「窗口够大就随便塞」在两个层面同时错。
> 3. **价格是 2026-12 快照**：GPT-6.2 Astra $8/$40、Sol $2/$10、Luna $0.10/$0.50 均经官方与第三方双源证实 [F-028](references/facts.md)~[F-037](references/facts.md)，但型号版本号必须带上（`GPT-6 Astra` 与 `GPT-6.2 Astra` 是两个 SKU）。

## 文档结构

### concepts/ —— 16 篇概念教程

| 段 | 文档 | 主题 |
|---|---|---|
| — | [00-overview.md](concepts/00-overview.md) | 骨架、五段结构、四条限定、自检三问 |
| 意图层 | [01-intelligence-paths.md](concepts/01-intelligence-paths.md) | 具身 AI vs 物理 AI、五术语、Agent 类型与形态 |
| 模型层 | [02-model-lineage-and-selection.md](concepts/02-model-lineage-and-selection.md) | GPT-2→6 五次拐点、四档价目、272K 跳档、路由前提 |
| 模型层 | [03-llm-pipeline.md](concepts/03-llm-pipeline.md) | 五阶段生产线、验证回流线、`.pyc` 缓存类比 |
| 算力层 | [04-why-accelerators.md](concepts/04-why-accelerators.md) | 矩阵乘法物理、搬运瓶颈、同构性代价、GPU 诞生史 |
| 算力层 | [05-gpu-anatomy.md](concepts/05-gpu-anatomy.md) | SM 六部件、存储四级、延迟隐藏、占用率 |
| 算力层 | [06-tpu-architecture.md](concepts/06-tpu-architecture.md) | 训练/推理分家、8t 五项与 8i 三项、SRAM ×3 动机、四款与 GA 状态 |
| 算力层 | [07-hardware-spectrum.md](concepts/07-hardware-spectrum.md) | 五种架构光谱、谁调度、瓦特约束、选型三问 |
| 推理层 | [08-inference-two-phases.md](concepts/08-inference-two-phases.md) | 预填充 vs 解码、Token 旅程、TTFT/TPOT、批处理双刃 |
| 推理层 | [09-kv-cache.md](concepts/09-kv-cache.md) | 显存三块、并发倒推、三层优化、前缀缓存 ROI |
| 推理层 | [10-inference-engineering.md](concepts/10-inference-engineering.md) | 六项取舍、五条接口层杠杆、自建三问、决策流程 |
| 系统层 | [11-agent-architecture.md](concepts/11-agent-architecture.md) | 五部件一循环、结构化动作、外层终止、三道闸 |
| 系统层 | [12-agent-memory.md](concepts/12-agent-memory.md) | 窗口三陷阱、三类记忆、记忆设计四字段 |
| 系统层 | [13-coding-agent.md](concepts/13-coding-agent.md) | Harness 九步、HITL 位置、Curate、九层上下文与缓存顺序 |
| 系统层 | [14-multimodal.md](concepts/14-multimodal.md) | patch/编码/投影/融合、自回归 vs 扩散、视觉成本平方性 |
| 系统层 | [15-nvidia-open-models.md](concepts/15-nvidia-open-models.md) | 三条模型线、协同设计 4 比特、环境稀缺性、开放飞轮 |

### references/ —— 信源登记与核验

| 文档 | 说明 |
|---|---|
| [source-manifest.md](references/source-manifest.md) | 采集入口、账号与所有权信号、24 条来源、3 条失败清单、停步规则 |
| [facts.md](references/facts.md) | F-001~F-139（`page_fact` 72 + `author_claim` 67；公众号 119 + 独立源 20） |
| [verification.md](references/verification.md) | 24 项 P0 核验、7 项官方补充事实、不可核验边界 |
| [knowledge-map.md](references/knowledge-map.md) | 三层地图、M-1~M-5 机制假设、T-1~T-10 实践、I-1~I-5 洞察 |

### examples/ —— 可复现示例

| 文档 | 说明 |
|---|---|
| [01-cost-latency-review.md](examples/01-cost-latency-review.md) | 长文档问答的成本与延迟体检：十步 + 失败归因表 |
| [02-agent-guardrails.md](examples/02-agent-guardrails.md) | 三道闸 + HITL 卡点 + 记忆四字段：10 项验收清单 |

## 五条核心洞察

来自 [knowledge-map.md](references/knowledge-map.md) 的 I 阶段产出：

1. **专用化的商品是「可预测性」，不是峰值算力**——TPU/NPU/LPU 的共同点是把调度从运行时搬到编译时；推理服务卖的是 P99 与单位成本。
2. **推理成本由内存带宽与缓存命中定价，不由模型大小定价**——缓存输入只要未缓存的 5%，重复输入的价差是 20 倍，远大于模型价差。
3. **长上下文是容量指标，不是能力指标**——窗口翻倍后应更主动裁剪；注意力噪声与 272K 跳档同时在惩罚「全塞」。
4. **模型越强，护栏越重要**——失败模式从「说错话」变成「做了不该做的事」；权限是外部约束，提示词不构成防线。
5. **记忆的边界是上下文边界**——没被检索进上下文，等于不存在；只建库不设策略，就是更贵的日志。

## 同一件事的不同层级

本包最值得带走的一条结构感（属执行者归纳，非原文结论）：**同一个目标（减少重复搬运）在四个层级、五个位置被反复解决**——

| 层级 | 做法 | 出处 |
|---|---|---|
| 芯片 | TPU 把片上 SRAM 做到 3 倍 | [F-074](references/facts.md) |
| 芯片 | LPU 把权重全放片上，消除缓存未命中 | [F-079](references/facts.md) |
| 系统 | 分页注意力减少碎片、前缀缓存复用开头 | [F-094](references/facts.md) |
| 计费 | 缓存输入 5% 价差 | [F-032](references/facts.md) |
| 装配 | Coding Agent 把稳定层放前 | [F-113](references/facts.md)~[F-120](references/facts.md) |

## 主题关联

- [Loop Engineering 知识库](../concepts/loop-engineering-knowledge-base.md)：Harness 外层执行机制——本包 [13](concepts/13-coding-agent.md) 的九步循环是其推理侧对应物。
- [Orca Bots 教程](../orca-bots/index.md)：同为公众号文章核验转化；Orca 的 worktree 隔离与本包的 Agent 循环是「执行隔离」与「上下文治理」两个切面。
- [dsh-context 教程](../dsh-context/index.md)：上下文生命周期可视化——可直接用来观测本包 [09](concepts/09-kv-cache.md) 的缓存命中。

## 已知边界

- **未实测**：未运行推理服务、未接触 GPU/TPU 硬件；所有性能与显存数字来自信源，非本机测量。
- **3 篇缺口**：第 02（已删除）、15、24 篇（作者隐私设置）不可读，涉及主题（Agent 生态入口之争、Claude 写诗、8 种 AI 芯片）不在本包覆盖范围，正文不引用、不推测。
- **4 条单源需限定引用**：F-034（Terra 单价）、F-046（秒/毫秒/微秒量级）、F-126（Nemotron 3 三档）、F-127（Cosmos 3 Edge 参数量）。
- **2 条判否并已改口径**：V-12（两款→四款）、V-13（未 GA 写成在售）。
- **作者身份未验证**：公开个人号，文末自标「个人观点，仅供参考」；因果表述一律按 `author_claim` 登记。
- **时效**：价格与产品代次以周计变化，`stale_after` 设为 2027-03-11。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
references/index
examples/index
log
```
