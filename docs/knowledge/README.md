---
type: Reference
title: "项目知识库"
---

# 项目知识库

项目知识库的统一入口页。详细分类条目与标签检索已拆分到独立索引，避免根 README 持续膨胀。

- **总条目数**：563
- **分类数**：29
- **标签数**：960

## 快速导航

| 顶层分类 | 条目数 | 入口 |
|----------|--------|------|
| architecture | 1 | [architecture](categories/architecture.md) |
| best-practices | 49 | [best-practices](best-practices/README.md) |
| cake-cutting-rule | 7 | [cake-cutting-rule](categories/cake-cutting-rule.md) |
| decisions | 6 | [decisions](decisions/README.md) |
| docs | 10 | [docs](categories/docs.md) |
| examples | 6 | [examples](categories/examples.md) |
| generative-media-pipeline | 6 | [generative-media-pipeline](categories/generative-media-pipeline.md) |
| history | 17 | [history](categories/history.md) |
| hongguo-duanju-monetization | 6 | [hongguo-duanju-monetization](categories/hongguo-duanju-monetization.md) |
| knowledge | 48 | [knowledge](categories/knowledge.md) |
| mindfulness-positivity | 6 | [mindfulness-positivity](categories/mindfulness-positivity.md) |
| monetization-direction | 11 | [monetization-direction](categories/monetization-direction.md) |
| operations | 26 | [operations](operations/README.md) |
| platform | 1 | [platform](categories/platform.md) |
| research | 1 | [research](categories/research.md) |
| short-video-skills | 6 | [short-video-skills](categories/short-video-skills.md) |
| social-relations | 1 | [social-relations](categories/social-relations.md) |
| standards | 1 | [standards](categories/standards.md) |
| tech | 99 | [tech](tech/README.md) |
| troubleshooting | 4 | [troubleshooting](troubleshooting/README.md) |
| unknown | 244 | [unknown](categories/unknown.md) |
| what-is-life | 7 | [what-is-life](categories/what-is-life.md) |

## 辅助索引

- [分类总索引](category-index.md)：查看全部分类及条目摘要
- [标签索引](tags/README.md)：按关键词标签分片检索

## 最近更新

| 标题 | 日期 | 分类 |
|------|------|------|
| [fast-anything：只把最慢的 5% 改写成 Rust（OKF 教程）](tech/fast-anything-wiki/index.md) | 2026-11-27 | tech |
| [fast-anything 知识包生成日志](tech/fast-anything-wiki/log.md) | 2026-11-27 | tech |
| [01 定位与机制：为什么只改 5% 也能快 116 倍](tech/fast-anything-wiki/concepts/01-positioning-and-mechanism.md) | 2026-11-27 | tech |
| [02 七段流水线：从 scan 到 report 的完整操作](tech/fast-anything-wiki/concepts/02-pipeline-and-commands.md) | 2026-11-27 | tech |
| [03 等价性验证与可逆启用：500 条真实调用的裁判](tech/fast-anything-wiki/concepts/03-verification-and-reversibility.md) | 2026-11-27 | tech |
| [04 语言矩阵：十种语言的绑定、profiling 与可移植边界](tech/fast-anything-wiki/concepts/04-language-matrix.md) | 2026-11-27 | tech |
| [05 配方与避坑：三类场景、八条反模式与选型决策树](tech/fast-anything-wiki/concepts/05-recipes-and-pitfalls.md) | 2026-11-27 | tech |
| [V 阶段对抗审查记录：8 条攻击与回归处置](tech/fast-anything-wiki/references/adversarial-review.md) | 2026-11-27 | tech |
| [信源台账（S01～S10）](tech/fast-anything-wiki/references/source-inventory.md) | 2026-11-27 | tech |
| [P0 核验报告：源文 12 项声明的逐条裁定](tech/fast-anything-wiki/references/verification.md) | 2026-11-27 | tech |

## 相关资源

### 回溯报告

- [双体系引用收敛台账（ACT-5）](../retrospective/cross-reference-ledger.md)
- [🔄 复盘与模式库](../retrospective/index.md)
- [变更日志](../retrospective/log.md)

## 使用指南

### 如何添加知识条目

1. 在 `docs/knowledge/` 下选择对应的分类目录（如 `operations/`、`learning/` 等）
2. 复制 `template.md` 作为模板，创建新的 `.md` 文件
3. 填写 YAML frontmatter 元数据（标题、分类、标签、日期、摘要等）
4. 在正文中按照模板结构编写内容
5. 运行 `python scripts/generate_index.py` 重新生成入口页、分类索引与标签分片

### 如何检索

- **按分类入口**：优先使用上方「快速导航」进入各主题 README
- **按全部分类**：打开 [分类总索引](category-index.md) 查看所有分类及摘要
- **按标签检索**：打开 [标签索引](tags/README.md) 后进入对应分片页面
- **按时间排序**：查看本页「最近更新」章节，了解最新添加的知识条目
- **全文搜索**：在项目根目录使用 `rg "关键词" docs/knowledge/` 进行全文搜索

### 如何维护

- **定期整理**：每月检查一次知识条目，更新过时内容，补充遗漏信息
- **标签规范化**：使用统一的标签命名，避免同义词分散（如 `powershell` 和 `ps`）
- **及时归档**：完成任务或解决问题后，及时将经验沉淀为知识条目
- **索引更新**：每次添加、修改或删除知识条目后，运行本脚本重新生成全部索引

---

*索引自动生成于 2026-11-27 08:14:50*
