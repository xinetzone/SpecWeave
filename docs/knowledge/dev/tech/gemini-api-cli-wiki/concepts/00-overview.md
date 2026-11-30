---
type: Concept
id: "gemini-api-cli-00-overview"
title: "总览：它是什么、不是什么、三层职责"
category: "tech"
description: "gemini-api-cli 的定位：一个无状态的 Gemini 能力外设，把模型、媒体与托管 agent 压成 shell 命令；宿主 Agent 保留规划权，CLI 只负责执行并把结果写成路径或 ID。"
tags: [gemini-api-cli, overview, agent-integration]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "三层职责：宿主 Agent 规划、gemini-api 执行、Gemini API 提供模型与托管 agent；判断标准是宿主能否在不读外部文档的情况下完成调用。"
sources:
  - id: S03
    resource: /references/source-inventory.md
    title: README @ v0.5.0
---

# 总览：一个「能力外设」

## 1. 一句话定位

`gemini-api` 是 Google 官方开源的**单二进制 CLI**：给它一条命令和一个 API Key，它调用 Gemini 模型完成生成、分析、转写，或把长任务交给托管 agent，然后把**文件路径**或**interaction ID** 交还给调用者 [F-001][F-008][F-039]。

它不替你规划任务，也不保存对话状态。README 的原话是「Your agent plans the work. Gemini provides models and managed agents.」——规划权留在宿主 Agent，CLI 只做执行与交付 [S03]。

## 2. 三层职责

| 层 | 角色 | 拿到的输入 | 交出的输出 |
|---|---|---|---|
| 规划层 | 你正在用的 Agent（Codex、Claude Code、OpenClaw、脚本） | 用户目标 | 决定调用哪条命令、传什么参数 |
| 执行层 | `gemini-api` 二进制 | 命令 + flag + API Key | 本地文件路径、interaction ID、结构化 JSON |
| 能力层 | Gemini API | 请求体 | 文本、图片、音频、视频、托管 agent 结果 |

三层之间只通过 shell 与文件系统耦合。宿主不需要 SDK、不需要常驻进程、不需要理解 Gemini 的请求格式 [S03]。

## 3. 它不是什么

- **不是 IDE，也不是代码补全插件**：没有编辑器集成，靠 shell 调用 [S03]。
- **不是聊天工作台**：没有会话历史；续接要靠 `previous_interaction_id` 自己传 [F-042]。
- **不是 Antigravity 的替代品**：短讯把它写成「Antigravity 的替代」，但仓库里没有任何与 Antigravity 生命周期相关的代码；它只是可以被 Antigravity 调用的工具 [S01][S03]。
- **不是免费额度通道**：走官方 API Key，计费发生在 Gemini API 侧 [F-013]。

## 4. 判断「该不该用」的三个问题

1. **你的宿主能执行 shell 吗？** 不能就只能用 SDK，CLI 无意义 [S03]。
2. **你要的是产物还是对话？** 要文件（图/音/视频/字幕）→ 直接受益；要长对话 → 需要自己管 interaction ID [F-029][F-042]。
3. **你能接受 beta 的版本波动吗？** 能，就固定 release；不能，就别把它放进关键路径 [F-006]。

## 5. 本教程的学习路径

| 你的目标 | 读这篇 | 预计 |
|---|---|---|
| 先跑通一条命令 | [01 安装与认证](01-install-auth.md) | 10 分钟 |
| 知道有哪些命令、默认用什么模型 | [02 命令地图](02-command-map.md) | 15 分钟 |
| 做图/配音/配乐/视频 | [03 媒体流水线](03-media-pipeline.md) | 20 分钟 |
| 读 PDF、转写、处理大文件 | [04 理解与文件](04-understand-files.md) | 15 分钟 |
| 把长任务丢到后台 | [05 托管 Agent 与异步](05-agent-async.md) | 15 分钟 |
| 让 Agent 自己发现用法 | [06 机器接口](06-machine-interface.md) | 15 分钟 |
| 在自有算力上跑工具调用 | [07 自托管与安全](07-self-hosted-security.md) | 25 分钟 |
| 判断边界、避免踩坑 | [08 边界与模式](08-boundaries-pattern.md) | 15 分钟 |

## 相关概念

- [安装与认证](01-install-auth.md)
- [命令地图](02-command-map.md)
- [边界与模式](08-boundaries-pattern.md)
