---
okf_version: "0.2"
type: Concept
id: "trae-agent-team-wiki-02-team-anatomy"
title: "02 · 三层构成：入口、执行者、编排各管什么"
category: "tech"
description: "把团队助理、职能子 Agent、Agent Flow 三层拆开，并把第三层与官方 Subagent 文档的上下文隔离、按描述委派、frontmatter 字段对齐——这是本包唯一有 A 级文档支撑的机制部分。"
tags: ["trae", "agent-team", "架构", "subagent", "okf"]
status: "draft"
stale_after: "2027-03-13"
date: "2026-12-14"
last_verified: "2026-12-14"
security_level: "public"
knowledge_type: "conceptual"
author: "SpecWeave Agent（七概念 R→I→E→V）"
sources: "S01, S06, S07, S08"
summary: "团队助理负责收敛交互，职能子 Agent 负责分工执行，Agent Flow 负责顺序与卡点。后两层的机制可与官方 Subagent 文档对上：独立上下文、按 description 自动委派、frontmatter 可配工具白名单；Flow 层则只有公告表述，无官方专页。"
---

# 02 · 三层构成

> [01 上手顺序](01-getting-started.md) ｜ 回到[知识包首页](../index.md) ｜ 下一篇：[03 组队与角色配置](03-teaming-and-roles.md)

## 一张表看完三层

| 层 | 官方定义 | 它解决什么 | 事实 |
|---|---|---|---|
| 团队助理 Agent | 「统一交互入口，帮你搭建团队、协调不同角色」 | 把多角色交互收敛成一个对话框 | F-012、F-013 |
| 职能子 Agent | 「按需承担产品策划、交互设计、研发、测试等工作」，可「指定真人带教」 | 把工作切成有边界的执行单元 | F-014 |
| Agent Flow | 「将多个 Agent 的执行步骤串联成可复用的工作流」，可配「触发规则和确认节点」，在云端运行 | 把顺序、卡点与复用从人脑挪进配置 | F-015 |

三层的**依赖方向是单向的**：Flow 编排子 Agent，子 Agent 向入口汇报；反过来不成立。本束把它读成「入口 → 执行者 → 编排」（[知识地图](../references/knowledge-map.md) I-1）。

## 第二层的机制有官方文档兜底

公告没有解释子 Agent 怎么被调度，但官方文档给出了机制，这几条是本包**唯一 A 级支撑**的部分：

| 机制 | 官方表述 | 事实 |
|---|---|---|
| 上下文隔离 | 子智能体「拥有独立的上下文窗口」，其「中间推理和执行过程不会污染 Agent 的对话历史」 | F-031、S06 |
| 按描述委派 | Agent 把用户意图与各 Subagent 的 `description` 匹配，匹配度高时自动委派，执行完把结果返回给 Agent 汇总 | F-032、S06 |
| 配置面 | frontmatter 可配 `name`、`description`、`model`、`tools`、`disallowedTools`、`mcpServers`；`disallowedTools` 优先级高于 `tools` | F-033、S06 |
| 目录与覆盖 | 用户级 `%userprofile%/.trae-cn/agents/{my_agent}.md`；项目级 `{project_folder}/.trae/agents/{my_agent}.md`，项目级覆盖同名用户级 | F-034、S06 |
| 自定义智能体 | 可配置提示词、MCP Server 与内置工具；开启「可被其他智能体调用」后才可被子智能体调用，必配英文标识名与「何时调用」 | F-035、S07 |
| 调用限制（抓取时） | 「目前，仅内置智能体 Agent 可调用自定义智能体」 | F-036、S07 |
| Skill 加载 | 以 `SKILL.md` 定义，先扫简要描述，判断相关后才加载详细内容 | F-037、S08 |

**由此可推出的设计含义**：分工的收益主要来自「上下文隔离」，而不是「多几个专家提示词」。若所有角色共享同一上下文，跨角色审查会与开发同源同错（[知识地图](../references/knowledge-map.md) I-2，标注为 `[官方文档支撑]`）。

> 注意：F-036 是抓取时点的文档表述，属于会变化的限制条件，别当永久结论。

## 第三层只有公告级证据

Agent Flow 的三项能力——串步骤、配触发规则与确认节点、云端持续运行——都只见于官方文章（F-015）与活动帖（F-041），官方文档索引没有对应专页（F-055），更新日志也未收录（F-054）。[P0 核验](../references/verification.md) 对「云端运行」判为**单源**（A5）。

因此第三层只能当「方向」用：知道它想解决流程复用，但**不要假设它的配置语法与你的想象一致**。实际能力边界见 [04 Agent Flow](04-agent-flow.md) 与 [06 边界](06-boundaries.md)。

## 三层对应的读者动作

| 你关注 | 该动哪一层 | 在哪一篇 |
|---|---|---|
| 交互太碎、上下文串味 | 入口层：统一入口 + 卡片确认 | [05 交互](05-interaction-and-entry.md) |
| 角色边界不清、审查同源 | 执行层：按「上下文是否需要隔离」切角色 | [03 组队与角色配置](03-teaming-and-roles.md) |
| 重复工作每次重讲一遍 | 编排层：把步骤与卡点外化成 Flow | [04 Agent Flow](04-agent-flow.md) |

## 相关文档

- [03 组队与角色配置](03-teaming-and-roles.md)
- [编号事实清单](../references/facts.md)
- [信源登记](../references/source-manifest.md)
