---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-derivative-count-sync-20261210-index"
title: "派生计数副本同步复盘包 · 索引"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-derivative-count-sync-20261210/index.toml"
source: "README.md"
---

# 派生计数副本同步复盘包 · 索引

```{toctree}
:maxdepth: 1

README
facts
insights
```

## 阅读顺序

| 顺序 | 文件 | 读它回答什么 |
|---|---|---|
| 1 | [README.md](README.md) | 结论、五段产物、三处活体漂移、门禁记录 |
| 2 | [facts.md](facts.md) | 30 条可核验事实：交付规模 / 编号面 / 计数副本面 / 留痕 / 巡检覆盖 |
| 3 | [insights.md](insights.md) | 三条洞察：副本漂移速度 / 局部绿 / 结论留痕 |

## 关联产物

| 类型 | 位置 |
|---|---|
| Skill（本轮更新） | [skill-guidance-correction-propagation](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/skill-guidance-correction-propagation/SKILL.md) v1.1.0 |
| 模式（本轮沉淀） | [派生计数副本同步](../../../../patterns/methodology-patterns/derivative-count-copy-sync.md) `bp-derivative-count-copy-sync` |
| 上游对象 | [工业质检级联知识包](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md) · [参考实现](https://github.com/xinetzone/SpecWeave/blob/main/apps/samples/qc-cascade-pytorch/README.md) |
| 同一对象的前序包 | [测量纪律复盘](../retrospective-measurement-discipline-20261210/README.md) · [MVP 复盘](../retrospective-edge-vision-cascade-mvp-20261210/README.md) |

## 与相邻包的分工

| 包 | 管什么 | 边界 |
|---|---|---|
| 本包 | 派生数字在多副本之间怎么同步、怎么留痕、怎么让脚本看着 | 管「同一事实的多个副本」，不管取数本身 |
| 测量纪律包 | 一个数字凭什么叫可信（窗口资格、离散度、异质平均） | 管取数侧，不管抄写侧 |
| MVP 复盘包 | 级联方案的四道决策闸与行动项闭环 | 管方案选型，不管文档同步 |
