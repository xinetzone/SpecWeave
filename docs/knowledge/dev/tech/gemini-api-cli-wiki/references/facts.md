---
type: Reference
id: "gemini-api-cli-wiki-facts"
title: "编号事实清单：F-001～F-053"
category: "tech"
description: "gemini-api-cli v0.5.0 的前半段编号事实：仓库身份与发布、安装与认证、命令树与默认模型、媒体产物契约（F-001～F-032）。"
tags: [gemini-api-cli, facts, okf]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "F-001～F-032 共 32 条，全部指向 S01～S15；数量类事实（20 个顶层命令、9 个命令组、6 个默认模型）由脚本或源码独立复核。"}
sources:
  - id: S01
    resource: /references/source-inventory.md
    title: 信源登记
---

# 编号事实清单

> 事实只记录「信源里写了什么」，不写「为什么这样设计」。推断与判断一律放到洞察与教程正文。数量类事实的复核方式见 [P0 核验报告](verification.md)。

## A. 仓库身份与发布

| 编号 | 事实 | 信源 |
|---|---|---|
| F-001 | 仓库全名为 `google-gemini/gemini-api-cli`，归属组织 `google-gemini`，主语言 Go，许可证 Apache-2.0 | S02 |
| F-002 | 仓库创建于 2026-04-29T14:54:25Z，默认分支 `main` | S02 |
| F-003 | 仓库描述原文为 `An (experimental) CLI for the Gemini API` | S02 |
| F-004 | 最新 release 为 `v0.5.0`，发布于 2026-11-20T00:49:52Z；tag 指向 commit `6f2da79f0590acb39f3414ed8502f49859d75e4a`（提交时间 2026-11-19T15:42:24-08:00，消息 `chore(cli): bump CLI version to v0.5.0`） | S12 |
| F-005 | 2026-11-27 16:30 +08 的读数：4,018 stars、292 forks、52 个 open issues、19 watchers | S02 |
| F-006 | README 声明 `gemini-api` 处于 beta，版本之间可能发生 breaking changes，建议在 CI 与自动化中固定到具体 release | S03 |
| F-007 | 仓库不接受外部 pull request，打开的 PR 将被直接关闭；bug 与反馈走 GitHub Issues | S11 |
| F-008 | 产物是单个 Go 二进制，运行于 macOS、Linux、Windows | S03 |
| F-009 | `scripts/install.sh` 默认安装到 `/usr/local/bin`，无写权限时改用 `$HOME/.local/bin`，可用 `GEMINI_VERSION` 指定版本 | S14 |
| F-010 | Windows 安装入口为 `scripts/install.ps1` | S03 |
| F-011 | 可用 `go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest` 安装；`main` 分支要求 Go 1.26.10 或更高 | S03、S13 |
| F-012 | Releases 提供 macOS/Linux/Windows 预编译压缩包 | S03 |

## B. 安装、认证与配置

| 编号 | 事实 | 信源 |
|---|---|---|
| F-013 | API Key 通过环境变量 `GEMINI_API_KEY` 提供；请求头为 `x-goog-api-key` | S03、S05 |
| F-014 | 配置文件路径为 `~/.config/gemini-api/config.yaml` | S05、S08 |
| F-015 | 密钥可存入操作系统钥匙串（macOS Keychain、Linux Secret Service、Windows Credential Manager），实现依赖 `github.com/zalando/go-keyring`；可用 `GEMINI_NO_KEYRING` 或 `--no-keyring` 关闭 | S03、S08、S13 |
| F-016 | 凭据解析优先级为 flag > 环境变量 > 钥匙串 > 配置文件；`--dry-run` 不读取钥匙串 | S08 |
| F-017 | `gemini-api configure --api-key` 写入配置；`configure --interactive` 打开交互表单；`whoami` 显示当前认证与配置来源；`auth login` / `auth logout` 管理本地凭据 | S05 |
| F-018 | 全局 `--api-version` 默认值为 `v1beta` | S05 |
| F-019 | 全局 `--timeout`、`--server-url`、`-H/--header`、`--include-headers`、`--debug` 可用 | S05 |

