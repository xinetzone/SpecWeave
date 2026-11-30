---
type: Concept
id: "gemini-api-cli-02-command-map"
title: "命令地图：20 个顶层命令、9 个组、6 个默认模型"
category: "tech"
description: "按「创建/理解/管理/进阶/工具」五类拆解 v0.5.0 的 20 个顶层命令，给出 9 个命令组的子命令清单、6 个默认模型与选型表，以及用 models 命令刷新模型名的办法。"
tags: [gemini-api-cli, command-map, models]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "20 个顶层命令、9 个命令组、6 个默认模型；给出按任务选命令的对照表与模型过期后的刷新方式。"
sources:
  - id: S05
    resource: /references/source-inventory.md
    title: 命令树 @ v0.5.0
---

# 命令地图

> 数量口径：20 个**面向用户**的顶层命令，不含 Cobra 内置的 `help` 与 `completion`；9 个命令组；6 个默认模型。全部按 v0.5.0 的命令树复核 [F-020][F-021][F-023]。

## 1. 顶层命令总表

| 分类 | 命令 | 一句话 |
|---|---|---|
| Create | `generate` | 文本与多模态生成（默认 `gemini-4-hydrogen`） |
| Create | `image` | 生成或编辑图片（默认 `gemini-nano-banana-2.1`） |
| Create | `tts` | 文本转语音（默认 `gemini-3.8-flash-tts`，音色 `Kore`） |
| Create | `music` | 音乐生成（默认 `lyria-3.5`） |
| Create | `video` | 对话式视频生成与编辑（默认 `gemini-omni-1.2-flash`） |
| Understand | `analyze` | 对图片/音频/视频/PDF/CSV/文本/YouTube URL 提问 |
| Understand | `transcribe` | 音视频转文字或字幕（默认 `gemini-3.5-transcribe`） |
| Manage | `agent` | 运行模型或托管 agent，管理 agent 定义 |
| Manage | `files` | 上传、列出、检查、注册、删除文件（48h） |
| Manage | `models` | 离线模型目录；`list`/`get` 查在线模型 |
| Manage | `voices` | 设计、复刻、列出、删除音色 |
| Manage | `configure` | 写认证、全局参数与偏好 |
| Manage | `auth` | `login` / `whoami` / `logout` |
| Manage | `whoami` | 查看当前认证与配置来源 |
| Advanced | `environments` | 沙箱环境与自托管 worker |
| Advanced | `credentials` | 托管 agent 的服务器端凭据 |
| Advanced | `webhooks` | Webhook 端点与签名密钥 |
| Advanced | `triggers` | 定时触发托管 agent |
| Utility | `explore` | 交互式命令浏览器 |
| Utility | `version` | 打印版本 |

## 2. 九个命令组

| 组 | 子命令数 | 子命令 |
|---|---|---|
| `agent` | 8 | run、status、cancel、delete-interaction、create、list、get、delete |
| `auth` | 3 | login、logout、whoami |
| `credentials` | 5 | create、list、get、update、delete |
| `environments` | 8 | create、list、get、delete、files、connect、poll、serve |
| `environments files` | 3 | list、upload、download |
| `files` | 6 | upload、list、get、generated-files-list、register、delete |
| `models` | 2 | list、get |
| `triggers` | 6 | list、get、update、run、list-executions、delete |
| `voices` | 4 | create、list、get、delete |
| `webhooks` | 7 | create、list、get、update、ping、rotate-signing-secret、delete |

[F-021]

## 3. 按任务选命令

| 你要做的事 | 用哪条 | 关键 flag |
|---|---|---|
| 写一段文字 | `generate` | `-m`、`--system`、`--stream=false` |
| 生成一张图 | `image` | `--aspect-ratio`、`--image-size`、`--out` |
| 给图加元素 | `image` + `-i` 或 `--previous-interaction-id` | `-i`、`--out` |
| 配音（单人或双人） | `tts` | `--voice`、`--multi-speaker`、`--style` |
| 生成背景音乐 | `music` | `--out` |
| 生成/编辑视频 | `video` | `--resolution`、`--async`、`--out` |
| 读 PDF 并回答 | `analyze` | `-i`、`--system` |
| 把会议录音转 SRT | `transcribe` | `--format srt`、`--out` |
| 上传大文件复用 | `files upload --wait` | `--wait`、`-o json --jq '.name'` |
| 委派深度调研 | `agent run --background` | `--agent`、`--background`、`--jq '.id'` |
| 查有哪些模型 | `models` / `models list --all` | `--all` |
| 查当前 Key 来源 | `whoami` | — |

## 4. 六个默认模型与刷新方式

| 命令 | v0.5.0 默认值 |
|---|---|
| `generate` / `agent run` / `analyze` | `gemini-4-hydrogen` |
| `image` | `gemini-nano-banana-2.1` |
| `tts` | `gemini-3.8-flash-tts` |
| `music` | `lyria-3.5` |
| `video` | `gemini-omni-1.2-flash` |
| `transcribe` | `gemini-3.5-transcribe` |

[F-023]

模型名会随发布变化。两条刷新路径：

```bash
gemini-api models               # 离线目录，按能力分组，不需要 Key
gemini-api models list --all    # 在线查询当前 Key 可用的全部模型
gemini-api models get gemini-4-hydrogen  # 看单个模型的版本、token 上限、支持的方法
```

## 5. 两个容易混淆的点

- **`models` 不带子命令**时读的是**离线**目录；`models list` 才联网查账号可用模型。两者不是同一份数据 [S05]。
- **`agent run` 与 `generate` 不同**：前者可指定托管 agent（如 `deep-research-preview-04-2026`），后者走普通模型；`agent run` 支持 `--background`，`generate` 不支持 [F-039][F-041]。

## 相关概念

- [媒体流水线](03-media-pipeline.md)
- [托管 Agent 与异步](05-agent-async.md)
- [机器接口](06-machine-interface.md)
