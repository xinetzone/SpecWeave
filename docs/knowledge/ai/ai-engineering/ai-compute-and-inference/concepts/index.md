---
id: "ai-compute-and-inference-concepts-index"
type: Reference
title: "AI 算力栈与推理工程教程 概念解析"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/concepts/index.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
---

# AI 算力栈与推理工程教程 概念解析

16 篇，按「意图层 → 模型层 → 算力层 → 推理层 → 系统层」单向推进，每篇可独立阅读，但顺序阅读收益更大。

| 段 | 文档 | 主题 |
|---|---|---|
| — | [00-overview.md](00-overview.md) | 教程骨架、五段结构、四条必读限定、自检三问 |
| 意图层 | [01-intelligence-paths.md](01-intelligence-paths.md) | 具身 AI vs 物理 AI、五术语辨析、Agent 定义与五种类型 |
| 模型层 | [02-model-lineage-and-selection.md](02-model-lineage-and-selection.md) | GPT-2→6 五次拐点、四档模型价目、272K 跳档、路由前提 |
| 模型层 | [03-llm-pipeline.md](03-llm-pipeline.md) | 五阶段生产线、验证回流线、Python `.pyc` 类比、三条判据 |
| 算力层 | [04-why-accelerators.md](04-why-accelerators.md) | 矩阵乘法物理、CPU 搬运瓶颈、GPU 同构代价、TPU 脉动阵列、GPU 诞生史 |
| 算力层 | [05-gpu-anatomy.md](05-gpu-anatomy.md) | SM 六部件、存储四级降级、延迟隐藏、占用率与访存模式 |
| 算力层 | [06-tpu-architecture.md](06-tpu-architecture.md) | 训练/推理分家、8t 五项与 8i 三项、SRAM ×3 的动机、四款系统与 GA 状态 |
| 算力层 | [07-hardware-spectrum.md](07-hardware-spectrum.md) | CPU/GPU/TPU/NPU/LPU 光谱、谁调度、瓦特约束、选型三问 |
| 推理层 | [08-inference-two-phases.md](08-inference-two-phases.md) | 预填充 vs 解码、Token 旅程、KV 记账本、TTFT/TPOT、批处理双刃 |
| 推理层 | [09-kv-cache.md](09-kv-cache.md) | 显存三块、并发倒推式、三层优化、前缀缓存 ROI、272K 隐藏账单 |
| 推理层 | [10-inference-engineering.md](10-inference-engineering.md) | 六项技术取舍表、五条接口层杠杆、自建三问、决策流程 |
| 系统层 | [11-agent-architecture.md](11-agent-architecture.md) | 五部件一循环、结构化动作、外层终止、Guardrails 三次拒绝权 |
| 系统层 | [12-agent-memory.md](12-agent-memory.md) | 窗口三陷阱、三类记忆三种检索、记忆设计四字段 |
| 系统层 | [13-coding-agent.md](13-coding-agent.md) | Harness 九步、HITL 位置、Curate、九层上下文与缓存顺序 |
| 系统层 | [14-multimodal.md](14-multimodal.md) | patch/编码/投影/融合、自回归 vs 扩散、视觉成本的平方性 |
| 系统层 | [15-nvidia-open-models.md](15-nvidia-open-models.md) | 三条模型线、协同设计 4 比特、环境多样性的稀缺性、开放飞轮 |

## 阅读路径

- **选型与算账**：02 → 10 → 09
- **硬件原理**：04 → 05 → 06 → 07
- **Agent 产品**：11 → 13 → 12，回到 10 算账
- **对外写材料**：先查 [facts.md](../references/facts.md) 的 status 列

```{toctree}
:hidden:
:maxdepth: 2

00-overview
01-intelligence-paths
02-model-lineage-and-selection
03-llm-pipeline
04-why-accelerators
05-gpu-anatomy
06-tpu-architecture
07-hardware-spectrum
08-inference-two-phases
09-kv-cache
10-inference-engineering
11-agent-architecture
12-agent-memory
13-coding-agent
14-multimodal
15-nvidia-open-models
```