## C. 命令树与默认值

| 编号 | 事实 | 信源 |
|---|---|---|
| F-020 | 面向用户的顶层命令共 20 个（不含 Cobra 内置 `help`、`completion`）：`agent`、`analyze`、`auth`、`configure`、`credentials`、`environments`、`files`、`generate`、`image`、`models`、`music`、`transcribe`、`triggers`、`tts`、`video`、`voices`、`webhooks`、`whoami`、`explore`、`version` | S05 |
| F-021 | 命令组及直属子命令数：`agent` 8、`auth` 3、`credentials` 5、`environments` 8（含 `files` 子组 3）、`files` 6、`models` 2、`triggers` 6、`voices` 4、`webhooks` 7 | S05、S09、S15 |
| F-022 | 顶层命令按 5 个功能组呈现：Create、Understand、Manage、Advanced；`generate`/`image`/`music`/`video` 属 Create，`analyze`/`transcribe` 属 Understand | S05 |
| F-023 | 默认模型：`generate`、`agent run`、`analyze` 为 `gemini-4-hydrogen`；`image` 为 `gemini-nano-banana-2.1`；`tts` 为 `gemini-3.8-flash-tts`；`music` 为 `lyria-3.5`；`video` 为 `gemini-omni-1.2-flash`；`transcribe` 为 `gemini-3.5-transcribe`（共 6 个默认模型） | S05、S09 |
| F-024 | `image` 支持 `--aspect-ratio`（14 个建议值，含 1:1、16:9、9:16、21:9）、`--image-size`（512/1K/2K/4K）、`--output-mime-type`、`--previous-interaction-id`、`--out`、`--raw-response` | S05 |
| F-025 | `tts` 默认音色 `Kore`，输出 24kHz 单声道 WAV；支持 `--voice`、`--voice-prompt`、`--style`、`--multi-speaker`、`--language`、`-f/--file`、`--stdin`、`--out` | S09 |
| F-026 | `video` 支持 `--resolution`（默认 720p）、`--aspect-ratio`（16:9、9:16）、`--async`、`--resume`、`--poll-interval`、`--poll-timeout` | S05 |
| F-027 | `transcribe` 的 `--format` 默认 `md`，可选 `md`、`text`、`json`、`srt`；支持 `--no-speakers`、`--no-timestamps`、`--out` | S09 |
| F-028 | `generate` 与 `agent run` 的 `--stream` 默认 true；`--stream=false` 返回单个完整结果 | S05 |

## D. 媒体产物契约

| 编号 | 事实 | 信源 |
|---|---|---|
| F-029 | `image`/`music`/`video`/`tts` 把产物写入本地文件，stdout 只打印文件路径；stderr 打印 `Wrote <kind> to <path> (N bytes)` | S09 |
| F-030 | `--out` 指向文件或目录；未提供时按 `./gemini-image-{timestamp}-{rand}.{ext}`、`./gemini-music-…`、`./gemini-video-…`、`./gemini-tts-…wav` 命名；`transcribe` 默认 `./transcript-<unix-ms>-<random>.<ext>` | S05、S09 |
| F-031 | `-o json` 时媒体命令返回 JSON 产物信封，字段含 `path`、`kind`、`size_bytes`，并按响应补充 `mime_type` 与 `status` | S09 |
| F-032 | 文件扩展名按响应 MIME 类型推导（如 `image/jpeg`→`.jpg`、`audio/wav`→`.wav`、`video/mp4`→`.mp4`） | S03、S09 |

## 相关文档

- [信源登记](source-inventory.md)
- [P0 核验报告](verification.md)
- [对抗审查记录](adversarial-review.md)
