---
id: "ai-compute-and-inference-13-coding-agent"
type: Tutorial
title: "Coding Agent 的两张图：Harness 循环与九层上下文"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/ai-compute-and-inference/concepts/13-coding-agent.toml"
status: draft
stale_after: "2027-03-11"
source: "wechat-article"
sources:
    - id: wx-22-coding-agent
    - id: wx-07-claude-code-burger
---

# Coding Agent 的两张图：Harness 循环与九层上下文

Coding Agent 是 Agent 架构里最成熟的一支，因为它有**可自动验证的成败信号**（测试过没过）。文章用两张图把它的机制讲透：一张是**迭代循环**，一张是**上下文装配**。

## 第一张图：Harness 迭代循环

九步闭环 [F-111](../references/facts.md) [F-112](../references/facts.md)：

| # | 步骤 | 做什么 | 值得注意的点 |
|---|---|---|---|
| 1 | 用户请求 | 例如「please fix tests」 | 意图是任务，不是代码 |
| 2 | Prompt Assembly | 系统前缀 + 用户请求 + 记忆 → 打包 | 见第二张图 |
| 3 | LLM Model | 模型接收提示词并思考 | 输出不是代码 |
| 4 | Structured Action | 输出**结构化函数调用**（Function Schema） | 「决定用什么工具」 |
| 5 | Validate | 检查参数与定义是否合法 | 第一道闸 |
| 6 | **Approve（HITL）** | 复杂或危险操作需人工审批；通过继续，不通过打回 | 第二道闸 |
| 7 | Run Tool | 在**沙盒**中执行代码或命令 | 第三道闸 |
| 8 | **Curate** | 对巨大输出裁剪（trim/clip），只留对当前上下文最重要的部分 | 最容易被忽略 |
| 9 | Memory & Context | 精选结果存入记忆（任务、Diff、文件、笔记），压缩成精简上下文 + 近期历史，进入下一轮 | 闭环 |

### 三个最容易被做错的地方

1. **第 6 步 HITL 的位置**。它在 Validate 之后、Run Tool 之前——也就是「参数已被判为合法」但仍可能危险的时候。放在 Validate 之前会淹没在噪声里，放在 Run Tool 之后就没有意义了。
2. **第 8 步 Curate 是上下文治理的核心**。工具返回的东西通常是「原始输出」：几千行日志、整个文件、完整 diff。不裁剪，上下文会被无关信息淹没，模型开始漏关键信息。这与 [12](12-agent-memory.md) 的「在窗口里但没被利用」是同一个病。
3. **第 9 步的「压缩」不是可选项**。它是长任务能持续下去的唯一机制。

## 第二张图：九层上下文，一个汉堡

Claude Code 每次调用模型前，从 **9 个不同来源**组装上下文窗口 [F-113](../references/facts.md)：

| 层 | 来源 | 变化频率 | 能吃到缓存吗 |
|---|---|---|---|
| 1 | 系统提示：定义角色、行为、语气 [F-114](../references/facts.md) | 极低 | ✅ 稳定前缀 |
| 2 | 环境信息：Git 状态、分支、当前日期，经 `getSystemContext()` 注入 [F-115](../references/facts.md) | 每次变 | ❌ 会破坏前缀 |
| 3 | CLAUDE.md：受管 → 用户 → 项目 → 本地四级，纯文本可编辑可入版本控制 [F-116](../references/facts.md) | 低 | ✅ 可控 |
| 4 | 自动记忆：异步预取，LLM 扫描记忆文件头部，按需浮现最多 5 个 [F-117](../references/facts.md) | 中 | 部分 |
| 5 | 路径范围规则：带条件，读文件时按需懒加载 [F-118](../references/facts.md) | 中 | 部分 |
| 6 | 对话历史：多轮持续保留传递 | 高 | 前缀可缓存 |
| 7 | 工具元数据：技能描述、MCP 工具名、延迟加载的工具定义 [F-119](../references/facts.md) | 低 | ✅ |
| 8 | 工具结果：文件内容、命令输出、子代理摘要 | 每次变 | ❌ |
| 9 | 压缩摘要：历史过长时较旧片段被模型生成的摘要替换 [F-120](../references/facts.md) | 高 | — |

### 这张表真正的用法：判「什么该放前面」

把「变化频率」列和第 1、3、7 层的 ✅ 连起来看，得到一个非常具体的结论：

> **缓存友好的装配顺序 ≈ 按变化频率升序。** 稳定的（系统提示、项目指令、工具定义）在前，易变的（环境信息、工具结果）在后。

这与 [10](10-inference-engineering.md) 的「前缀缓存只认开头相同的部分」是同一件事的两面。官方价目表里缓存输入只要未缓存的 **5%** [F-032](../references/facts.md)——所以「把 `date` 写进系统提示开头」这个看似无害的动作，会让整段前缀永久失去缓存资格。

第 2 层是这个原则的反例：环境信息天然每次变。它被设计成单独一层、并且通过函数注入，正是为了让**它在稳定层之后**——顺序本身就是设计。

## 一个真实数字，但要小心读

文章引了一个 CodeBurn 面板：30 天、$316.57、4,378 次调用、**96.1% cache hit**，缓存了 413.8M tokens [F-112](../references/facts.md) 关联。

> ⚠️ 这是**单账号单工作负载的观测数据**，不能当行业基准（V-24）。但它说明一件事：在真实编码工作流里，绝大多数的输入 Token 是**重复的**。这从经验侧印证了 I-2 ——省钱的杠杆在输入结构，不在模型大小。

## 与前后文的接口

- 循环的部件定义 → [11](11-agent-architecture.md)
- 记忆层为什么只浮现 5 个 → [12](12-agent-memory.md)
- 缓存价差与 272K 跳档 → [09](09-kv-cache.md)
- 为什么 Curate 属于「推理工程」而不只是「提示工程」 → [08](08-inference-two-phases.md)

## 反模式

- ❌ 让模型直接输出代码而不走结构化动作——失去可审计性与可换执行器。
- ❌ HITL 放在错误的位置（前置于校验，或后置于执行）。
- ❌ 不裁剪工具输出——上下文被日志淹没。
- ❌ 把时间戳/随机 ID 写进系统提示开头——每轮都在自毁缓存。
