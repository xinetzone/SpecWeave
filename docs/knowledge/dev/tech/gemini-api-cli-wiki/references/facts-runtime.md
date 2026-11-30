---
type: Reference
id: "gemini-api-cli-wiki-facts-runtime"
title: "编号事实（续）：F-033～F-053 运行面与声明"
category: "tech"
description: "gemini-api-cli v0.5.0 的后半段事实：analyze/transcribe/files 的输入边界、20 MB 与 48h、agent 与 video 的异步句柄、5 种输出与 4 个退出码、自托管拓扑与 7 个工具，以及公众号短讯的待核验声明。"
tags: [gemini-api-cli, facts, okf]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "F-033～F-053 共 21 条：理解与文件 6 条、异步 5 条、机器接口 5 条、自托管 3 条、短讯声明 2 条。"
sources:
  - id: S09
    resource: /references/source-inventory.md
    title: 信源登记
---

# 编号事实（续）

> 接续 [事实清单（F-001～F-032）](facts.md)。编号连续，引用时按 F-xxx 直接检索。

## E. 理解、文件与异步

| 编号 | 事实 | 信源 |
|---|---|---|
| F-033 | `analyze --input` 可重复，接受本地路径、`files/<id>` 与 YouTube URL；支持 `--system`、`--stdin`、`--mime-type` | S09 |
| F-034 | `analyze` 默认不把请求存储到服务端 | S09 |
| F-035 | `transcribe` 只接受音频或视频类输入，拒绝其他类型并提示改用 `analyze` | S09 |
| F-036 | `transcribe` 的输入为本地路径或 `files/<id>`，不接受 YouTube URL | S09 |
| F-037 | 单次内联请求预算为 20 MB（含 base64），约合 14 MB 媒体；超出时提示改用 `files upload` | S09 |
| F-038 | Files API 保留期 48 小时；单文件上限 2 GB（PDF 50 MB），单项目 20 GB | S15、S09 |
| F-039 | `agent run --background` 立即返回 interaction ID，随后用 `agent status` 查询 | S05 |
| F-040 | `agent status` 的 `--stream` 默认 false；`--stream` 会从起点重放事件 | S05 |
| F-041 | `agent run` 可指定托管 agent，例如 `deep-research-preview-04-2026`、`deep-research-max-preview-04-2026`、`antigravity-preview-05-2026` | S05 |
| F-042 | `previous_interaction_id` / `--previous-interaction-id` 用于续接上一轮 interaction | S05 |
| F-043 | `video --async` 返回 operation handle 而不等待终态；`--resume` 对已有 operation 继续轮询 | S05 |

## F. 机器接口

| 编号 | 事实 | 信源 |
|---|---|---|
| F-044 | 输出格式共 5 种：`pretty`、`json`、`yaml`、`table`、`toon` | S05 |
| F-045 | `--usage` 输出 KDL 格式的完整命令树；`--schema` 输出请求体的 JSON Schema（draft 2020-12） | S05、S03 |
| F-046 | `--agent-mode`（或 `GEMINI_CLI_AGENT_MODE=1`）在 stderr 输出结构化 JSON 错误，并把 stdout 默认切到 TOON | S05、S07 |
| F-047 | 退出码：0 成功、1 运行时/API 失败、2 用法/校验错误、3 认证/授权失败 | S06 |
| F-048 | `--jq` 用 gojq 表达式过滤输出；`--raw-output` 把字符串结果按原文输出 | S05、S13 |

## G. 自托管环境

| 编号 | 事实 | 信源 |
|---|---|---|
| F-049 | 自托管环境有两种拓扑：`environments connect` 单 worker；`environments poll` + `environments serve` 控制面/沙箱分离 | S10 |
| F-050 | 文档列出 7 个云端/微虚机 provider：Cloud Run、Cloudflare、Daytona、E2B、Fly.io、Modal、Vercel | S10 |
| F-051 | 每个 self-hosted worker 内置 7 个工具：`execute_bash`、`view_file`/`read_file`、`write_to_file`/`write_file`、`replace_file_content`/`edit_file`、`list_dir`、`grep_search`、`find_by_name`；文件类工具经 `os.Root` 限制在 `--root-dir` 内，`execute_bash` 需要容器/微虚机/虚机隔离 | S10 |

## H. 公众号短讯的待核验声明

| 编号 | 声明（转述） | 信源 |
|---|---|---|
| F-052 | 短讯称「谷歌刚开源了个叫 gemini-api-cli 的小工具」，并称其把 Gemini 全家桶塞进 Claude Code、Codex 等 Agent | S01 |
| F-053 | 短讯称媒体生成「只吐一条本地路径」、后台调研「先给个 ID」、走官方 API Key 按量计费、仍是 beta、不收外部 PR，并称 YouTube 链接可「顺手转成字幕」 | S01 |

## 相关文档

- [信源登记](source-inventory.md)
- [P0 核验报告](verification.md)
- [对抗审查记录](adversarial-review.md)
