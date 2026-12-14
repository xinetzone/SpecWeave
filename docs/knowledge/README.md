---
type: Reference
title: "项目知识库"
---

# 项目知识库

项目知识库的统一入口页。详细分类条目与标签检索已拆分到独立索引，避免根 README 持续膨胀。

- **总条目数**：634
- **分类数**：50
- **标签数**：1121

## 快速导航

| 顶层分类 | 条目数 | 入口 |
|----------|--------|------|
| ai | 41 | [ai](ai/README.md) |
| architecture | 1 | [architecture](_meta/categories/architecture.md) |
| business | 64 | [business](business/README.md) |
| dev | 245 | [dev](dev/README.md) |
| docs | 10 | [docs](_meta/categories/docs.md) |
| examples | 6 | [examples](_meta/categories/examples.md) |
| general | 1 | [general](general/README.md) |
| history | 13 | [history](_meta/categories/history.md) |
| humanities | 41 | [humanities](humanities/README.md) |
| knowledge | 98 | [knowledge](_meta/categories/knowledge.md) |
| media | 10 | [media](media/README.md) |
| methodology | 1 | [methodology](_meta/categories/methodology.md) |
| monetization-direction | 10 | [monetization-direction](_meta/categories/monetization-direction.md) |
| practice | 75 | [practice](practice/README.md) |
| research | 1 | [research](_meta/categories/research.md) |
| standards | 1 | [standards](_meta/categories/standards.md) |
| systems | 14 | [systems](systems/README.md) |
| topics | 1 | [topics](_meta/categories/topics.md) |
| unknown | 1 | [unknown](_meta/categories/unknown.md) |

## 辅助索引

- [分类总索引](_meta/category-index.md)：查看全部分类及条目摘要
- [标签索引](_meta/tags/README.md)：按关键词标签分片检索

## 最近更新

| 标题 | 日期 | 分类 |
|------|------|------|
| [生成日志与已知缺口](business/enterprise-ai-efficiency-wiki/log.md) | 2026-12-14 | business |
| [00 · 一分钟画像：一场活动、四个卡点、四步一链](business/enterprise-ai-efficiency-wiki/concepts/00-overview.md) | 2026-12-14 | business |
| [01 · 三笔账：把「效率低」算成三个数](business/enterprise-ai-efficiency-wiki/concepts/01-three-accounts.md) | 2026-12-14 | business |
| [02 · 业务问题卡：把抱怨写成一张能判工具的卡](business/enterprise-ai-efficiency-wiki/concepts/02-task-card.md) | 2026-12-14 | business |
| [03 · 工具与边界：按活的性质选，按归责能力划界](business/enterprise-ai-efficiency-wiki/concepts/03-tool-and-boundary.md) | 2026-12-14 | business |
| [04 · 四步循环：每一步必须交出一件东西](business/enterprise-ai-efficiency-wiki/concepts/04-four-step-loop.md) | 2026-12-14 | business |
| [05 · 复跑与验证：三次、含异常输入、具名复核](business/enterprise-ai-efficiency-wiki/concepts/05-rerun-and-verify.md) | 2026-12-14 | business |
| [06 · 模式卡「四步一链」与 5 条反模式](business/enterprise-ai-efficiency-wiki/concepts/06-pattern-antipattern.md) | 2026-12-14 | business |
| [V 对抗审查：四视角 10 条攻击与采纳记录](business/enterprise-ai-efficiency-wiki/references/adversarial-review.md) | 2026-12-14 | business |
| [事实台账：F-001～F-035 逐条来源与类型](business/enterprise-ai-efficiency-wiki/references/facts.md) | 2026-12-14 | business |

## 相关资源

### 回溯报告

- [双体系引用收敛台账（ACT-5）](../retrospective/cross-reference-ledger.md)
- [🔄 复盘与模式库](../retrospective/index.md)
- [变更日志](../retrospective/log.md)
- [Retrospective](../retrospective/README.md)

### 任务总结

- [任务执行总结报告](../retrospective/reports/milestones/task-reports/task-summary-appx-alias-rebirth-20260908.md)
- [任务执行总结报告](../retrospective/reports/milestones/task-reports/task-summary-atomic-commit-20260706.md)
- [任务执行总结报告](../retrospective/reports/milestones/task-reports/task-summary-git-local-clone-bug-20260701.md)
- [任务执行总结报告](../retrospective/reports/milestones/task-reports/task-summary-readme-creation-20260623.md)

## 使用指南

### 如何添加知识条目

1. 在 `docs/knowledge/` 下选择对应的分组目录（一级为 `ai/` `dev/` `business/` `humanities/` `media/` `practice/` `systems/`）
2. 复制 `_meta/template.md` 作为模板，创建新的 `.md` 文件
3. 填写 YAML frontmatter 元数据（标题、分类、标签、日期、摘要等）
4. 在正文中按照模板结构编写内容
5. 运行 `python _meta/scripts/generate_index.py` 重新生成入口页、分类索引与标签分片

### 如何检索

- **按分类入口**：优先使用上方「快速导航」进入各主题 README
- **按全部分类**：打开 [分类总索引](_meta/category-index.md) 查看所有分类及摘要
- **按标签检索**：打开 [标签索引](_meta/tags/README.md) 后进入对应分片页面
- **按时间排序**：查看本页「最近更新」章节，了解最新添加的知识条目
- **全文搜索**：在项目根目录使用 `rg "关键词" docs/knowledge/` 进行全文搜索

### 如何维护

- **定期整理**：每月检查一次知识条目，更新过时内容，补充遗漏信息
- **标签规范化**：使用统一的标签命名，避免同义词分散（如 `powershell` 和 `ps`）
- **及时归档**：完成任务或解决问题后，及时将经验沉淀为知识条目
- **索引更新**：每次添加、修改或删除知识条目后，运行本脚本重新生成全部索引

---

*索引自动生成于 2026-12-14 14:42:18*
