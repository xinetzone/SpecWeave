---
type: Reference
title: "项目知识库"
---

# 项目知识库

项目知识库的统一入口页。详细分类条目与标签检索已拆分到独立索引，避免根 README 持续膨胀。

- **总条目数**：506
- **分类数**：40
- **标签数**：1005

## 快速导航

| 顶层分类 | 条目数 | 入口 |
|----------|--------|------|
| ai | 25 | [ai](_meta/categories/ai.md) |
| architecture | 1 | [architecture](_meta/categories/architecture.md) |
| business | 51 | [business](_meta/categories/business.md) |
| dev | 234 | [dev](_meta/categories/dev.md) |
| docs | 10 | [docs](_meta/categories/docs.md) |
| examples | 6 | [examples](_meta/categories/examples.md) |
| history | 13 | [history](_meta/categories/history.md) |
| humanities | 17 | [humanities](_meta/categories/humanities.md) |
| knowledge | 43 | [knowledge](_meta/categories/knowledge.md) |
| media | 10 | [media](_meta/categories/media.md) |
| monetization-direction | 10 | [monetization-direction](_meta/categories/monetization-direction.md) |
| practice | 69 | [practice](_meta/categories/practice.md) |
| research | 1 | [research](_meta/categories/research.md) |
| standards | 1 | [standards](_meta/categories/standards.md) |
| systems | 14 | [systems](_meta/categories/systems.md) |
| unknown | 1 | [unknown](_meta/categories/unknown.md) |

## 辅助索引

- [分类总索引](_meta/category-index.md)：查看全部分类及条目摘要
- [标签索引](_meta/tags/README.md)：按关键词标签分片检索

## 最近更新

| 标题 | 日期 | 分类 |
|------|------|------|
| [生成日志与已知缺口](business/platform/ai-workspace-tools-wiki/log.md) | 2026-11-28 | platform |
| [00 行业全景与名称辨误（2026-11 时点）](business/platform/ai-workspace-tools-wiki/concepts/00-landscape.md) | 2026-11-28 | platform |
| [01 Trae 使用教程：AI 开发一体化平台的场景与上手](business/platform/ai-workspace-tools-wiki/concepts/01-trae-usage.md) | 2026-11-28 | platform |
| [02 豆包电脑版使用教程：桌面 AI 助手的场景与上手](business/platform/ai-workspace-tools-wiki/concepts/02-doubao-desktop-usage.md) | 2026-11-28 | platform |
| [03 飞书豆包工作使用教程：企业协作入口的场景与上手](business/platform/ai-workspace-tools-wiki/concepts/03-lark-doubao-work-usage.md) | 2026-11-28 | platform |
| [04 WorkBuddy 使用教程：腾讯桌面 Agent 工作台的场景与上手](business/platform/ai-workspace-tools-wiki/concepts/04-workbuddy-usage.md) | 2026-11-28 | platform |
| [05 工具选择方案：场景-生态双轴选型法与决策树](business/platform/ai-workspace-tools-wiki/concepts/05-selection-playbook.md) | 2026-11-28 | platform |
| [06 可迁移模式与 8 条反模式](business/platform/ai-workspace-tools-wiki/concepts/06-patterns-antipatterns.md) | 2026-11-28 | platform |
| [V 对抗审查记录（四视角 8 条攻击意见）](business/platform/ai-workspace-tools-wiki/references/adversarial-review.md) | 2026-11-28 | platform |
| [编号事实台账（F-001～F-047）](business/platform/ai-workspace-tools-wiki/references/facts.md) | 2026-11-28 | platform |

## 相关资源

### 回溯报告

- [双体系引用收敛台账（ACT-5）](../retrospective/cross-reference-ledger.md)
- [🔄 复盘与模式库](../retrospective/index.md)
- [变更日志](../retrospective/log.md)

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

*索引自动生成于 2026-11-30 09:48:06*
