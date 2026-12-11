---
id: "ai-compute-and-inference-00-overview"
type: Tutorial
title: "从智能到算力：这本教程的骨架与读法"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/concepts/00-overview.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wechat-album
    - id: wechat-article
---

# 从智能到算力：这本教程的骨架与读法

一句话：把「AI 为什么需要专用芯片 → 模型怎么跑起来 → 钱花在哪 → Agent 怎么不出事」串成一条能自检的链路。

材料来自公众号**「屁屁好看走得快」**专辑「科技&心智」的 27 篇科普（2026-07-07 ~ 2026-12-10），其中 **24 篇可读**、3 篇因删除或作者隐私设置不可读（见 [source-manifest.md](../references/source-manifest.md)）。原作者多篇标注 `Source: ByteByteGO`，属信息图改写型科普，不是原始论文或官方文档——这一点决定了本教程的用法：**把它当路线图，不当规格书**。

## 五段结构

| 段 | 页面 | 回答的问题 |
|---|---|---|
| 意图层 | [01](01-intelligence-paths.md) | 我们在造的「智能」到底是什么？Agent 与聊天机器人的分野在哪？ |
| 模型层 | [02](02-model-lineage-and-selection.md) · [03](03-llm-pipeline.md) | 五代模型各解决了什么？同一件事该派哪个模型、花多少钱？一条模型是怎么生产出来的？ |
| 算力层 | [04](04-why-accelerators.md) ~ [07](07-hardware-spectrum.md) | 为什么非要用 GPU/TPU？它们内部长什么样？五种 AI 芯片在拿什么换什么？ |
| 推理层 | [08](08-inference-two-phases.md) ~ [10](10-inference-engineering.md) | 一次回答被切成哪两段？显存被谁吃掉？优化为什么总是此消彼长？ |
| 系统层 | [11](11-agent-architecture.md) ~ [15](15-nvidia-open-models.md) | Agent 怎么循环、怎么记事、Coding Agent 怎么装上下文、多模态怎么接、生态怎么站位？ |

## 先记住四条限定（否则会读错）

1. **第八代 TPU 已发布，但官方状态是「即将推出」。** 文章用「现在分成两款」的在售口吻写 TPU 8t/8i；核验时点官方四款第八代系统全部标注「即将推出」，唯一「已全面推出」的是第七代 Ironwood。凡涉及「现在能买到」，一律按 Ironwood 理解。见 [verification.md](../references/verification.md) 的 V-13。
2. **价格是 2026-12 的快照。** GPT-6.2 Astra $8/$40、Sol $2/$10、Luna $0.10/$0.50（每百万 Token）均已用官方价目表交叉证实，但模型迭代以周计，`stale_after` 之后必须复核。
3. **「数千倍」「秒/毫秒/微秒」是数量级直觉。** 它们不绑定模型规模与批大小，不能当基准引用（V-20）。
4. **教程里的因果句式来自执行者推断**，不是原文结论。全部落在 [knowledge-map.md](../references/knowledge-map.md) 的 M-1~M-5，标了置信与反例。

## 怎么读

- **只想做技术选型**：读 [02](02-model-lineage-and-selection.md) → [10](10-inference-engineering.md) → [09](09-kv-cache.md)，三页覆盖「选模型、算成本、定延迟」。
- **想搞懂硬件**：按 [04](04-why-accelerators.md) → [05](05-gpu-anatomy.md) → [06](06-tpu-architecture.md) → [07](07-hardware-spectrum.md) 顺序读，这是一条从「为什么」到「长什么样」再到「还有什么选择」的直线。
- **要做 Agent 产品**：读 [11](11-agent-architecture.md) → [13](13-coding-agent.md) → [12](12-agent-memory.md)，再回到 [10](10-inference-engineering.md) 算账。
- **要写对外材料**：所有数字先查 [facts.md](../references/facts.md) 的 status 列，`registered` 的不许当事实引用。

## 自检三问（读完应能答）

1. 同样一句「帮我查订单」，为什么聊天机器人是一问一答、Agent 是一轮循环？差在哪三个部件？
2. 为什么预填充快但解码慢，而「批处理」会同时改善吞吐、恶化单用户等待？
3. 一份 80% 内容重复的长文档问答，先降模型规格和先固定前缀，哪个更省钱？依据是什么价差？

答不出来的那一问，指向对应页面回看——本教程的设计目标不是让你记住 27 篇文章，而是让这三问答得出**有依据的答案**。
