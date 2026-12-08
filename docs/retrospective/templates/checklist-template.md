---
type: Reference
id: "checklist-template"
title: "checklist.md 模板"
x-toml-ref: "../../../.meta/toml/docs/retrospective/templates/checklist-template.toml"
---

> **来源**：从 `docs/retrospective/knowledge-extraction.md` 四、可复用模板 拆分
> **更新**：2026-07-06 新增「小样本分析检查」类别（来源：retrospective-zhihu-637007780-analysis 行动项 A2）

# checklist.md 模板

````markdown
# Checklist

## {检查类别 1}
- [ ] {检查点 1}
- [ ] {检查点 2}

## {检查类别 2}
- [ ] {检查点 3}
- [ ] {检查点 4}

## 小样本分析检查（适用于外部内容分析任务）

> 当任务涉及外部内容获取与分析（如网页学习、文章分析、知识萃取）时必填此类别。
> 依据：[小样本分析方法论](../patterns/methodology-patterns/research-knowledge/small-sample-analysis-methodology.md)

### 样本量前置检查
- [ ] **样本量已评估**：内容获取完成后立即评估实际获取样本量 vs 预期样本总数
- [ ] **样本覆盖率已计算**：覆盖率 = 实际获取数 / 预期总数（如 3/23 = 13%）
- [ ] **降级规则已应用**：按下表选择对应的分析深度

| 样本量 | 系统性学习层 | 深度洞察层 | 知识萃取层 | 报告标注 |
|---|---|---|---|---|
| ≥ 10 | 全规格执行 | 全规格执行 | 全规格执行 | 无需标注 |
| 5-9 | 全规格执行 | 降级执行（共识标注"初步"） | 全规格执行 | 标注"样本中等" |
| 3-4 | 全规格执行 | 大幅降级（跳过共识/Top N） | 降级（标注"个案为主"） | 显著标注"分析受限" |
| < 3 | 仅信息结构 | 跳过 | 跳过 | 显著标注"样本严重不足" |

### 分析受限警告（样本量 < 10 时必填）
- [ ] **报告开头已包含分析受限警告块**：

```markdown
> ⚠️ **分析受限警告**
> 本报告基于 N 条回答分析（样本覆盖率 X%），分析结论的统计效力有限。
> - 系统性学习层：[全规格/降级/大幅降级]
> - 深度洞察层：[全规格/降级/跳过]
> - 知识萃取层：[全规格/降级/跳过]
> 建议结合其他信息源交叉验证关键结论。
```

- [ ] **降级维度已标注**：报告中所有降级执行的分析维度已显式标注（如"共识标注'初步'"、"个案为主"）
- [ ] **补充获取策略已评估**：样本严重不足（< 3）时，已评估是否可通过其他渠道补充样本

## 关联系统影响
- [ ] 检查是否需要同步更新 AGENTS.md（上下文路由表、角色索引、协作协议概要）
- [ ] 检查是否需要同步更新 .agents/ 下的相关规范文件
- [ ] 检查是否需要同步更新 `docs/tech/references/project-structure.md`（目录树、职责说明表）

## 验证
- [ ] 对 {N} 个目标执行检查，结果符合预期
- [ ] 小样本分析检查（如适用）：样本量、覆盖率、降级规则、警告块均已验证
````

> **关联模块**：
> - `patterns/methodology-patterns/creative-design/spec-driven-development.md`
> - `templates/spec-template.md`
> - `templates/tasks-template.md`
> - `patterns/methodology-patterns/research-knowledge/small-sample-analysis-methodology.md`（小样本分析检查类别依据）