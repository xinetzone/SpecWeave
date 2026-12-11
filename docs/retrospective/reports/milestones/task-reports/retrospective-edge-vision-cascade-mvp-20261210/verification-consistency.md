---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-edge-vision-cascade-mvp-20261210-verification-consistency"
title: "交叉一致性审查：15 章调研包的声明与实际对齐"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-cascade-mvp-20261210/verification-consistency.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md"
---

# 交叉一致性审查：15 章调研包的声明与实际对齐

> **为什么要做这一轮**：调研包从 6 章长到 15 章、事实从 26 条长到 87 条，是**分五轮增量写出来的**。
> 每一轮内部自洽，但**跨轮的声明会失效**——早章的结论被后章实测推翻却没回改、索引里的计数停在旧值、
> 新章没挂进 toctree。这类问题读稿几乎发现不了（你会记得"我上次写的是 GPU 打不过 CPU"），
> 但机器一跑就出来。

## 1. 审查方法与可复跑入口

六类机械检查 + 一轮人工数字对账（初版 4 类，2026-12-11 补第 5/6 类：索引声明区间、跨目录计数副本——这两类正是初版跑绿之后仍在漂移的面）：

```bash
python docs/retrospective/reports/milestones/task-reports/retrospective-edge-vision-cascade-mvp-20261210/audit-wiki-consistency.py
python .agents/scripts/docs-metadata/check-links.py --path docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki
```

| 检查 | 判据 | 为什么值得自动化 |
|---|---|---|
| toctree 覆盖 | `concepts/*.md` 全部出现在 `index.md` 的 toctree | 未收录 = Sphinx 不构建 = 读者永远到不了那一章 |
| 事实编号 | `F-xxx` 全包唯一且连续 | 重号会让"13 章 F-054"指到两个不同事实，引用即失效 |
| 章间链接 | `](NN-xxx.md)` 目标存在 | 拆章/改章名后最容易漏 |
| 章必备结构 | frontmatter + 「本章事实」小节 | 保证每章都能被事实表核验 |
| 索引声明区间 | 索引写的 `F-001～F-0NN` 与「当前 N 条」== 全包实际最大号/条数 | 编号唯一连续只保证「不重不漏」，不保证索引那句话还准 |
| 跨目录计数副本 | `apps/AGENTS.md` 与参考实现 README 的测试数互校，README 的测试文件数 == glob 实际 | 这些副本没有引用关系，只被抄写，改动不会互相提醒 |

人工对账：把索引摘要里的每个数字回查对应章节，重点是**同一指标在不同章出现多次**的情况。

## 2. 发现与处置（6 项，全部已修）

| # | 问题 | 类型 | 影响 | 处置 |
|---|---|---|---|---|
| 1 | 13 章事实编号 F-053~F-061 与 12 章**完全重号** | 编号冲突 | 跨章引用"F-054"歧义，等于 9 条事实无唯一 ID | 13 章改为 F-078~F-086（无外部引用，改动局部） |
| 2 | `index.md` 的 toctree 只到 12 章，**13/14/15 章是孤儿页** | 导航断链 | 新增三章在 Sphinx 构建中不出现，等于白写 | toctree 补三行 |
| 3 | 索引写「事实编号 F-001～F-026」 | 过期声明 | 低估 61 条事实，读者以为包只到 06 章 | 改为 F-001~F-087 并说明全局编号规则 |
| 4 | 索引写「pytest 51 项通过」 | 过期声明 | 与实际 142 项差 2.8 倍，可信度自伤 | 改为 142 通过 / 1 跳过 |
| 5 | 11 章「GPU 打不过 CPU int8」未标注已被 13 章推翻 | 结论失效 | 只读 11 章的读者会做出错误的选型决定 | 表格该行加"已被 13 章推翻"+ 正文注（保留原数字，说明前提是 torch eager） |
| 6 | 10 章 §6.3 把 8400 候选的 NMS 写成 ~0.5 ms | 折算错误 | 与 13 章实测 3.67 ms 差一个量级，P2 的真实代价被低估 9 倍 | 按 13 章斜率 0.437 ms/千候选重算：3.7 → ≈15 ms，并新增 F-087 记录折算 |

附带修正：
- 08/09 章的「GPU 未测（估算 10~25 ms）」已被实测替代 → 换成 8.72 ms（ORT-CUDA @640 b1）并指路 11/13 章。
- 14 章补口径提示：批处理长跑是 torch fp32（50.29 ms），11 章的 29.77 ms 是 fp16+CL 的可达值，**两者差 1.7 倍是 dtype 与"可达 vs 稳态"叠加，不是稳定性惩罚**。
- 10 章 §6.2 补口径提示：本表取最小值故比 07 章中位 14.55 ms 低 5%~8%。

## 3. 三条可迁移的规矩

1. **增量写长文档，必须配一个机械一致性检查**：编号唯一性、索引覆盖、链接目标这三样，人工每次都会漏。
   本轮四项检查全部脚本化，一次跑完 2 秒，现在作为交付前门禁。
2. **旧结论不许静默保留**：被推翻的判断要么删、要么就地标"已被 X 章推翻 + 前提是什么"。
   保留原数字有价值（它记录了 torch 路径的真实表现），但**前提条件必须写在数字旁边**，
   否则下一个人会把「torch eager 打不过」读成「GPU 打不过」。
3. **跨章比数字先对齐口径**：中位 / 最小值 / P95、fp32 / fp16、可达值 / 稳态值——同一个指标在
   三个口径下能差 2 倍。凡跨章引用数字，落笔时写清口径，比写完再解释便宜得多。

## 4. 复验结果

```
一致性巡检通过：industrial-inspection-cascade-wiki（6 类检查）
校验通过: 所有链接均有效                                # check-links.py exit 0
142 passed, 1 skipped                                  # apps/samples/qc-cascade-pytorch
```

事实台账：**87 条，无重号、无缺号**（F-001~F-087）。

## 5. 残留风险（未解决，如实登记）

| 风险 | 为什么还在 | 触发条件 |
|---|---|---|
| 编号是全局流水号，单章内不连续（10 章有 74~77 再跳 87） | 重排全包 87 条代价大于收益 | 若将来要做章内连续，需一次性重编并全文替换引用 |
| 索引摘要里的定性描述（如"被低估的一档"）无法机械校验 | 属判断而非事实 | 章内数字改动时需人工回读摘要 |
| 08/09 章仍有"未测"字样指向别的维度（如 int8 + TensorRT EP） | 确实未测 | 拿到目标机且装 TensorRT 后补测 |

## 关联

- 调研包：[15 章 wiki](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md)
- 上一轮：[GPU 路径复盘](../retrospective-edge-vision-gpu-path-20261210/README.md)
- 巡检脚本：[audit-wiki-consistency.py](audit-wiki-consistency.py)
