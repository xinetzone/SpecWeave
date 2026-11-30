---
type: Reference
id: "gemini-api-cli-wiki-source-inventory"
title: "信源登记：gemini-api-cli（S01～S12）"
category: "tech"
description: "本束全部事实的信源台账：公众号短讯、GitHub 仓库元数据、v0.5.0 固定 tag 的 README/代码、main 分支对照、发布记录与安装脚本，逐项标注级别、版本与访问时点。"
tags: [gemini-api-cli, source-inventory, okf]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "12 个信源家族：A 级 4（tag 代码/发布/安装脚本/依赖清单）、B 级 3（README、self-hosted 文档、CONTRIBUTING）、C 级 1（公众号短讯）、D 级 2（GitHub API、main 分支快照）；全部指向固定 tag v0.5.0 或明确采集时点。"
sources:
  - id: S01
    resource: /references/source-inventory.md
    title: 公众号短讯（学习线索）
---

# 信源登记

> **版本锚点**：本束事实以 release tag **v0.5.0**（commit `6f2da79f0590acb39f3414ed8502f49859d75e4a`）为准，不以 `main` 分支为准。`main` 仅用于对照「尚未发布的改动」。采集时点 **2026-11-27 16:30（Asia/Shanghai）**。

## 信源总表

| 编号 | 信源 | 版本/时点 | 级别 | 可访问性 | 用途 |
|---|---|---|---|---|---|
| S01 | 公众号短讯《再见Antigravity！谷歌开源 gemini-api-cli》 | 发布 2026-11-26 09:51；抓取 2026-11-27 16:29 | C | 公开，正文约 574 字符 | 学习线索与待核验声明 |
| S02 | GitHub REST `repos/google-gemini/gemini-api-cli` | API 返回于 2026-11-27T08:26Z 更新 | D | 公开 | 仓库身份、星标、fork、议题、许可证 |
| S03 | `README.md` @ tag v0.5.0 | commit 6f2da79 | B | 公开 | 安装、命令总表、工作流、状态声明 |
| S04 | `README.md` @ `main` | 抓取 2026-11-27T08:29Z | D | 公开 | 与 v0.5.0 对照（漂移证据） |
| S05 | `internal/usage/schema.go` @ v0.5.0 | commit 6f2da79 | A | 源码 | 命令树、全局 flag、默认值（生成物） |
| S06 | `internal/clierrors/clierrors.go` @ v0.5.0 | commit 6f2da79 | A | 源码 | 进程退出码契约 |
| S07 | `internal/output/agentmode.go` @ v0.5.0 | commit 6f2da79 | A | 源码 | `--agent-mode` 行为 |
| S08 | `internal/config/config.go` + `keyring.go` @ v0.5.0 | commit 6f2da79 | A | 源码 | 配置路径、凭据优先级、keyring |
| S09 | `internal/cli/custom/{media,analyze,transcribe,tts,porcelain,files_upload}.go` @ v0.5.0 | commit 6f2da79 | A | 源码 | 媒体/理解命令的输入、输出与限制 |
| S10 | `docs/self-hosted/README.md` @ v0.5.0 | commit 6f2da79 | B | 公开 | 自托管拓扑、7 个内置工具、providers |
| S11 | `CONTRIBUTING.md` @ v0.5.0 | commit 6f2da79 | B | 公开 | 不接受外部 PR |
| S12 | GitHub Releases `v0.5.0` + tag→commit 解析 | published 2026-11-20T00:49:52Z | A | 公开 | 版本、发布日期、tag commit |
| S13 | `go.mod` @ v0.5.0 | commit 6f2da79 | A | 源码 | Go 版本与依赖（cobra、gojq、go-keyring 等） |
| S14 | `scripts/install.sh` @ v0.5.0 | commit 6f2da79 | A | 源码 | 安装目录与 `GEMINI_VERSION` |
| S15 | `internal/cli/files/root.go` + `files_upload.go` @ v0.5.0 | commit 6f2da79 | A | 源码 | Files API 子命令与 48h 保留期 |

## 级别定义

- **A**：固定 commit 下的源码、发布记录、安装脚本。可逐行复核，可重放。
- **B**：同一 tag 下的官方说明文档。可复核，但描述可能落后于代码。
- **C**：第三方媒体转述。只作线索，不作事实依据。
- **D**：平台元数据或分支快照。数值有时点，`main` 内容会前进。

## 访问方式与可复现性

```bash
git clone --depth 1 --branch v0.5.0 https://github.com/google-gemini/gemini-api-cli.git
cd gemini-api-cli && git rev-parse HEAD   # 6f2da79f0590acb39f3414ed8502f49859d75e4a
```

- 本束写作时使用的工作副本位于仓库 `.cowork-temp/`（已被 `.gitignore` 忽略），**不作为引用目标**；正文所有源码引用均指向上表的 tag/commit。
- 星标、fork、议题数来自 S02，只代表 2026-11-27 16:30 的读数，会持续变化。
- 公众号短讯正文为浏览器 `#js_content` 的 `innerText` 抽取结果，共 574 字符；页面标题被平台脚本覆盖为「微信公众平台」，原文标题取自正文首行。

## 相关文档

- [编号事实清单](facts.md)
- [P0 核验报告](verification.md)
- [对抗审查记录](adversarial-review.md)
