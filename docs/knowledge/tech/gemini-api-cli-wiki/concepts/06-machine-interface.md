---
type: Concept
id: "gemini-api-cli-06-machine-interface"
title: "机器接口：让 Agent 不读文档也能用"
category: "tech"
description: "gemini-api 的自描述层：--usage 的 KDL 命令树、--schema 的 JSON Schema、--dry-run 的离线预演、--agent-mode 的结构化错误、5 种输出格式与 4 个退出码；以及这些机制如何替代「把 README 塞进上下文」。"
tags: [gemini-api-cli, machine-interface, agent-mode, exit-codes]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "四个自描述开关（--help/--usage/--schema/--dry-run）+ 一个机器模式（--agent-mode）+ 5 种输出 + 4 个退出码，构成 Agent 可发现的接口。"
sources:
  - id: S05
    resource: /references/source-inventory.md
    title: 命令树 @ v0.5.0
---

# 机器接口

## 1. 两种读者，两套默认

| 读者 | 默认行为 | 何时切换 |
|---|---|---|
| 人类 | `pretty` 输出、彩色、表格 | 默认即是 |
| Agent/脚本 | `--agent-mode` 或 `-o json` | 显式开启 |

输出格式共 5 种：`pretty`、`json`、`yaml`、`table`、`toon` [F-044]。`--agent-mode` 会把 stdout 默认切到 TOON，并把错误改成 stderr 上的结构化 JSON [F-046]。

## 2. 四个自描述开关

| 想知道什么 | 运行 | 返回 |
|---|---|---|
| 有哪些命令和 flag | `gemini-api --help` | 人读帮助 |
| 完整命令树、默认值、环境变量 | `gemini-api --usage` | KDL 文本 [F-045] |
| 请求体的精确结构 | `gemini-api image --schema` | JSON Schema draft 2020-12 [F-045] |
| 这次调用会发什么 | `gemini-api image "..." --dry-run` | 打码后的 HTTP 请求，不联网不读钥匙串 [F-017] |

这四者合起来，Agent 不需要把 README 塞进上下文，也不需要猜参数——它可以按需查询、按需预演 [S03]。

## 3. 结构化错误与退出码

退出码 4 个 [F-047]：

| 码 | 含义 | 脚本处理 |
|---|---|---|
| 0 | 成功 | 继续 |
| 1 | 运行时/API 失败 | 读 stderr 的 JSON，按 `reason` 分支 |
| 2 | 用法/校验错误 | 查 `--usage` 修正参数 |
| 3 | 认证/授权失败 | 跑 `whoami`，检查 Key 来源 |

`--agent-mode` 下，stderr 是一条 JSON（含错误类型、退出码、消息），stdout 只留结果。这样 Agent 可以用退出码做粗分流、用 JSON 做细处理 [F-046]。

## 4. 流式与非流式

| 命令 | `--stream` 默认 | 拿完整 JSON 的写法 |
|---|---|---|
| `generate` | true | `--stream=false -o json` [F-028] |
| `agent run` | true | `--stream=false -o json`；`--background` 直接返回 ID [F-039] |
| `agent status` | **false** | 默认已是状态对象；要事件流才加 `--stream` [F-040] |

> 这是最容易写错的一处：三个命令的默认值不一致。脚本里一律显式写 `--stream=false`。

## 5. 字段过滤

```bash
gemini-api agent list --jq '.agents[].id'
gemini-api image "..." -o json --jq '.path'
gemini-api generate "..." --stream=false -o json --jq '.output_text'
```

- `--jq` 使用 gojq 表达式；`--raw-output`（默认开）把字符串结果按原文输出，不加 JSON 引号 [F-048]。
- 过滤在 CLI 侧完成，宿主拿到的是最终值，不用再解析整包 JSON。

## 6. 给宿主的最小集成模板

```text
1. 先 gemini-api --usage 取命令树，缓存到本地。
2. 构造请求体前，gemini-api <cmd> --schema 取 JSON Schema。
3. 发送前，gemini-api <cmd> ... --dry-run -o json 校验。
4. 执行时统一加 --agent-mode -o json，按退出码分流。
5. 媒体命令捕获 .path；agent 命令捕获 .id。
```

## 相关概念

- [安装与认证](01-install-auth.md)
- [托管 Agent 与异步](05-agent-async.md)
- [边界与模式](08-boundaries-pattern.md)
