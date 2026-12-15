---
id: "gemini-official-skills-wiki-source-manifest"
type: Reference
title: "信源登记：S01～S07（级别、归属信号、采集时点与失败清单）"
category: "ai"
tags: ["Gemini Skills", "source-manifest", "信源", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
stale_after: "2027-03-15"
status: "draft"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
source: "https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ | https://github.com/google-gemini/demolab | https://github.com/google-gemini/gemini-skills | https://github.com/GoogleChrome/modern-web-guidance"
summary: "7 个信源：1 篇公开公众号文章 + 3 个官方 GitHub 仓库（README/SKILL.md/目录）+ GitHub API 读数 + 发布前快照 README + 1 条未打开博客入口；附 4 项落地失败与未采集清单。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/source-manifest.toml"
---

# 信源登记

> 公开性预检：S01 为公众号公开文章（无登录墙、无邀请码、无访问控制参数）；S02–S06 为公开 GitHub 仓库与公开 REST API。全部为公开内容，产出入 `docs/knowledge/`。

## 1. 信源台账

| 编号 | 信源 | 级别 | 归属信号 | 采集时点 | 状态 |
|---|---|---|---|---|---|
| S01 | 微信公众号「沉默王二」《官方点名，Gemini 的 4 个神级 Skill。》[链接](https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ) | B（自媒体经验贴，转述官方） | 页面标注「原创」、作者「沉默王二」、2026-12-08 15:12、属地 河南 | 2026-12-15 全文抓取 | 已采集 |
| S02 | `google-gemini/demolab`：README + `skills/deep-research/SKILL.md` + `skills/gemini-frontend-design/SKILL.md` + 仓库目录/提交 | A（官方团队仓库，Apache-2.0） | 仓库属 `google-gemini` 组织；README 自述 "from the Gemini team"；同时声明 "not an officially supported Google product" | 2026-12-15（main 分支，最后推送 2026-12-08） | 已采集 |
| S03 | `google-gemini/gemini-skills`：README + `skills/gemini-api-dev/SKILL.md` | A（官方团队仓库，Apache-2.0） | 仓库属 `google-gemini` 组织；并入 `plugin.json`；`v2.11.0`（2026-12-10） | 2026-12-15（main 分支，最后推送 2026-12-14） | 已采集 |
| S04 | `GoogleChrome/modern-web-guidance`：README + `skills/modern-web-guidance/SKILL.md` + 目录 | A（Chrome/Edge/Firefox/MDN 共同维护，Apache-2.0） | 仓库属 `GoogleChrome` 组织；README 写明四个维护方；v1.0.5（2026-12-14） | 2026-12-15（main 分支） | 已采集 |
| S05 | GitHub REST API：三仓 `repos` 元数据（Star/Fork/许可/推送时间） | A（平台接口读数） | `api.github.com/repos/...` 直返 | 2026-12-15 | 已采集 |
| S06 | `modern-web-guidance` 的 `README.md` 在提交 `583b65a74d`（Release v1.0.4，2026-12-07）的版本 | A（发布前快照） | 通过 GitHub commits API 定位到 12-09 前最后一次 README 提交 | 2026-12-15 取历史版本 | 已采集 |
| S07 | 官方博客《Closing the knowledge gap with agent skills》（由 S03 README 链接） | A（官方博客，未直接打开） | 链接出现在 S03 README「Performance」段 | — | `not-collected`（仅以 S03 转述引用） |

## 2. 采集方法

1. **S01**：抓取公开页面正文，不保存全文镜像；只提取页面元信息、论证结构与可核验声明，编号进入 [事实清单](facts.md) A/B 组。
2. **S02–S04**：用 GitHub Contents API 的 `application/vnd.github.raw` 取原文，对 `SKILL.md` 做行数/字节数与关键词检索；不修改、不镜像到包内。
3. **S05**：直接读取 `repos` 接口的 `stargazers_count` / `forks_count` / `pushed_at` / `created_at`。
4. **S06**：用 `commits?path=README.md&until=2026-12-09` 定位文章发布前最后一次 README 提交，取该版本核对「280 特性 / 210 指南」与「Dec 6 评测行」。

## 3. 未采集与失败清单

| 项 | 状态 | 失败信号/原因 | 后续允许动作 |
|---|---|---|---|
| S07 官方博客正文 | `not-collected` | 本次只从 S03 README 读取转述，未单独打开博客 | 打开博客后回填 87%/96% 的评测口径细节（样本量、任务类型） |
| Antigravity 内置工具说明「Nano Banana 2: Used by the generative image tool...」 | `unverified` | S02–S04 三个仓库与页面均检索不到该句（F-057） | 需在安装 Antigravity 的环境里导出工具说明，或查官方文档；在此之前只作「作者转引」 |
| 2026-12-08 当日三仓 Star 精确值 | `unverified` | GitHub API 不提供历史 Star 回溯（F-058） | 只引用采集时点读数；旧值按 S01 自述并标「文章自述」 |
| 「512K vs 1M 上下文窗口」文档矛盾 | `unverified` | 仅 S01 作者自述（F-014），本次未打开对应两份文档 | 核验后可作为「文档漂移」独立案例补入 |

## 4. 使用边界

- 本包**不是官方文档**：所有规范级结论以 S02–S04 原文为准，S01 只作线索与待核验声明来源。
- 本包**不含实测复现**：作者的四组耗时/Token/检索次数均为作者自述（B 组），未在本机复跑。
- 版本类数字（Star、特性数、评测行）**全部带采集时点**；跨版本引用必须重新核对 README 对应提交。
