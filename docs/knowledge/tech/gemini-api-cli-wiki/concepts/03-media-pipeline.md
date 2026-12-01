---
type: Concept
id: "gemini-api-cli-03-media-pipeline"
title: "媒体流水线：五条创建命令与产物契约"
category: "tech"
description: "image/tts/music/video/generate 的输入输出契约：文件写盘、stdout 只回路径、JSON 信封字段、目录与文件两种 --out 语义、尺寸与时长参数，以及先 dry-run 再生成的成本控制清单。"
tags: [gemini-api-cli, media, image, tts, video, music]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "媒体命令统一遵守「写文件 + 回路径」契约；--out 传目录自动命名、传文件按名写入；-o json 返回 path/kind/size_bytes 信封。"
sources:
  - id: S09
    resource: /references/source-inventory.md
    title: 媒体命令实现 @ v0.5.0
---

# 媒体流水线

## 1. 统一的产物契约

五条创建命令里，`image`、`tts`、`music`、`video` 都会把结果写成**本地文件** [F-029]：

1. 文件写到 `--out` 指定的位置；省略时写到当前目录的默认文件名 [F-030]。
2. **stdout 只打印路径**，方便宿主用 `$(...)` 捕获。
3. stderr 打印 `Wrote image to /abs/path (2914159 bytes)` 之类的提示，不污染 stdout [F-029]。
4. 加 `-o json` 时改为输出结构化信封，字段含 `path`、`kind`、`size_bytes`，并按响应补充 `mime_type`、`status` [F-031]。

```bash
MASCOT=$(gemini-api image "A friendly robot mascot" --out ./assets/mascot.jpg)
gemini-api image "Add a winter scarf" -i "$MASCOT" --out ./assets/mascot-winter.jpg
```

### `--out` 的两种语义

| 写法 | 行为 |
|---|---|
| `--out ./assets/`（目录） | 自动命名，扩展名按响应 MIME 推导（`image/jpeg`→`.jpg`、`audio/wav`→`.wav`、`video/mp4`→`.mp4`）[F-032] |
| `--out ./assets/hero.jpg`（文件） | 按给定文件名写入；扩展名与 MIME 不一致时以写入内容为准 |
| 省略 | `./gemini-image-{timestamp}-{rand}.{ext}` 等默认名 [F-030] |

## 2. 图片：`image`

```bash
gemini-api image "A robot mascot, 16:9, clean left space for a headline" \
  --aspect-ratio 16:9 --image-size 2K --out ./assets/hero.jpg
```

- 默认模型 `gemini-nano-banana-2.1`，可换 `gemini-3.1-flash-image`、`gemini-3-pro-image`、`nano-banana-pro-preview` [F-023][F-024]。
- `--image-size` 取值 `512`、`1K`、`2K`、`4K`；`--aspect-ratio` 提供 14 个建议值（含 21:9、9:16）[F-024]。
- 编辑已有图：`-i/--input`；续接上一轮生成：`--previous-interaction-id` [F-024]。
- 需要原始响应而非落盘：`--raw-response` [F-024]。

## 3. 语音：`tts`

```bash
gemini-api tts "Welcome. Let's build something together." --out ./assets/welcome.wav
gemini-api tts "Alice: Welcome! Bob: Let's dive in." \
  --multi-speaker "Alice=Kore,Bob=Puck" --out ./assets/dialogue.wav
```

- 默认模型 `gemini-3.8-flash-tts`，默认音色 `Kore`，输出 24 kHz 单声道 WAV [F-023][F-025]。
- `--style` 控制表演方式（如 `whispered urgently`），文本按原样朗读 [F-025]。
- `--voice-prompt` 先设计并保存一个 `voice_<id>`，再用 `--voice` 复用；保存的音色闲置 1 年后过期并计入项目配额 [S05]。
- 输入可来自 `-f/--file` 或 `--stdin`，便于接管道 [F-025]。

## 4. 音乐：`music`

```bash
gemini-api music "Warm ambient music for a product walkthrough" --out ./assets/bgm.mp3
```

默认 `lyria-3.5`，可选 `lyria-3-pro-preview`、`lyria-3-clip-preview` [F-023]。

## 5. 视频：`video`

```bash
# 前台等待（适合短视频）
gemini-api video "A slow camera move through a sunlit workshop" \
  --resolution 720p --aspect-ratio 16:9 --out ./assets/workshop.mp4

# 后台拿句柄（适合长任务）
gemini-api video "..." --async --out ./assets/workshop.mp4
gemini-api video --resume <operation-id> --out ./assets/workshop.mp4
```

- 默认 `gemini-omni-1.2-flash`，分辨率默认 720p，可选 360p/720p/1080p/4k，画幅 16:9 或 9:16 [F-023][F-026]。
- `--async` 立即返回 operation handle；`--resume` 对已有 operation 继续轮询；`--poll-interval`/`--poll-timeout` 调节轮询节奏 [F-026][F-043]。

## 6. 文本：`generate`

```bash
gemini-api generate "Review this approach: cache immutable responses by content hash" \
  --model gemini-4-hydrogen
gemini-api generate "Hello" --stream=false -o json --jq '.output_text'
```

- `--stream` 默认 true，边生成边输出；要一次性拿完整结果就 `--stream=false` [F-028]。
- `--system` 注入系统指令；`--previous-interaction-id` 续接多轮 [F-028][F-042]。

## 7. 成本控制清单

1. **先 `--dry-run`**：确认请求体、模型与尺寸，不产生调用 [F-017][F-045]。
2. **先小后大**：图片先 `--image-size 512` 验证构图，满意再 2K/4K。
3. **视频先 `--async`**：拿句柄后决定是否等待，避免前台阻塞几十分钟 [F-043]。
4. **批量前先单条**：用一条样本核对 MIME、时长、文件大小，再循环。
5. **把 `-o json` 接进脚本**：用 `path` 与 `size_bytes` 做断言，而不是解析人类提示。

## 相关概念

- [命令地图](02-command-map.md)
- [理解与文件](04-understand-files.md)
- [托管 Agent 与异步](05-agent-async.md)
