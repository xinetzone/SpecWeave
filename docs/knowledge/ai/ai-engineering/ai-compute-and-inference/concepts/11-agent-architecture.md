---
id: "ai-compute-and-inference-11-agent-architecture"
type: Tutorial
title: "Agent 的五个部件与一个循环"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/concepts/11-agent-architecture.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wx-10-agent-arch
    - id: wx-19-what-is-agent
---

# Agent 的五个部件与一个循环

## 一句话骨架

文章把 Agent 理解成一个 While 循环：用 LLM 选一个动作、执行、评估结果，重复直到任务完成 [F-102](../references/facts.md)。循环里挂五个部件 [F-103](../references/facts.md)：

```
        ┌──────────── Guardrails（三道校验）────────────┐
        │                                              │
  Memory ──→ Brain(LLM) ──→ Tools ──→ Observe ──→ 再感知
    ↑            │                          │
    └────────────┴──────────────────────────┘
```

| 部件 | 角色 | 关键细节 |
|---|---|---|
| **Brain** | LLM 做决策，不只是输出文本 | 规划用 CoT / ToT / Reflexion 把模糊任务拆成可执行步骤 [F-104](../references/facts.md) |
| **Memory** | 短期（上下文窗口）+ 长期（外部存储） | 见 [12](12-agent-memory.md) |
| **Tools** | Agent 的手脚：搜索、代码执行、API、文件（MCP） | 流程：LLM 输出 `{name, args}` → dispatch → observation [F-105](../references/facts.md) |
| **Loop** | Perceive → 规划 → Act → Observe | 终止：输出 final answer，或触到最大迭代/ token 预算 [F-107](../references/facts.md) |
| **Guardrails** | 每次 action 过三道校验 | validate 合法性 / scope 范围 / budget 预算，不通过直接 reject [F-106](../references/facts.md) |

## 三个「不一样的」细节

### 1. Brain 的输出是结构化动作，不是代码

模型不直接写代码执行，而是输出**结构化的函数调用**（Function Schema），由外层 dispatch 分发执行、把结果作为 observation 回传 [F-105](../references/facts.md)。

这个设计的价值不只是「安全」。它把「模型要做什么」和「怎么做」解耦了——同一份意图可以换执行器（本地、沙盒、远程），而模型不需要知道执行细节。**这也是 multi-agent 与工具生态能成立的前提**。

### 2. 终止条件不在模型里，在外层

循环的终止由两件事强制：输出最终答案，或触到**最大迭代次数与 token 预算** [F-107](../references/facts.md)。

> 这条看似平淡，实则是 Agent 可靠性的第一道防线。模型没有内在的「该停了」的时钟；指望它自觉收敛，等于把超时与账单交给概率。

### 3. Guardrails 是三次拒绝权，不是一句话提醒

每次 action 要过 validate（合法性）、scope（范围）、budget（预算）三道校验，不通过**直接 reject** [F-106](../references/facts.md)。配套手段包括沙箱隔离、人工审核、输出校验、权限控制。

**用提示词写「不要删除生产数据」不构成 Guardrails。** 这是 [knowledge-map](../references/knowledge-map.md) I-4 的核心：越权是外部约束问题，不是模型的自觉问题。

## 从「有记忆」到「会记事」

文章的工程化定义里，Agent 的五个特征包含「有记忆」[F-132](../references/facts.md)。但在架构层，「有记忆」至少拆成两件事：

- **能读**：相关历史在需要时被检索进上下文（否则等于不存在，见 [12](12-agent-memory.md)）。
- **能写**：任务结束后把值得保留的信息写回存储。

大部分「Agent 记不住」的问题出在「能写不能读」——写了很多，但没有检索策略，导致上下文里从来没有它。

## 五种类型、三种形态：别当进阶阶梯

文章列了五种类型（学习型、简单反射型、基于模型的反射型、基于目标的、基于效用的）[F-133](../references/facts.md) 与三种形态（单智能体、多智能体、人机协作）[F-134](../references/facts.md)。

**读法提醒**：这五种不是「五代产品」，而是**五种设计取舍**。一个生产级 Agent 通常同时具备反射层（快速规则）、模型层（状态预测）与效用层（多目标权衡）。把它们当升级路径去「一路做到效用型」，会得到一个什么都想管、什么都不精的系统。

多智能体同理：它不是「更强的单智能体」，而是**把协作成本换成了并行度**。只有当子任务真正独立、且能被清晰验证时，多智能体才划算——这与 [13](13-coding-agent.md) 里「把任务切成互不依赖的子图」是同一件事。

## 一个可直接抄的最小实现清单

按上面的部件顺序写，缺一项就会在某个环节出问题：

1. 循环体与最大迭代次数（缺 → 无限循环 / 账单失控）。
2. 结构化动作 schema + dispatch（缺 → 模型直接生成代码，不可审计）。
3. 三道校验的函数（缺 → 越权、读敏感文件、花光预算）。
4. 危险动作的审批卡点（缺 → 不可逆误操作）。
5. 工具输出裁剪（缺 → 上下文被日志淹没，见 [13](13-coding-agent.md) 的 Curate）。
6. 记忆的检索触发条件与条数上限（缺 → 记忆形同虚设）。

## 反模式

- ❌ 用提示词代替权限控制。
- ❌ 不设最大迭代次数，靠模型自觉停。
- ❌ 把工具返回的原始日志整段塞回上下文。
- ❌ 多智能体用在强耦合任务上——协作开销大于并行收益。
