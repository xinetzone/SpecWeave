---
okf_version: "0.2"
type: Index
id: "gemini-api-cli-wiki"
title: "gemini-api-cli：把 Gemini 接进任意 Agent（OKF 教程）"
category: "tech"
description: "以公众号短讯为线索、以 google-gemini/gemini-api-cli v0.5.0 源码与发布记录为准绳的系统教程：三层职责、20 个命令、媒体产物契约、20 MB/48h 边界、ID 式异步、自描述机器接口、自托管安全与「能力外设化」模式。"
tags: [gemini-api-cli, Gemini, CLI, Agent, OKF, 教程]
status: "verified"
stale_after: "2027-05-27"
date: "2026-11-27"
last_verified: "2026-11-27"
security_level: "public"
knowledge_type: "procedural+conceptual"
maturity: "L1-draft"
author: "SpecWeave Agent（七概念 R→I→E→V→C，depth=deep）"
source: "https://mp.weixin.qq.com/s/Yo5hA3E4LNE1DIhju2gTXw | https://github.com/google-gemini/gemini-api-cli/tree/v0.5.0"
sources: "S01,S02,S03,S04,S05,S06,S07,S08,S09,S10,S11,S12,S13,S14,S15"
summary: "短讯只说对了大半：它确实是 Go 写的 Gemini 管道，媒体只回路径、后台只回 ID；但 YouTube 直接转字幕不成立，main 分支的 install-skill 也不在 v0.5.0 里。本包用 53 条事实、4 条洞察与 1 个「能力外设化」模式讲清怎么用、哪里会踩坑。"
generated_by: "SpecWeave Agent / seven-concepts-cmd"
generated_at: "2026-11-27T16:40:00+08:00"
verified_by: "process:seven-concepts-v"
verified_at: "2026-11-27T16:40:00+08:00"
---

# gemini-api-cli：把 Gemini 接进任意 Agent

> **一句话**：它是一个**无状态的 Gemini 能力外设**——宿主 Agent 负责规划，`gemini-api` 负责执行，产物以**本地路径**或**interaction ID** 交回。你不需要 SDK，也不需要把 README 塞进上下文：命令树、请求 schema、离线预演都在二进制里。

- **编排**：`/七概念` 知识沉淀场景，链路 `R→I→E→V→C`，depth=deep
- **采集时点**：2026-11-27 16:30（Asia/Shanghai）；短讯发布 2026-11-26 09:51
- **版本锚点**：release **v0.5.0**，commit `6f2da79f0590acb39f3414ed8502f49859d75e4a`
- **事实编号**：F-001～F-053；信源 S01～S15，见 [信源登记](references/source-inventory.md)
- **核验**：短讯 12 项声明逐条比对，1 项不通过、3 项有条件通过，见 [P0 核验报告](references/verification.md)
- **证据等级**：本包未执行真实 API 调用；代码事实来自固定 tag 的源码/README/发布记录，星标数等为采集时点读数。

## 0. 先看结论：你该从哪读

| 你的处境 | 建议 | 去读 |
|---|---|---|
| 第一次装，只想跑通一条命令 | 固定 v0.5.0，先 `--dry-run` | [01 安装与认证](concepts/01-install-auth.md) |
| 想知道它能干什么、默认用什么模型 | 看 20 命令表与 6 个默认值 | [02 命令地图](concepts/02-command-map.md) |
| 要做图/配音/配乐/视频 | 记住「写文件 + 回路径」契约 | [03 媒体流水线](concepts/03-media-pipeline.md) |
| 要读 PDF、转写、处理大文件 | 记住 20 MB 请求预算与 48h | [04 理解与文件](concepts/04-understand-files.md) |
| 要跑深度调研等长任务 | 用 ID 交接，不要前台等 | [05 托管 Agent 与异步](concepts/05-agent-async.md) |
| 想让 Agent 自己发现用法 | `--usage`/`--schema`/`--dry-run` | [06 机器接口](concepts/06-machine-interface.md) |
| 要在自有算力跑工具调用 | 先读隔离红线 | [07 自托管与安全](concepts/07-self-hosted-security.md) |
| 想知道什么时候**不该**用 | 看反模式与迁移检验 | [08 边界与模式](concepts/08-boundaries-pattern.md) |

