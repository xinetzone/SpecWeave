---
id: "gemini-official-skills-wiki-04-modern-web-guidance"
type: Concept
title: "04 modern-web-guidance：把「知识」做成检索工具，Skill 只留 205 Token 的路由"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/concepts/04-modern-web-guidance.toml"
status: "draft"
stale_after: "2027-03-15"
generated: "2026-12-15"
source: "https://github.com/GoogleChrome/modern-web-guidance | https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ"
sources:
    - id: github-modern-web-guidance
    - id: wechat-article
category: "ai"
tags: ["Gemini Skills", "modern-web-guidance", "Web 平台", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
summary: "modern-web-guidance 的检索式写法：常驻描述 ~205 tokens、search→retrieve→verify 流程、280/284 与 210/212 的版本漂移、评测表变化、legacy-scan 覆盖边界与遥测合规。"
---

# 04 modern-web-guidance

> **一句话**：它把「现代 Web 平台最佳实践」做成一个**可检索的离线库**（284 特性 / 212 用例），Skill 本体常驻只有约 205 tokens 的描述——模型先 `search`，再 `retrieve`，再核对 —— 这是「常驻最小 + 按需取用」最彻底的一个样本。

- 归属：`GoogleChrome/modern-web-guidance`（Apache-2.0）；由 Chrome、Edge、Firefox、MDN 团队与 Web 社区共同维护（F-050）
- 版本：**v1.0.5**（2026-12-14）；GitHub 30,697 Star（采集时点，F-050）
- 常驻大小：Skill Pack 标称 **~205 tokens**（F-052）；同名 `SKILL.md` 本体 83 行 / 8,956 字节——**205 指的是描述层，不是全文**

## 1. 它怎么工作（SKILL.md 主流程，F-056）

| 步 | 动作 | 原文要点 |
|---|---|---|
| 1 | **search** | 用 2–5 个英文动作词、一次只查一个 Web 能力或 UI 模式；不带框架名与应用名词；多特征拆开查；结果空就**改写一次**再查，仍空就放弃 |
| 2 | **retrieve** | 按返回的 `id` 取回完整指南（可逗号传多个）；输出 >9.5 KB 会落临时文件，要求**读文件全文**而不是 `cat/head` |
| 3 | **verify** | 对照取回的指南核对实现；只在「确实指导了代码」时在总结里给一句 Modern Web Guidance 署名，不写页脚/术语表 |

另有一条 **legacy-scan 现代化流程**：只在「没有具体目标、要扫全项目旧写法」时用；官方注明 `legacy-scan` **只覆盖约 20%** 的指南语料（F-056）——扫不到不等于没有旧写法。

## 2. description 里的触发与拒绝域（值得照抄的写法）

- **正向触发**：弹窗/对话框/popover、表格、暗色模式、锚点定位、容器查询、视图过渡、滚动驱动动画、表单与校验、无障碍、Core Web Vitals、`content-visibility`、fetch priority、图片优化、安全与 sanitize、Web Components、日期时区、内置 AI、WebAssembly 等。
- **明确拒绝**：backend（SQL、ORM、API 路由）、infra/scripts（CI/CD、Docker、Actions、Python/Go、Git）、tooling/trivial（Vite、tsconfig、ESLint、测试、改名/复制、三方文档）。

> 这种「**正向清单 + 拒绝域 + Do-not-skip 语气**」把触发判断做进了最便宜的常驻层——模型不必读正文就知道该不该查。

## 3. 数字会漂：引用必须带日期

| 项 | 文章时点（v1.0.4，2026-12-07） | 采集时点（v1.0.5，2026-12-15） |
|---|---|---|
| 特性数 / 用例数 | 280 / 210（与文章一致） | **284 / 212**（F-051） |
| 评测表 antigravity_cli | Dec 6：55% → 98%（229 任务） | 新增 Dec 9：57% → 97% |
| 评测表 claude_code | Dec 6：54% → 93% | 新增 Dec 9：55% → 92% |
| 评测表 codex_cli | Nov 20：49% → 85% | 同（最新一条） |

评测为官方自建 harness（README 写明「guided vs unguided」对照，公开 Eval Dashboard），属厂商自评（F-053）。引用时写清「哪一行、哪一天」。

## 4. 合规与安全（企业落点）

| 项 | 官方口径（F-054、F-055） |
|---|---|
| 运行要求 | Node.js 22 或更高；首次运行需联网拉 npm 包，之后可离线 |
| 遥测 | 默认开启**匿名**遥测：安装次数、调用 Agent 名、取回指南 ID、CLI 搜索查询；**不收集原始 prompt** |
| 关闭遥测 | 三种任选：命令加 `--telemetry=false`；`.mwgrc` 写 `"telemetry": false`；环境变量 `DISABLE_TELEMETRY=1` |
| Claude Code 版本坑 | 内置 `claude-plugins-official` 自 10-12 起停更第三方插件、停在 v0.0.194；改 `googlechrome` marketplace |

## 5. 文章没核的部分

「没装的那组被扫出 1 处过时写法（`closedBy`）」「装的那组写了 38 项检测规则全过、写前查了 7 次指南」「耗时 3 分半→8 分钟、Token 8.5 万→18 万」均为**作者自述**（F-035、F-019）；方向与官方机制一致，但无日志可复现。
