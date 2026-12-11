---
id: "ai-compute-and-inference-02-model-lineage"
type: Tutorial
title: "GPT-2 到 GPT-6：五次能力拐点与怎么选模型"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/concepts/02-model-lineage-and-selection.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wx-04-gpt-lineage
    - id: wx-25-gpt6-selection
    - id: openai-docs
    - id: llmapi-prices
---

# GPT-2 到 GPT-6：五次能力拐点与怎么选模型

## 五代不是五代「更聪明」，而是五次定义变更

把五行参数摆在一起，能看到的是每代**改了什么是「模型」的边界**，而不只是变大 [F-015](../references/facts.md)~[F-021](../references/facts.md)：

| 代 | 年份 | 规模/窗口 | 那一代真正新增的东西 |
|---|---|---|---|
| GPT-2 | 2019 | 15 亿参数 | 验证 decoder-only Transformer 可行；只会续写，不会回答 |
| GPT-3 | 2020 | 1750 亿参数 | 上下文学习：看几个示例就能照着办 |
| GPT-4 | 2023 | 32K 窗口 | RLHF 让它**能回答问题**；开始看图 |
| GPT-5 | 2025 | 40 万窗口 | 内置推理：先产推理词元再给答案；ChatGPT 侧加 Router 判断要不要「思考」 |
| GPT-6 | 2026 | 105 万窗口 | 异步工具调用 + **中途引导**（Mid-turn Steering） |

**关键读法**：前两代是「把文本续写做到极致」，第三代出现**涌现式的任务跟随**，第四代才把「对话」补上，第五代把「思考过程」变成可训练对象，第六代的增量在**执行过程中的可控性**，而不是更长的答案。

`105 万 Tokens` 已由官方模型卡证实 [F-026](../references/facts.md)，第三方汇总也显示整个 GPT-6 家族都是 1.1M 档 [F-025](../references/facts.md)。

### 「中途引导」到底改了什么

它的边界比宣传语更窄：只走 Responses WebSocket API，更新进入队列、**不取消正在运行的工具、不撤销已完成的操作** [F-022](../references/facts.md)。异步工具调用同理——模型在应用跑慢任务时继续做**互不依赖**的工作，依赖该结果的部分必须等 [F-023](../references/facts.md)。

> 这解释了为什么「Agent 能自己改主意」不是魔法：它靠的是**把任务切成互不依赖的子图**，并在图上允许局部改写。长任务的架构难点从「模型够不够聪明」迁移到了「你的任务图能不能切」。

## 同一件事该派哪个模型

文章给的四档口径可以一句话记住 [F-027](../references/facts.md)：**疑难用 Astra、日常用 Sol、图文创作找 Terra、量大繁琐交给 Luna**。价格经官方与第三方双源核对：

| 档 | 型号 | 输入 / 输出（每百万 Token） | 核验 |
|---|---|---|---|
| 旗舰 | GPT-6.2 Astra | $8 / $40 | ✅ [F-028](../references/facts.md) [F-029](../references/facts.md) |
| 主力 | GPT-6.2 Sol | $2 / $10（约为 Astra 四分之一） | ✅ [F-030](../references/facts.md) [F-031](../references/facts.md) |
| 视觉速写 | GPT-6.1 Terra | $1 / $5 | ◻️ 型号存在，单价单源 [F-034](../references/facts.md) [F-035](../references/facts.md) |
| 批量 | GPT-6 Luna | $0.10 / $0.50 | ✅ [F-036](../references/facts.md) [F-037](../references/facts.md) |

> 注意型号版本号：`GPT-6.2 Astra`（$8/$40）与更早的 `GPT-6 Astra`（$10/$50）是**两个不同 SKU**，价目表里同时存在 [F-024](../references/facts.md)。看到「Astra 多少钱」先问版本号。

### 两个比单价更重要的价目规则

官方定价页写着两条容易被忽略的规则：

1. **长上下文跳档**：输入超过 **272K** 时，**整个请求**的输入与缓存费用按 2 倍计，输出按 1.5 倍计 [F-033](../references/facts.md)。不是「超出部分涨价」，是整单跳档。
2. **缓存价差**：缓存输入为 $0.10，未缓存输入为 $2.00——约 **5%** [F-032](../references/facts.md)。

这两条合在一起，把「选模型」从比价问题变成了**输入结构问题**：同样 1M Token 的请求，一个全部新鲜的 300K 输入和一个稳定前缀 + 30K 变化的输入，账单可以差一个数量级。详见 [09](09-kv-cache.md) 与 [10](10-inference-engineering.md)。

## 路由：把选择权写成程序

文章的开发者策略是三级降级：Luna 处理 80% 的格式整理与基础提取 → 失败切 Sol → Sol 也解决不了才调 Astra [F-038](../references/facts.md)。

这个策略的正确性不来自「便宜优先」，而来自一个前提：**错误是可被程序检测的**。格式整理失败会抛异常、基础提取失败会缺字段——有确定失败信号才能自动升级。反过来，如果任务是「写一份有洞察的分析」，没有机器可判的失败信号，三级降级只会把最贵的模型用在最难判对错的地方。

自己动手时，把这个前提写成一句判据：**只有当失败的判据能被代码写出来，路由才值得做。**

## 反模式

- ❌ 拿 `Astra` 当默认模型跑批处理——单价是 Luna 的 80 倍，且长输入还会跳档。
- ❌ 用「上下文够长」替代检索——见 [08](08-inference-two-phases.md) 的容量 vs 能力之别。
- ❌ 引用 Plus 端额度数字（每 5 小时多少条）做容量规划——该口径随档位与策略频繁调整，未找到官方逐字对应，正文一律不引 [V-06](../references/verification.md)。