## 1. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/index
examples/index
references/index
log
```

| 类别 | 文档 | 说明 |
|---|---|---|
| 总览 | [三层职责](concepts/00-overview.md) | 它是什么、不是什么 |
| 上手 | [安装与认证](concepts/01-install-auth.md) | 三种装法、四级凭据、dry-run |
| 地图 | [命令地图](concepts/02-command-map.md) | 20 命令、9 组、6 默认模型 |
| 创建 | [媒体流水线](concepts/03-media-pipeline.md) | 图/音/乐/视频的产物契约 |
| 理解 | [理解与文件](concepts/04-understand-files.md) | analyze/transcribe/files |
| 异步 | [托管 Agent 与异步](concepts/05-agent-async.md) | interaction ID 与轮询 |
| 接口 | [机器接口](concepts/06-machine-interface.md) | 自描述、5 种输出、4 个退出码 |
| 安全 | [自托管与安全](concepts/07-self-hosted-security.md) | 两种拓扑、7 工具、3 边界 |
| 边界 | [边界与模式](concepts/08-boundaries-pattern.md) | 反模式 + 能力外设化 |
| 示例 | [三条工作流](examples/01-agent-workflows.md) | 落地页/会议/调研 |
| 事实 | [F-001～F-032](references/facts.md) · [F-033～F-053](references/facts-runtime.md) | G1 门产出 |
| 信源 | [S01～S15](references/source-inventory.md) | 级别与版本 |
| 核验 | [P0 报告](references/verification.md) | 短讯错在哪 |
| 审查 | [V 记录](references/adversarial-review.md) | 9 条攻击与裁决 |
| 日志 | [变更日志](log.md) | R→I→E→V→C 事件 |

## 2. 三条核心结论

1. **短讯说对了「管道」，说错了「字幕」。** 媒体生成确实只回路径、后台调研确实只回 ID [F-029][F-039]；但 `transcribe` 只收本地路径或 `files/<id>`，YouTube URL 只有 `analyze` 收，且返回自然语言而非 SRT [F-033][F-036]。要字幕，先取回音频再转写。
2. **它的竞争力在「交接契约」，不在模型名单。** 每条命令只回一个可继续的值（路径/ID/JSON 信封），配合 `--usage`、`--schema`、`--dry-run` 三个自描述开关，宿主 Agent 可以不读外部文档完成调用 [F-031][F-045]。
3. **版本漂移是最大的使用风险。** `main` 分支 README 已写 `install-skill`，v0.5.0 二进制没有该命令 [F-050]；项目自述 beta、版本间可能 breaking [F-006]。做法只有一条：固定 tag + commit，读对应版本文档。

## 3. 推荐阅读路径

1. **20 分钟上手**：01 安装与认证 → 02 命令地图 → 03 媒体流水线。
2. **给 Agent 集成**：06 机器接口 → 05 托管 Agent 与异步 → 示例 01。
3. **上生产前**：07 自托管与安全 → 08 边界与模式 → P0 核验报告。

## 4. 数据使用须知

- 默认模型名、命令数量均以 **v0.5.0** 为准；模型会更新，用 `gemini-api models` 刷新 [F-023]。
- 星标/fork/议题数是 2026-11-27 16:30 的读数，只用于判断项目活跃度 [F-005]。
- 短讯中的「刚开源」「大家最想装」「砍掉旧 CLI」属媒体叙事或主观判断，本包不采信为事实 [F-052][F-053]。
- 本包不包含任何 API Key、账号信息或真实调用账单。

**调研截止**：2026-11-27｜**规范**：OKF v0.2 + 项目知识包惯例｜**方法**：七概念 R→I→E→V→C（depth=deep，含四视角对抗审查）
