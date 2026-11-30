---
type: Example
id: "gemini-api-cli-example-agent-workflows"
title: "示例：三条端到端 Agent 工作流"
category: "tech"
description: "可直接照抄的三条流水线：为落地页生成图+配音+调研并回填、把长会录音转成 SRT 与纪要、用后台 agent 做竞品调研并用 webhook 收结果；每条都标注失败点与验证命令。"
tags: [gemini-api-cli, example, workflow]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "三条工作流分别演示媒体产物、文件上传+转写、后台 agent+webhook；全部以 v0.5.0 的命令与 flag 为准。"
sources:
  - id: S03
    resource: /references/source-inventory.md
    title: README @ v0.5.0
---

# 三条端到端工作流

> 所有示例按 v0.5.0 编写；先在每步加 `--dry-run` 验证，再真正执行。变量中的 Key 不要写进脚本提交。

## 工作流 1：落地页素材（图 + 配音 + 调研）

**目标**：给一个开发者工具做落地页，产出 mascot 图、欢迎语音、竞品调研摘要。

```bash
set -euo pipefail
mkdir -p assets

# 1) 主视觉（先小尺寸验证构图）
gemini-api image "Friendly robot mascot, 16:9, clean left space for headline, no text" \
  --aspect-ratio 16:9 --image-size 512 --out ./assets/mascot-draft.jpg

# 2) 满意后出 2K
MASCOT=$(gemini-api image "Friendly robot mascot, 16:9, clean left space, no text" \
  --aspect-ratio 16:9 --image-size 2K --out ./assets/mascot.jpg)
echo "mascot: $MASCOT"

# 3) 欢迎语音
gemini-api tts "Welcome. Let's build something together." --out ./assets/welcome.wav

# 4) 后台调研，拿 ID
ID=$(gemini-api agent run "Research three competitors for an AI CLI tool and cite sources" \
  --agent deep-research-preview-04-2026 --background --jq '.id')
echo "$ID" > assets/research.id
```

**验证点**：

- `assets/mascot.jpg` 存在且 `size_bytes > 0`（用 `-o json` 时可直接断言）[F-031]。
- `assets/welcome.wav` 是 24 kHz 单声道 WAV [F-025]。
- `assets/research.id` 非空；随后 `gemini-api agent status "$(cat assets/research.id)" --stream=false -o json` 能取到结果 [F-040]。

**常见失败**：忘了 `mkdir -p` 导致 `--out ./assets/` 写入失败；`--aspect-ratio` 写成 `16x9`。

## 工作流 2：会议录音 → SRT + 纪要

**目标**：把一段 40 分钟的会议录音转成字幕，再让模型提炼行动项。

```bash
# 1) 大文件先上传（40 分钟音频通常超过 14 MB）
URI=$(gemini-api files upload meeting.m4a --wait -o json --jq '.name')
echo "file: $URI"

# 2) 转字幕
gemini-api transcribe -i "$URI" --format srt --out ./meeting.srt

# 3) 提行动项（注意需要本地文件或重新上传，analyze 也收 files/<id>）
gemini-api analyze -i "$URI" "List action items with owners and due dates" > actions.md
```

**验证点**：

- `meeting.srt` 含时间码；`--format srt` 会忽略 `--no-timestamps` [F-027]。
- `files` 上传结果 48 小时后失效，别把 `files/<id>` 存进长期数据库 [F-038]。

**常见失败**：直接把 YouTube 链接丢给 `transcribe`——它只收本地路径或 `files/<id>` [F-036]；正确做法是先取回音频。

## 工作流 3：后台调研 + Webhook 收结果

**目标**：提交一个深度调研任务，不轮询，等回调。

```bash
# 1) 建 webhook（只订阅需要的事件）
gemini-api webhooks create \
  --uri "https://example.com/gemini/callback" \
  --subscribed-events interaction.completed interaction.failed

# 2) 提交后台任务
gemini-api agent run "Compare three battery recycling approaches" \
  --agent deep-research-max-preview-04-2026 --background -o json --jq '.id'

# 3) 回调到达后，用 ID 取全文
#    gemini-api agent status <id> --stream=false -o json --jq '.output_text'
```

**验证点**：

- `webhooks create` 返回 webhook ID 与签名密钥；`ping` 可先自测连通 [S05]。
- 回调里带 interaction ID；用 `agent status` 复核结果，不信任回调正文 [F-040]。

**常见失败**：订阅了 `video.generated` 却拿文本任务去等；事件类型不匹配 [S05]。

## 通用收尾清单

1. 每条命令都先 `--dry-run -o json` 看请求体 [F-017]。
2. 媒体命令统一用 `-o json --jq '.path'` 取路径。
3. agent/video 的句柄落盘，进程重启后能续 [F-039][F-043]。
4. 把 `GEMINI_API_KEY` 放环境变量或钥匙串，不写进脚本 [F-016]。

## 相关概念

- [媒体流水线](../concepts/03-media-pipeline.md)
- [理解与文件](../concepts/04-understand-files.md)
- [托管 Agent 与异步](../concepts/05-agent-async.md)
