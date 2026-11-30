---
type: Concept
id: "gemini-api-cli-04-understand-files"
title: "理解与文件：analyze、transcribe、20 MB 与 48 小时"
category: "tech"
description: "读取类命令的边界：analyze 接受什么、transcribe 只吃什么、YouTube URL 的真实归属、单次 20 MB 请求预算的判断线、Files API 的 48 小时保留期与三档容量上限。"
tags: [gemini-api-cli, analyze, transcribe, files-api]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "analyze 收 YouTube 但不产字幕，transcribe 只收本地音视频；20 MB 是请求预算（约 14 MB 媒体），超出先 files upload，48h 后失效。"
sources:
  - id: S09
    resource: /references/source-inventory.md
    title: 媒体命令实现 @ v0.5.0
---

# 理解与文件

## 1. `analyze`：问任何能读的东西

```bash
gemini-api analyze --input product-brief.pdf "What should we build first, and why?" > plan.md
gemini-api analyze -i before.png -i after.png "Summarize the visual design changes"
gemini-api analyze -i "https://www.youtube.com/watch?v=..." "List the three main claims"
```

- `--input`/`-i` 可重复；接受本地路径、`files/<id>`、YouTube URL 三类 [F-033]。
- `--system` 注入分析指令；`--stdin` 把标准输入当文本追加在媒体之后 [F-033]。
- 默认**不把请求存到服务端** [F-034]。
- 输出是自然语言答案，写到 stdout；适合直接重定向成 Markdown。

## 2. `transcribe`：只处理音视频

```bash
gemini-api transcribe -i interview.mp4 --format srt --out interview.srt
gemini-api transcribe -i meeting.wav --format md --no-timestamps --out notes.md
```

- 输入只接受音频或视频类，图片/PDF/文本会被拒绝，并提示改用 `analyze` [F-035]。
- 输入是**本地路径或 `files/<id>`**，不接受 YouTube URL [F-036]。
- `--format` 默认 `md`，可选 `text`、`json`、`srt`；`--no-speakers` 去说话人标签，`--no-timestamps` 去时间码（SRT 忽略）[F-027]。
- 默认输出 `./transcript-<unix-ms>-<random>.<ext>` [F-030]。

### 为什么 YouTube 不能「一条命令出字幕」

短讯的写法会让读者以为 `transcribe` 能直接吃 YouTube 链接。实际分工是：

| 需求 | 可行命令 | 结果 |
|---|---|---|
| 对 YouTube 视频提问 | `analyze -i <url>` | 自然语言答案，无时间码 [F-033] |
| 要 SRT 字幕 | `transcribe -i <本地文件>` | 带时间码的字幕文件 [F-027] |
| 从 URL 到 SRT | 先取回音视频（如 `yt-dlp`），再 `transcribe` | 两步，且需自行确认版权与平台条款 |

这是本束对短讯唯一的「不通过」判定，详见 [P0 核验报告](../references/verification.md) 的 C7。

## 3. 20 MB 判断线

- 单次请求预算 **20 MB（含 base64 编码）**，约合 **14 MB 原始媒体** [F-037]。
- 这个数字是**请求体上限**，不是文件系统上限，也不是 API 的绝对上限。
- 超过时命令会直接报错，提示改用 `files upload` [F-037]。

```bash
# 小文件：直接内联
gemini-api analyze -i clip.mp4 "列出关键动作"

# 大文件：先上传，拿 files/<id> 复用
FILE_URI=$(gemini-api files upload interview.mp4 --wait -o json --jq '.name')
gemini-api analyze -i "$FILE_URI" "List the key action items with timestamps"
```

## 4. Files API 的四条硬限制

| 项 | 值 | 说明 |
|---|---|---|
| 保留期 | 48 小时 | 到期自动失效，不能当长期存储 [F-038] |
| 单文件 | 2 GB | 超限需先在本地切分 |
| 单个 PDF | 50 MB | PDF 单独一档上限 [F-038] |
| 单项目 | 20 GB | 多文件累计 |

`files` 组共 6 个子命令：`upload`、`list`、`get`、`generated-files-list`、`register`、`delete` [F-021]。`register` 用于把 `gs://` 对象登记为文件而不复制 [S05]。

## 5. 选命令的三条判据

1. **要答案还是要文件？** 答案 → `analyze`；字幕/转写文件 → `transcribe`。
2. **输入在本地还是 URL？** URL 只有 `analyze` 收；本地音视频两边都收。
3. **超过 14 MB 吗？** 超过就先 `files upload --wait`，否则会被 20 MB 请求预算挡住 [F-037]。

## 相关概念

- [媒体流水线](03-media-pipeline.md)
- [命令地图](02-command-map.md)
- [P0 核验报告](../references/verification.md)
