---
id: "scripts-docs"
title: "Scripts 文档中心"
source: "README.md"
x-toml-ref: "../../../.meta/toml/.agents/scripts/docs/README.toml"
---
# Scripts 文档中心

`.agents/scripts/` 的文档中心。脚本清单按**职责域**原子化至 `inventory/`，支撑目录约束与重组判据在 `constraints/`，导航与决策背景在 `overview/`。

## 目录

| 子目录 | 内容 | 入口 |
|---|---|---|
| `overview/` | 根层全景、按任务倒排索引、易混淆脚本对 | [overview/](overview/README.md) |
| `inventory/` | 11 个职责域的一级脚本全量清单（186 个） | [inventory/](inventory/README.md) |
| `constraints/` | 支撑/包目录约束、`lib/` 重组范式、接入缺口 | [constraints/](constraints/README.md) |
| `usage/` | 按旧分类给出的脚本详细用法（参数示例） | 直接见各文件 |
| `maintenance/` | 特定脚本的维护与验证手册 | 直接见各文件 |
| `plans/` | 专项重构计划 | 直接见各文件 |

> **权威导航仍在 [scripts/README.md](../README.md)**；本目录只承载原子化后的明细内容。
