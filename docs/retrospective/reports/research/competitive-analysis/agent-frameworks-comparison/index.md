---
id: "agent-frameworks-comparison-index"
title: "Agent Harness 框架对比与里程碑复盘（七概念）"
created: 2026-11-10
source: "原仓库根目录 research/agent-frameworks-comparison/；2026-12-04 随根目录治理迁入本目录（判据见 docs/retrospective/reports/project-governance/root-directory-governance-audit-20261204.md）"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/research/competitive-analysis/agent-frameworks-comparison/index.toml"
---
# Agent Harness 框架对比与里程碑复盘（七概念）

> 对象：LangGraph / CrewAI / AutoGen / Claude Agent SDK · 快照日期 2026-11-10
> 迁移记录：本报告原落位仓库根目录 `research/agent-frameworks-comparison/`（全仓引用数 0，属根层孤立内容目录），2026-12-04 按根目录治理裁决迁入 `docs/` 竞品分析主题区。

```{toctree}
:maxdepth: 2
:hidden:

comparison
milestone-review
```

## 两篇分工

| 文档 | 回答什么 | 入口 |
|---|---|---|
| 架构对比 | 四个框架在七个概念维度上的横向差异（架构范式/编排原语/状态与持久化/工具与集成/可观测性/生态与部署/选型判据） | [comparison.md](comparison.md) |
| 里程碑复盘 | 2025–2026 框架从"实验玩具"走向"生产底座"的分水岭、三条架构范式分流、选型建议 | [milestone-review.md](milestone-review.md) |

## 阅读顺序建议

先读 `milestone-review.md` 的执行摘要拿到结论，再用 `comparison.md` 的七概念总览表核对细节；两篇的快照日期一致（2026-11-10），引用前请以各框架当前官方文档为准。

## 关联

- 同区选型类报告：[retrospective-python-agent-framework-selection-20261021](../retrospective-python-agent-framework-selection-20261021/README.md)（Python Agent 框架选型）
- 根目录治理判据：[root-directory-governance-audit-20261204.md](../../../governance/project-governance/root-directory-governance-audit-20261204.md)
