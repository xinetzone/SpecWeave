---
id: "scripts-inventory-misc-domains"
title: "论坛与外部集成 / Mermaid 专项 / 测试与验证"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/09-misc-domains.toml"
---
# 论坛与外部集成 / Mermaid 专项 / 测试与验证


| 脚本 | 职责 |
| `agents.py` | 泛化引擎 CLI —— 新项目脚手架初始化工具。 |
| `build-dist-package.py` | SpecWeave 非 GitHub 分发包确定性构建器（`starter` + `prompt-pack` 两档，默认输出至 `.temp/exports/`）。 |
| `forum-bot.py` | forum-bot.py — forum.trae.cn 论坛自动化操作工具（入口垫片）。 |
| `ha_api.py` | Home Assistant API 自动化脚本。 |
| `test-wechat-extraction.ps1` | 微信内容提取测试 |

## Mermaid专项（3）

| 脚本 | 职责 |
| `check-mermaid-quotes.py` | Mermaid 引号语法检查 |
| `check-mermaid.py` | Mermaid 检查（→ repo-check.py mermaid，CI 增量基线） |
| `mermaid-full-scan.py` | Mermaid 全量扫描（docs 目录） |

## 测试与验证（1）

| 脚本 | 职责 |
| `test_trae_edge_case_handler.py` | trae_edge_case_handler.py 模块功能测试。 |
