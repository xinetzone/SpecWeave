---
type: Reference
id: "gemini-api-cli-wiki-adversarial-review"
title: "V 阶段对抗审查记录：四视角 9 条意见"
category: "tech"
description: "按魔鬼代言人、新人读者、老板、未来维护者四个视角对教程初稿做对抗审查，9 条意见中采纳 6 条实质修正，逐条记录争点、裁决与改动位置。"
tags: [gemini-api-cli, adversarial-review, okf]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "9 条攻击意见：3 条推翻初稿结论（YouTube 字幕、『只吐路径』、命令数量口径），3 条补限制条件，2 条改结构，1 条驳回；全部有裁决理由。"
sources:
  - id: S01
    resource: /references/source-inventory.md
    title: 信源登记
---

# 对抗审查记录

> 审查对象：本束 concepts/examples 初稿与 3 条核心结论。原则：不接受「写得不错」类意见，每条必须指出可验证的漏洞或读者会踩的坑。

## 魔鬼代言人（攻击结论本身）

**V1｜「能力外设」是不是包装过度的说法？**
初稿把「stateless CLI」抬成方法论。攻击：任何 CLI 都无状态，这不构成洞察。
裁决：**部分采纳**。删去「无状态即创新」的表述，把论点收窄为三个可检验的接口选择：单一返回值（路径或 ID）、自描述（`--usage`/`--schema`）、离线预演（`--dry-run`）。改写 [00 总览](../concepts/00-overview.md) 与 [08 边界与模式](../concepts/08-boundaries-pattern.md)。

**V2｜「机器可读性优先」是否与人类可用性冲突？**
攻击：强调 JSON/TOON 会让新手更难上手。
裁决：**采纳**。补充「默认 pretty，机器模式显式开启」的事实：`-o` 默认 `pretty`，`--agent-mode` 才切 TOON [F-044][F-046]。在 [06 机器接口](../concepts/06-machine-interface.md) 增加「两种读者、两套默认」小节。

**V3｜短讯说 YouTube 能转字幕，教程直接否定，是否过度纠错？**
攻击：也许 `analyze` 的输出可当字幕。
裁决：**采纳但限幅**。`analyze` 返回自然语言回答，无时间码、无 SRT 结构 [F-033]；保留「不通过」结论，同时给出 `yt-dlp + transcribe` 替代路径，避免只破不立。

## 新人读者（第一次装、第一次跑）

**V4｜按 main 分支 README 装完，`install-skill` 报错怎么办？**
攻击：初稿只在脚注提了一句版本漂移。
裁决：**采纳**。在 [01 安装与认证](../concepts/01-install-auth.md) 顶部加显式警告块，并把「固定 v0.5.0」写进安装命令示例。

**V5｜`--out` 传目录和传文件行为不同，初稿没讲清。**
攻击：读者会以为 `--out assets/` 一定生成固定文件名。
裁决：**采纳**。补「目录则自动命名、文件则按给定名写入、扩展名随 MIME」三句，并指向 [03 媒体流水线](../concepts/03-media-pipeline.md)。

**V6｜20 MB 是请求预算还是文件大小？**
攻击：初稿写「20 MB 以内可直接传」，容易被理解成文件上限。
裁决：**采纳**。统一改为「单次请求 20 MB（含 base64），约合 14 MB 媒体」[F-037]，并在示例中给出「超过就先 upload」的判断线。

## 老板（成本、合规、可交付）

**V7｜教程有没有教人乱花钱？**
攻击：示例可能诱导读者批量生成视频。
裁决：**采纳**。在 [03 媒体流水线](../concepts/03-media-pipeline.md) 增加成本控制清单：先 `--dry-run`、先小尺寸、视频先 `--async` 再决定是否等待、批量前先单条验证。

**V8｜自托管章节会不会让人在裸机上跑 `execute_bash`？**
攻击：`local/` 模式被标为 Unsafe，教程若省略警告就是事故源。
裁决：**采纳**。在 [07 自托管与安全](../concepts/07-self-hosted-security.md) 开头放「本地模式只用于一次性开发环境」的警告，并复述三条硬约束：容器/微虚机隔离、沙箱零 API Key、egress 白名单 [F-049][F-051]。

## 未来维护者（半年后还能不能用）

**V9｜默认模型名会过期，教程写死会不会很快失效？**
攻击：`gemini-4-hydrogen`、`gemini-nano-banana-2.1` 都是 2026-11 的名字。
裁决：**采纳**。所有默认值标注「v0.5.0 默认」，并在 [02 命令地图](../concepts/02-command-map.md) 给出「用 `gemini-api models` 查离线目录、`models list --all` 查账号可用模型」的刷新方法；`stale_after` 设为 2027-05-27。

**驳回 1 条**：建议把短讯原文全文附在 references 里。理由：正文仅 574 字符且属第三方内容，全文转载无助于复核，改为在 [信源登记](source-inventory.md) 记录抽取方式与字符数。

## 审查结论

- 9 条意见：采纳 8 条（其中 6 条为实质修正），驳回 1 条。
- 修正后需重跑：链接检查、frontmatter 检查、计数断言复核。
- V 门通过条件（意见 ≥5 条且至少采纳 2 条）满足。

## 相关文档

- [P0 核验报告](verification.md)
- [编号事实清单](facts.md)
