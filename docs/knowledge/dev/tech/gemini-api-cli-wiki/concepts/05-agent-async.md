---
type: Concept
id: "gemini-api-cli-05-agent-async"
title: "托管 Agent 与异步：ID 为纽带的长任务"
category: "tech"
description: "agent run 的两种形态（前台流式/后台句柄）、interaction ID 的续接与查询、托管 agent 与普通模型的区别、video 的 async/resume，以及 triggers/webhooks 如何把长任务接成自动流水线。"
tags: [gemini-api-cli, agent, async, interaction-id]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "长任务统一用 ID 交接：agent run --background 返回 interaction ID，agent status 查询，previous-interaction-id 续接；triggers 定时、webhooks 回调。"
sources:
  - id: S05
    resource: /references/source-inventory.md
    title: 命令树 @ v0.5.0
---

# 托管 Agent 与异步

## 1. 两种运行形态

```bash
# 前台：流式输出，适合短回答
gemini-api agent run "Summarize this changelog" -m gemini-4-hydrogen

# 后台：立刻返回 ID，适合深度调研
INTERACTION_ID=$(gemini-api agent run "Research battery recycling and cite sources" \
  --agent deep-research-preview-04-2026 --background --jq '.id')
echo "$INTERACTION_ID"
```

- `agent run` 的 `--stream` 默认 true；`--stream=false` 返回单个完整 interaction [F-028]。
- `--background` 立即返回 interaction ID，不再占用前台流 [F-039]。
- 可选托管 agent 例如 `deep-research-preview-04-2026`、`deep-research-max-preview-04-2026`、`antigravity-preview-05-2026` [F-041]。

## 2. 用 ID 做的四件事

| 操作 | 命令 | 说明 |
|---|---|---|
| 查状态/取结果 | `agent status <id>` | 默认返回状态对象；`--stream` 重放事件 [F-040] |
| 取消 | `agent cancel <id>` | 终止进行中的 interaction |
| 续接多轮 | `agent run ... --previous-interaction-id <id>` | 把上一轮作为上下文 [F-042] |
| 删除 | `agent delete-interaction <id>` | 清理服务端 interaction |

```bash
gemini-api agent status "$INTERACTION_ID" --stream=false -o json --jq '.output_text'
```

> 注意：`agent status` 的 `--stream` 默认是 **false**，与 `agent run`/`generate` 的默认 true 相反 [F-040][F-028]。写脚本时显式写出 `--stream=false` 最稳。

## 3. 托管 agent 与普通模型的区别

| 维度 | `generate` | `agent run` |
|---|---|---|
| 执行体 | 单个模型 | 模型或托管 agent |
| 长任务 | 只能前台等 | `--background` 拿 ID |
| 工具/环境 | 由请求体决定 | 可绑定 environment、credentials、triggers |
| 典型用途 | 写文案、改图提示词 | 深度调研、跨步骤任务 |

托管 agent 还可以配套三类管理命令 [F-021]：

- `agent create/list/get/delete`：定义与复用 agent。
- `credentials`：给 agent 注入 bearer token、OAuth2 或环境变量，避免把密钥写进 prompt。
- `environments`：指定 agent 在哪个沙箱里执行工具（见 [07 自托管与安全](07-self-hosted-security.md)）。

## 4. 视频的异步姿势

```bash
# 提交后拿 operation handle
HANDLE=$(gemini-api video "A slow dolly through a greenhouse" --async -o json --jq '.id')
# 稍后继续轮询
gemini-api video --resume "$HANDLE" --out ./assets/greenhouse.mp4
```

`--async` 返回 handle 而不等待终态；`--resume` 对已有 operation 继续轮询；`--poll-interval` 与 `--poll-timeout` 控制节奏与总时限 [F-026][F-043]。

## 5. 把长任务接成流水线

| 机制 | 命令组 | 适用 |
|---|---|---|
| 定时触发 | `triggers` | 每天/每周固定时间跑同一个 agent |
| 事件回调 | `webhooks`（7 个子命令） | interaction 完成、视频生成完成、batch 成功/失败时通知你的服务 |
| 环境隔离 | `environments` | 让 agent 在指定沙箱里读写文件、执行命令 |

`webhooks` 支持的事件包括 `interaction.completed`、`interaction.failed`、`video.generated`、`batch.succeeded` 等；`rotate-signing-secret` 用于轮换签名密钥 [S05]。

## 6. 设计长任务的三个习惯

1. **先落 ID，再落结果**：把 interaction ID 写进日志或状态文件，进程崩了还能续。
2. **超时与重试分层**：HTTP 层用 `--timeout`，轮询层用 `--poll-timeout`，不要把两者混成一个总超时。
3. **结果用 `-o json` 取字段**：`--jq '.output_text'` 比解析人类可读输出稳。

## 相关概念

- [命令地图](02-command-map.md)
- [机器接口](06-machine-interface.md)
- [自托管与安全](07-self-hosted-security.md)
