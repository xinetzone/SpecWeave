---
type: Reference
title: "项目知识库"
---

# 项目知识库

项目知识库的统一入口页。详细分类条目与标签检索已拆分到独立索引，避免根 README 持续膨胀。

- **总条目数**：691
- **分类数**：52
- **标签数**：1228

## 快速导航

| 顶层分类 | 条目数 | 入口 |
|----------|--------|------|
| ai | 55 | [ai](ai/README.md) |
| architecture | 1 | [architecture](_meta/categories/architecture.md) |
| business | 76 | [business](business/README.md) |
| dev | 259 | [dev](dev/README.md) |
| docs | 10 | [docs](_meta/categories/docs.md) |
| examples | 6 | [examples](_meta/categories/examples.md) |
| general | 1 | [general](general/README.md) |
| history | 13 | [history](_meta/categories/history.md) |
| humanities | 52 | [humanities](humanities/README.md) |
| knowledge | 98 | [knowledge](_meta/categories/knowledge.md) |
| media | 16 | [media](media/README.md) |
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
| [100 倍提示词 教程更新日志（log）](ai/ai-engineering/hundred-x-prompt/log.md) | 2026-12-15 | ai |
| [00 这是什么：一条把目标写成 100 倍的提示词](ai/ai-engineering/hundred-x-prompt/concepts/00-what-is-it.md) | 2026-12-15 | ai |
| [01 为什么有效：目标量级改变思考层级](ai/ai-engineering/hundred-x-prompt/concepts/01-target-level.md) | 2026-12-15 | ai |
| [02 模板拆解：四句话各管什么](ai/ai-engineering/hundred-x-prompt/concepts/02-prompt-anatomy.md) | 2026-12-15 | ai |
| [03 模型分工：探索、验证、实现三种角色](ai/ai-engineering/hundred-x-prompt/concepts/03-model-portfolio.md) | 2026-12-15 | ai |
| [04 验证协议：幻觉能处理，提不出方向才无解](ai/ai-engineering/hundred-x-prompt/concepts/04-verification-protocol.md) | 2026-12-15 | ai |
| [05 边界与反模式：什么时候别用这套方法](ai/ai-engineering/hundred-x-prompt/concepts/05-boundaries-and-antipatterns.md) | 2026-12-15 | ai |
| [06 迁移：从代码优化到「先许愿，后估值」](ai/ai-engineering/hundred-x-prompt/concepts/06-beyond-code.md) | 2026-12-15 | ai |
| [示例 01 写一份可验证的 100 倍简报](ai/ai-engineering/hundred-x-prompt/examples/01-write-a-100x-brief.md) | 2026-12-15 | ai |
| [示例 02 一次独立验证的完整走法](ai/ai-engineering/hundred-x-prompt/examples/02-verification-session.md) | 2026-12-15 | ai |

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

*索引自动生成于 2026-12-15 14:06:58*
