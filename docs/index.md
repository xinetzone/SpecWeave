---
okf_version: "0.2"
---

# SpecWeave 文档中心

![repo size][repo-size-badge]
[![GitHub stars][stars-badge]][stars-link]
[![GitHub forks][forks-badge]][forks-link]
[![GitHub issues][issues-badge]][issues-link]
[![GitHub license][gh-license-badge]][gh-license-link]
[![GitHub contributors][contributors-badge]][contributors-link]
[![GitHub watchers][watchers-badge]][watchers-link]
![GitHub last commit][last-commit-badge]
[![AGENTS.md][agents-badge]][agents-link]
[![Conventional Commits][cc-badge]][cc-link]
[![PRs Welcome][pr-badge]][pr-link]
[![Python][python-badge]][python-link]
![scripts][scripts-badge]
![skills][skills-badge]
![rules][rules-badge]
![commands][commands-badge]
[![GitCode Mirror][gitcode-badge]][gitcode-link]
[![Documentation][docs-badge]][docs-link]

[repo-size-badge]: https://img.shields.io/github/repo-size/xinetzone/SpecWeave.svg
[stars-badge]: https://img.shields.io/github/stars/xinetzone/SpecWeave
[stars-link]: https://github.com/xinetzone/SpecWeave/stargazers
[forks-badge]: https://img.shields.io/github/forks/xinetzone/SpecWeave
[forks-link]: https://github.com/xinetzone/SpecWeave/network
[issues-badge]: https://img.shields.io/github/issues/xinetzone/SpecWeave
[issues-link]: https://github.com/xinetzone/SpecWeave/issues
[gh-license-badge]: https://img.shields.io/github/license/xinetzone/SpecWeave
[gh-license-link]: LICENSE
[contributors-badge]: https://img.shields.io/github/contributors/xinetzone/SpecWeave
[contributors-link]: https://github.com/xinetzone/SpecWeave/contributors
[watchers-badge]: https://img.shields.io/github/watchers/xinetzone/SpecWeave
[watchers-link]: https://github.com/xinetzone/SpecWeave/watchers
[last-commit-badge]: https://img.shields.io/github/last-commit/xinetzone/SpecWeave
[agents-badge]: https://img.shields.io/badge/AGENTS.md-Open%20Standard-orange.svg
[agents-link]: AGENTS.md
[cc-badge]: https://img.shields.io/badge/Conventional%20Commits-1.0.0-yellow.svg
[cc-link]: https://conventionalcommits.org
[pr-badge]: https://img.shields.io/badge/PRs-welcome-brightgreen.svg
[pr-link]: CONTRIBUTING.md
[python-badge]: https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white
[python-link]: tech/references/tech-stack.md
[scripts-badge]: https://img.shields.io/badge/脚本-650%2B-blue?style=flat
[skills-badge]: https://img.shields.io/badge/Skills-169-success?style=flat
[rules-badge]: https://img.shields.io/badge/规则-136-orange?style=flat
[commands-badge]: https://img.shields.io/badge/指令集-15-purple?style=flat
[gitcode-badge]: https://img.shields.io/badge/GitCode-镜像-blue?logo=gitee
[gitcode-link]: https://gitcode.com/daoCollective/SpecWeave
[docs-badge]: https://img.shields.io/badge/docs-online-brightgreen
[docs-link]: https://xinetzone.github.io/SpecWeave/


> **AI 智能体工作区规范体系** — 让多个 AI 像真正的团队一样协作。

SpecWeave 是一套给 AI 智能体使用的"员工手册"：以 AGENTS.md 为统一入口，提供角色定义、协作协议、质量门禁与自我演进机制的多智能体协作开放标准。

本网站是 SpecWeave 的官方文档中心，包含使用指南、技术文档、知识库与可复用模式库。想快速了解项目是什么，请先阅读 [项目介绍](tech/concepts/intro.md)。

---

## 🚀 快速开始

**第一次接触 SpecWeave？从这里开始：**

| 路径 | 适合谁 | 你将学到 |
|------|--------|---------|
| [项目介绍](tech/concepts/intro.md) | 所有人 | SpecWeave 是什么、解决什么问题、核心概念 |
| [快速开始](tech/concepts/quickstart.md) | 想立即使用的开发者 | 如何在项目中装载和使用 SpecWeave |
| [核心功能](tech/concepts/features.md) | 已入门想深入了解 | `.agents/` 目录详解、角色体系、工作流引擎 |

---

## 📖 文档导览

本网站按读者任务分为三大主板块与一个专栏：

| 板块 | 说明 | 核心内容 |
|------|------|---------|
| **📦 [技术文档](tech/index.md)** | 本项目使用指南与技术规格 | 项目介绍、快速开始、核心功能、贡献指南、变更日志 |
| **📚 [知识库](knowledge/index.md)** | 外部知识学习成果、通用知识与设计研究 | AI Agent 平台/工具 Wiki、人文与商业知识、最佳实践、[通用知识](knowledge/general/index.md)、[设计洞见](knowledge/humanities/design-insights/index.md)、[重构笔记](knowledge/practice/refactor/index.md)、[文档模板](knowledge/practice/templates/index.md) |
| **🔄 [复盘与模式库](retrospective/index.md)** | 项目自身经验沉淀与可复用模式 | 方法论模式、[里程碑](retrospective/reports/milestones/index.md)、[治理](retrospective/reports/governance/index.md)、[工程](retrospective/reports/engineering/index.md)、[研究](retrospective/reports/research/index.md) 四组报告与历史归档 |
| **✍️ [文章](articles/index.md)** | 面向外部读者的成稿与公开稿件 | AI 自动变现、AI 办公未来等文章 |

---

## 📋 站点文件索引

文档中心根目录下的独立文档（本表由 `docgen.py nav` 自动维护，请勿手工编辑标记区内内容）：

<!-- NAV_TABLE_START -->

| 文档 | 说明 |
|------|------|
| [变更日志](log.md) | 变更日志 |

<!-- NAV_TABLE_END -->

---

## 🔍 索引与搜索

- {ref}`genindex` — 术语与API索引
- {ref}`search` — 全文搜索

---

```{toctree}
:maxdepth: 2
:caption: 文档导航
:hidden:

articles/index
knowledge/index
retrospective/index
tech/index
log
```