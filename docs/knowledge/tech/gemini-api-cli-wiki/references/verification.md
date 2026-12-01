---
type: Reference
id: "gemini-api-cli-wiki-verification"
title: "P0 核验报告：短讯 12 项声明与 8 项计数断言"
category: "tech"
description: "把公众号短讯的 12 项可核验声明逐条对照 v0.5.0 仓库与代码，给出通过/有条件通过/不通过/不可核验四档结论；另对教程中 8 类数量陈述做独立复核并写明统计口径。"
tags: [gemini-api-cli, verification, fact-check, okf]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "12 项声明中 6 项通过、3 项有条件通过、1 项不通过（YouTube 直接转字幕）、2 项不可在仓库内核验；计数断言 8/8 一致。"
sources:
  - id: S01
    resource: /references/source-inventory.md
    title: 信源登记
---

# P0 核验报告

> 结论分四档：**通过**（P0，可在固定 tag 内逐行复核）、**有条件通过**（P0，但短讯省略了限制条件）、**不通过**（P0，短讯表述与实现不一致）、**不可核验**（P1/P2，超出仓库范围或是主观判断）。

## 1. 短讯声明核验

| # | 短讯声明 | 结论 | 证据 |
|---|---|---|---|
| C1 | 谷歌开源了 `gemini-api-cli` | **通过** | 组织 `google-gemini`，Apache-2.0，公开仓库 [F-001] |
| C2 | 是「刚」开源 | **有条件通过** | 仓库创建于 2026-04-29，距采集时点约 7 个月；`v0.5.0` 发布于 2026-11-20 [F-002][F-004]。「刚」指近期热度，不是仓库年龄 |
| C3 | 用 Go 写的命令行管道 | **通过** | 主语言 Go；单二进制 [F-001][F-008] |
| C4 | 把 Gemini 塞进 Claude Code、Codex 等 Agent | **有条件通过** | README 明列 Codex、Claude Code、Antigravity、OpenClaw、Hermes；前提是宿主 Agent 具备 shell 访问权限 [S03] |
| C5 | 能调图、配音、配乐、生视频 | **通过** | `image`、`tts`、`music`、`video` 四条命令与其默认模型 [F-023][F-024][F-025][F-026] |
| C6 | 能读 PDF | **有条件通过** | `analyze` 接受 PDF；单次内联预算 20 MB，PDF 上传上限 50 MB；更大的文件需先 `files upload` [F-033][F-037][F-038] |
| C7 | YouTube 链接「顺手转成字幕」 | **不通过** | 只有 `analyze` 接受 YouTube URL 且输出的是回答文本；`transcribe` 只接受本地路径或 `files/<id>`，明确拒绝其他输入 [F-033][F-035][F-036] |
| C8 | 媒体生成完「只吐一条本地路径」 | **通过** | 默认 stdout 只打印路径，stderr 打印写入提示；`-o json` 时改为产物信封 [F-029][F-031] |
| C9 | 后台调研「先给个 ID」 | **通过** | `agent run --background` 立即返回 interaction ID，`agent status` 查询 [F-039] |
| C10 | 走官方 API Key、按量计费 | **部分不可核验** | API Key 机制通过 [F-013]；「按量计费」属 Gemini API 定价策略，不在本仓库内，未核验 |
| C11 | 仍是 beta、不收外部 PR | **通过** | README 的 beta/breaking changes 声明；CONTRIBUTING 明确关闭外部 PR [F-006][F-007] |
| C12 | 谷歌砍掉旧版 Gemini CLI、换成 Antigravity；此工具「大家最想装」 | **不可核验** | 产品史与热度判断均超出仓库范围，本束不采信为事实 [S01] |

### C7 的替代做法

短讯把「读 YouTube」与「出字幕」合并成一句话，读者照做会卡住。可行路径是先取回音视频，再转写：

```bash
# 1) 取回音频（第三方工具，需自行确认合规与版权）
yt-dlp -x --audio-format wav -o interview.wav "https://www.youtube.com/watch?v=..."
# 2) 交给 gemini-api 转写为 SRT
gemini-api transcribe --input interview.wav --format srt --out interview.srt
```

> `analyze` 能直接对 YouTube URL 提问（例如「列出三个要点」），但它返回的是自然语言答案，不是带时间码的字幕文件 [F-033]。

## 2. 计数断言复核

| 断言 | 值 | 复核方式（独立于写作时的人工清点） | 结果 |
|---|---|---|---|
| 面向用户的顶层命令 | 20 | 解析 `internal/usage/schema.go` 根节点 `children`：22 项，减去 Cobra 内置 `help`、`completion` | 一致 |
| 命令组 | 9 | 根节点下带 `children` 的产品分组：agent/auth/credentials/environments/files/models/triggers/voices/webhooks | 一致 |
| 默认模型 | 6 | 逐条读取 schema 中各命令 `model` flag 的 `default=`，并与 `porcelain.go` 常量对照 | 一致 |
| `agent` 子命令 | 8 | schema `agent.children`：run/cancel/create/delete/delete-interaction/get/list/status | 一致 |
| `files` 子命令 | 6 | schema 5 项 + 手写 `files upload`（`files_upload.go`） | 一致 |
| `environments` 直属子命令 | 8 | schema 5 项 + 手写 `connect`/`poll`/`serve`（`environments_runtime.go`） | 一致 |
| 自托管 provider | 7 | `docs/self-hosted/providers/` 目录枚举 | 一致 |
| 内置运行时工具 | 7 | `docs/self-hosted/README.md` 工具表逐行计数 | 一致 |
| 输出格式 | 5 | schema 全局 `--output-format` 的 options 文本 | 一致 |
| 退出码 | 4 | `clierrors.go` 常量 `ExitOK/ExitRuntime/ExitUsage/ExitAuth` | 一致 |

> 口径说明：`environments files` 的 3 个子命令（list/upload/download）单列，未计入「直属 8 项」；`completion` 的 4 个 shell 子命令属 Cobra 内置，未计入产品命令。

## 3. 版本漂移核验（S03 vs S04）

| 项 | v0.5.0（tag） | main（2026-11-27） | 影响 |
|---|---|---|---|
| `install-skill` 命令 | **不存在**（`schema.go` 无此节点；源码无实现） | README 新增该命令及 `--agent`/`--global`/`--dry-run` 说明 | 按 main README 操作会得到 `unknown command` |
| README 行数 | 19,803 字符 | 20,421 字符 | 差异集中在 install-skill 段落 |

结论：官方 README 不是版本契约。本束所有安装与命令说明以 **v0.5.0** 为准，并在 [安装与认证](../concepts/01-install-auth.md) 中显式标注该差异 [F-050]。

## 相关文档

- [编号事实清单](facts.md)
- [信源登记](source-inventory.md)
- [对抗审查记录](adversarial-review.md)
