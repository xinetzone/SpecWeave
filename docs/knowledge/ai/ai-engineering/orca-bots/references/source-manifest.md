---
id: "orca-bots-source-manifest"
type: Reference
title: "Orca Bots 信源清单（Source Manifest）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/references/source-manifest.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: github-repo
    - id: orca-docs
    - id: orca-docs-bots
    - id: orca-docs-connectors
    - id: orca-docs-security
    - id: orca-changelog
---

# Orca Bots 信源清单（Source Manifest）

> 采集协议：wechat-public-okf（公开文章 → OKF）的 R 阶段。本页登记可访问来源、所有权信号与采集边界。

## 采集信息

| 项 | 值 |
|----|----|
| 采集会话 | `sc-20261210-orca-bots` |
| 采集方式 | 公开 URL 读取；GitHub REST API 只读核验；官方文档站逐页核验 |
| 采集时间 | 2026-12-10 |
| 内容敏感度 | 公开（Public）→ 根 `docs/knowledge/` |
| 方法论编排 | seven-concepts-cmd 场景 4（知识沉淀）：R → I → E → V → C |

## 来源登记表

| source_id | URL | 标题/身份 | 账号/归属 | 所有权信号 | 可达性 | status |
|-----------|-----|-----------|-----------|-----------|--------|--------|
| `wechat-article` | https://mp.weixin.qq.com/s/mPlIjPT3SKPF-N1xeV6Tow | 《Orca 再次封神！》 | 微信公众号「AI开源无界」，作者小知 | 文首「原创」标记、公众号名片、2026-12-08 14:05 发布 | 公开读取，无登录/验证码/邀请码 | collected |
| `github-repo` | https://github.com/stablyai/orca | stablyai/orca 仓库首页与 README | Stably AI（组织） | MIT 许可证、仓库 owner 与官网 orca.dev 一致 | 公开读取 | collected |
| `github-api` | https://api.github.com/repos/stablyai/orca | 仓库元数据（star/fork/license/创建时间） | GitHub REST API | 平台侧权威元数据 | 公开读取 | collected |
| `orca-docs` | https://orca.dev/docs | What is Orca?（产品定位与边界） | Orca 官方文档站 | 官网域名，与仓库 homepage 字段一致 | 公开读取 | collected |
| `orca-docs-bots` | https://orca.dev/docs/bots | Bots quickstart | Orca 官方文档站 | 同上 | 公开读取 | collected |
| `orca-docs-connectors` | https://orca.dev/docs/bots/connectors | Bot connectors | Orca 官方文档站 | 同上 | 公开读取 | collected |
| `orca-docs-security` | https://orca.dev/docs/bots/security | Bot security | Orca 官方文档站 | 同上 | 公开读取 | collected |
| `orca-changelog` | https://orca.dev/changelog | Orca Changelog（版本发布说明） | Orca 官方站点 | 版本号与 GitHub Releases 对应 | 公开读取 | collected |

## 所有权与公信信号

- **产品方**：Stably AI。GitHub 组织 `stablyai`，仓库 `orca`，官网 `orca.dev`；API 返回 `homepage: https://orca.dev`，与文档站域名一致，可判定文档站为官方一手来源。
- **许可证**：MIT（API `license.spdx_id = MIT`，README 原文 "Orca is free and open source under the MIT License."）。
- **发布账号**：微信公众号「AI开源无界」，作者署名「小知」，文首标注「原创」。该号定位为推广实用开源项目；文中「这玩意真是好东西」「可能能把它推的更高」等属**发布者评价**，非事实。
- **第三方转载**：`gradually.ai`、`newreleases.io`、`addremoveprograms.com`、`followagents.com` 等站点转载 changelog，本包仅用于交叉确认版本时间线，不作为一手依据。

## 采集边界与停步规则

1. 公众号文章正文完整提取用于分析，**未将全文镜像入库**，仅做事实登记与原创改写。
2. 不绕过登录、验证码、邀请码或访问控制；本次全部来源均为无门槛公开页。
3. 未保存文章全文或反爬 HTML dump 入 bundle。
4. P0 声明（star 数、许可证、安装命令、调度语法、安全默认值）以官方文档站与 GitHub API 为准核验；公众号文内断言与官方口径冲突处一律按官方口径登记，并在 [verification.md](verification.md) 留痕。
5. **未真机安装运行 Orca**：本包为信源层核验，不含实测截图或运行日志。
6. 第三方 changelog 转载站仅作时间线交叉确认，不单独作为任何事实的唯一依据。

## 关联文档

- [facts.md](facts.md) — F-001~F-105 事实台账
- [verification.md](verification.md) — P0 核验记录
- [knowledge-map.md](knowledge-map.md) — 三层知识地图与四元组洞察
