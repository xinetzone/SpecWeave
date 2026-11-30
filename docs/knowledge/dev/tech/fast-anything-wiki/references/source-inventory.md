---
okf_version: "0.2"
type: Reference
id: "fast-anything-source-inventory"
title: "信源台账（S01～S10）"
category: "tech"
description: "本知识包全部信源：公众号源文、GitHub API/仓库文件、npm 与 crates.io 注册表、issue/PR 列表；含级别、访问时间、用途与可信度说明。"
tags: [信源, 溯源, 核验, OKF]
status: "verified"
stale_after: "2027-05-27"
date: "2026-11-27"
last_verified: "2026-11-27"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261127-fast-anything-wiki）"
source: "https://mp.weixin.qq.com/s/InXmkewEnkl2GUKdH9CRgg"
summary: "S01 源文；S02 GitHub API 仓库元数据；S03 README；S04 CHANGELOG；S05 仓库内置 SKILL.md；S06 npm registry；S07 crates.io；S08 仓库文件树；S09 issue/PR 列表；S10 微信页面运行时元信息。"
generated_at: "2026-11-27T16:40:00+08:00"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/fast-anything-wiki/references/source-inventory.toml"
---

# 信源台账（S01～S10）

> 采集时点：2026-11-27 16:05–16:12（Asia/Shanghai）。分级：**P0** 官方规范/注册表/可独立复核的结构化数据；**P1** 项目方自述文档（README/CHANGELOG/SKILL.md）；**P2** 媒体/二手转述。P1 只能证明"项目方这样声明"，不能证明"事实必然如此"。

| 键 | 级别 | 信源 | URL/位置 | 采集时间 | 用途与备注 |
|---|---|---|---|---|---|
| S01 | P2 | 公众号"开源星探"文章《开源仅 4 天斩获 3.8K Star！这个工具让你只改 5% 的代码，就能快 116 倍！》 | https://mp.weixin.qq.com/s/InXmkewEnkl2GUKdH9CRgg | 2026-11-27 16:05 | 发布 2026-11-26 07:26；作为线索与叙事样本，不作为事实权威；11 项口径逐条核验见 [verification](verification.md) |
| S02 | P0 | GitHub REST API：仓库元数据 | https://api.github.com/repos/EL4CTEO/fast-anything | 2026-11-27 16:05 | 创建时间 2026-11-21T14:40:27Z；stars 4,331；forks 311；open issues 4；license MIT；language Rust |
| S03 | P1 | 仓库 README（main 分支页面） | https://github.com/EL4CTEO/fast-anything | 2026-11-27 16:07 | 定位、quick start、命令表、验证机制、holdout、bench A/A、语言矩阵、基准数字 |
| S04 | P1 | 仓库 CHANGELOG | https://github.com/EL4CTEO/fast-anything/blob/main/CHANGELOG.md | 2026-11-27 16:08 | 0.1.0→0.8.9 版本演进；holdout（0.8.8）、A/A bench（0.8.8）、`--json`（0.8.9）、`clean --all`、verify 后改码拒绝等 |
| S05 | P1 | 仓库内置 agent skill | https://github.com/EL4CTEO/fast-anything/blob/main/skills/fast-anything/SKILL.md | 2026-11-27 16:09 | 六步循环、三条"不要"、语义对齐清单（Unicode/整数/浮点/错误） |
| S06 | P0 | npm registry 元数据 | https://registry.npmjs.org/@el4cteo/fast-anything | 2026-11-27 16:05 | `latest` = 0.8.6；版本序列 0.1.0→0.8.6；维护者与许可证 |
| S07 | P0 | crates.io API | https://crates.io/api/v1/crates/fast-anything | 2026-11-27 16:09 | 最新 0.8.9；2026-11-26 更新；下载 222；创建 2026-11-23 |
| S08 | P1 | 仓库文件树（Git API） | https://api.github.com/repos/EL4CTEO/fast-anything/git/trees/main?recursive=1 | 2026-11-27 16:08 | `src/` 语言后端（python/node/ruby/java/kotlin/golang/php/csharp/r/cfamily）、`mcp.rs`、`pipeline.rs`、`hotspot.rs`、插件清单 |
| S09 | P0 | Issue/PR 列表 API | https://api.github.com/repos/EL4CTEO/fast-anything/issues?state=all | 2026-11-27 16:08 | PR #163（2026-11-27T07:52Z）等，证明高频迭代；不含正文结论 |
| S10 | P2 | 微信页面运行时元信息（浏览器读取） | 同 S01 | 2026-11-27 16:06 | 账号 `js_name`=开源星探；发布时间 2026-11-26 07:26；`og:title` 与正文标题一致 |

## 可信度与使用约定

1. **S02/S06/S07/S09 为独立可复核数据**，用于校正源文的时点、版本与数量。
2. **S03/S04/S05 为项目方自述**：可以证明"项目声称支持/实现了什么"，不能证明"在任意项目上都成立"。本包所有机制描述默认属于这一级。
3. **S01 仅作为线索**：其性能数字、语言数量、比较口径均需回到 S03/S04 复核；复核结果见 [verification](verification.md)。
4. 所有性能数字均为项目方基准（i5-10500 / Windows 11；C/C++ 为 4 核 Linux runner），不是本包实测。
5. 采集为公开页面，未绕过登录、验证码或访问控制；未保存文章全文，仅保留短引用与结构化事实。
