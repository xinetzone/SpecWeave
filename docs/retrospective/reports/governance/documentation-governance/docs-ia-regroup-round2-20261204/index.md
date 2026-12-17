---
id: "docs-ia-regroup-round2-20261204"
title: "docs 文档中心第二轮复盘：四分组重构与跨期漂移报告"
description: "按 cross-period-retro-drift 五态法复测 F-001~F-036，落地 reports 四组物理归并、顶层空壳合并、articles 导航与分类门禁升级；修正不可达口径，记录批量链接/镜像修复的失败与恢复"
type: "retrospective"
date: 2026-12-04
status: stable
tags: [retrospective, documentation-governance, information-architecture, drift-audit, reports-regrouping]
source: "seven-concepts 第二轮编排（R→I→A→V）+ cross-period-retro-drift，session sc-20261204-docs-ia-round2"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/governance/documentation-governance/docs-ia-regroup-round2-20261204/index.toml"
related_reports:
  - "docs-ia-regroup-20261204/index.md"
---

# docs 文档中心第二轮复盘：四分组重构与跨期漂移报告

> **方法**：先冻结上一轮 [F-001～F-036](../docs-ia-regroup-20261204/index.md#2-r-事实采集g1--无因果词可机械复核)，同口径复测，再执行已确认的物理四组归并与顶层空壳合并。
> **边界**：保留所有报告正文；冲突重复版移入 `archives/duplicates/`；历史存量断链不做一次性内容清账；未提交、未推送。

## 1. 结论摘要

1. `reports/` 一级目录从 **21 个平级分类**收敛为 **4 个读者任务组**：`milestones`、`governance`、`engineering`、`research`；原分类完整保留为组内二级目录，报告 URL 路径增加一层。
2. 顶层从 **9 个目录 + 2 个根文件**收敛为 **4 个主入口**：`tech`、`knowledge`、`retrospective`、`articles`；`general`、`refactor`、`topics`、`templates` 并入知识库，`superpowers` 进入历史归档。
3. **指标勘误**：上轮“472 篇不可达=导航债务”不成立。本轮拆分后，471 篇不可达中 **470 篇是 README、章节页、task 输出等支撑文件，真正未挂载的入口 `index.md` 只有 1 个**。后续导航治理应只统计 `index.md` 入口，不再把过程文件当作未挂载页面。
4. 链接迁移经历“只修目标移动的链接 → 补修被移动文件出链 → 以 HEAD 归因清零回归”三遍；最终 304 条正文断链均为 HEAD 存量，**本轮新增回归 0**。
5. 执行中两次批量脚本缺陷（单引号 frontmatter 被误改写、按重名猜测镜像）造成额外返工，均已从 HEAD 恢复；教训已写入 Skill 的 Gotchas。

## 2. 跨期漂移表（基线 F-001～F-036）

> 态：✅已闭环 / ◻️未闭环 / 🔴反向漂移 / 🟡未复测 / ⚪已消解 / 📝基线勘误。
> “原值”保留上轮记录，不因本轮发现口径错误而改写。

| 编号 | 原判据摘要 | 原值 | 本轮现值 | 漂移态 | 证据/备注 |
|---|---|---|---|---|---|
| F-001 | 全站 md 数 / 字节 | 4,449 / 40.6 MB | 4,456 / 38.7 MB | ◻️未闭环（增长） | 新增报告与索引；字节统计改为 UTF-8 文本，口径略异 |
| F-002 | 顶层分布 | retro 3,669 等 9 组 | retro 3,676、knowledge 685、tech 49；其余顶层目录已消失 | ✅已闭环 | 顶层收敛为 tech/knowledge/retrospective/articles |
| F-003 | retro 子目录 | reports 2,418、archives 211 | reports 2,184、archives 452 | ◻️未闭环（结构变化） | reports 减少是因计数层级变化，非删除；archives 增加为 runs/duplicates/legacy |
| F-004 | reports 一级分类数 | 23 | 4 组、21 个组内分类 | ✅已闭环 | `check-report-categorization.py` 双层白名单通过 |
| F-005 | reports 根扁平报告 | 37（含 index/log） | 0（仅 index/log） | ✅已闭环 | 上轮已完成，本轮保持 |
| F-006 | bug-fix/bugfix 双目录 | 各 20 篇 | 仅 engineering/bug-fix 31 篇 | ✅已闭环 | bugfix 不存在 |
| F-007 | 根 toctree 同时列 bug-fix/bugfix | 是 | 否 | ✅已闭环 | reports/index 只列四组 |
| F-008 | patterns 分类计数 | 976 | 976，七类不变 | ⚪稳定 | 本轮未移动模式库 |
| F-009 | knowledge 分类计数 | dev 280 等 | dev 280 等 + general/refactor/design-insights 新子区 | ◻️未闭环（扩展） | 原七组不变，新增归并板块 |
| F-010 | dev/tech 21 主题、openkylin 31 | 21 / 31 | 未逐项复测 | 🟡未复测 | 与本轮重构无直接路径关系 |
| F-011 | index/README 数量 | 654 / 505 | 661 / 505 | ◻️未闭环（增长） | 新增分组与归档索引 7 个 |
| F-012 | 无 index 的含 md 目录数 | 60（截断值） | 110 | 📝基线勘误 | 上轮脚本只输出前 30/60 条，60 不是全量；本轮全量 110，其中多数为报告内部章节目录，不应强制 index；债务保留 |
| F-013 | frontmatter 覆盖 | id 3,081 等 | id 3,007、title 3,246、source 2,970 | 📝口径差异 | 解析器与字段格式变化导致波动，不作为内容资产增减依据 |
| F-014 | BFS 不可达 | 472（10.6%） | 471（10.6%） | 📝口径勘误 | 仅 1 个是 index 入口，470 个为支撑文件 |
| F-015 | 不可达分布 | reports 248、archives 193 | archives 231、reports 214 | ◻️未闭环（构成变化） | 归档内部支撑文件增加；真正入口仅 1 个 |
| F-016 | articles 未挂根 toctree | 是 | 否 | ✅已闭环 | 新增 articles/index.md 并挂入根 toctree |
| F-017 | 顶层体量失衡 | retro 82.5% | retro 仍约 82.5% | ◻️未闭环 | 四组只改变 reports 内部，不改变 retro 占比 |
| F-018 | topics/travel 两篇游记错位 | 2 篇 | 迁至 knowledge/humanities/design-insights/travel | ✅已闭环（位置）/ 语义保留 | 未删除个人内容，仅随板块归并 |
| F-019 | 任一标记文件目录/覆盖 md | 243 / 1,233 | 243 / 1,233 | ⚪稳定 | 本轮未清理有引用产物 |
| F-020 | 三件套 171、insight-only 40 | 171 / 40 | 171 / 40 | ⚪稳定 | 同口径复现 |
| F-021 | 严格孤儿产物 43 / 234 | 43 / 234 | 0 待迁移；已归档 43 | ✅已闭环 | 归档区已排除在 plan 候选外 |
| F-022 | 189 个有入站产物目录 / 495 条引用 | 189 / 495 | 189 / 旧口径 816（含跨组链接重算影响） | ◻️未闭环 | 本轮未迁移；引用数受路径重写与归属算法影响，下轮需重建反向索引后再作基线 |
| F-023 | 高频产物文件名 | 240/189/185 | 240/189/185 | ⚪稳定 | 仍是过程留痕主体 |
| F-024 | refactor 根绝对链接失效 | 是 | 原文件已迁移至 knowledge/practice/refactor；绝对链接仍需按新位置清理 | ◻️未闭环 | 该绝对路径原本即失效；本轮未扩范围修历史正文 |
| F-025 | docs-as-product 未挂载页 | 410 | 未复跑全量 | 🟡未复测 | 本轮改用更精确的 index-only BFS 口径 |
| F-026 | 上轮执行前 docs 干净 | 0 项 | 本轮开始前仅有其他会话 4 个根治理文件改动 | 📝环境差异 | 未触碰这些文件 |
| F-027 | 43 目录 / 234 篇入 runs + 6 分类索引 | 已执行 | runs 241 md、6 分类索引 | ✅已闭环 | 本轮保持 |
| F-028 | bugfix 3 目录并入 bug-fix | 已执行 | 无回潮 | ✅已闭环 | 门禁新增旧平级目录阻断 |
| F-029 | 上轮断链 769→247 | 247 | 本轮 HEAD 存量 304（范围排除 _build） | 📝口径差异 | 检查范围与文件数不同；逐项回归审计为 0 |
| F-030 | 上轮不可达 476、并行分类 0 | 476 / 0 | 471 / 0 | ✅已闭环（并行分类） | 不可达口径勘误见 F-014，入口级债务仅 1 个 |
| F-031 | Skill 质量门 100、登记 0 漂移 | 100 | 本轮修改脚本后未复跑全量登记 | 🟡未复测 | 报告提交前补跑质量门与相关测试 |
| F-032 | vendor skill-creator 未检出 | false | false | ◻️未闭环 | 子模块仍未补齐 |
| F-033 | docs 外 75 文件 / 483 处引用产物 | 75 / 483 | 未复测 | 🟡未复测 | 本轮链接重写覆盖 .agents/.trae/apps，但未重新统计全部外部引用 |
| F-034 | 35 个扁平报告、17 个有入站 | 已归类 | 无回流 | ✅已闭环 | 根目录保持干净 |
| F-035 | 35 报告入 13 分类、10 镜像随迁 | 已执行 | 本轮随四组再次迁移 | ✅已闭环 | 新位置见 §3 |
| F-036 | 13 目标索引 toctree 0 未解析 | 0 | 新四组与分类索引 0 未解析 | ✅已闭环 | 全站剩余 21 条均为 knowledge/dev/tech 历史缺失 |

**机械核验**：基线 36 项全部在表，每行唯一主态；计数为 ✅14、◻️/未闭环 9、📝5、🟡4、⚪4，合计 36。

## 3. 本轮新增事实（N-001～N-012）

| # | 事实 | 证据 |
|---|------|------|
| N-001 | 四组 md 数：milestones 427、governance 459、engineering 274、research 1,016 | 递归计数（含组索引） |
| N-002 | 原 `concepts/milestone` 整体迁入 milestones；competitive/adversarial/knowledge 分别并入 research 对应分类 | 迁移映射 |
| N-003 | 发现 1 份 competitive、2 份 adversarial、2 份 knowledge 同源重复文件/目录 | 同名冲突与内容比对 |
| N-004 | 重复版本未删除，归入 `archives/duplicates/<类型>-duplicates/`，主分类保留唯一入口 | archives/duplicates 索引 |
| N-005 | `templates` 4 篇模板并入 `knowledge/practice/templates`，README 说明页保留 | toctree 新增 4 条 |
| N-006 | `superpowers` 17 篇迁入 `archives/legacy/superpowers` | plans/specs 历史材料 |
| N-007 | 根导航只保留 articles/knowledge/retrospective/tech/log | docs/index.md |
| N-008 | 分类门禁新增 `CATEGORY_GROUPS` 双层白名单、错误分组检测、旧平级目录阻断；4 项 pytest 全绿 | test_check_report_categorization.py |
| N-009 | 1,271 个 Git rename 对被识别；实际另有未跟踪目录通过普通 move 迁移 | git diff --cached -M |
| N-010 | 链接修复累计改写数百文件；最终当前失效 304，HEAD 旧路径回归审计 0 | check-links + 审计脚本 |
| N-011 | 全站 toctree 3,585 条，未解析 21 条，全部位于 `knowledge/dev/tech/index.md` 的历史缺页 | toctree 全量解析 |
| N-012 | 不可达入口仅 1 个：`reports/governance/project-governance/retrospective-specs-garden-review-20260904/index.md`；470 个为支撑文件 | scan diagnose 新字段 |

## 4. I 洞察（G2 四元组）

### I-2.1 分类收敛必须同时改“文件系统、导航、门禁”三个面

- **现象**：只移动目录后，旧 `reports/index.md` 仍按平级 toctree 引用，分类检查器也把四组判为违规。
- **根因**：IA 有三个投影面——磁盘层级、Sphinx 导航、治理白名单；上轮只改了前两个面的一部分。
- **影响**：若不同步门禁，下一次 CI 会把合法结构判为错误，规则与现实互相否定。
- **建议**：以后任何一级 IA 调整，必须同批提交 `CATEGORY_GROUPS`、分组 index、根 toctree、迁移映射与测试。

### I-2.2 迁移脚本必须以 HEAD 事实为锚，不能以“当前路径存在”或“文件名唯一”为锚

- **现象**：按重名匹配 `README.toml` 会把报告回指到 `tech/standards/README.toml`；单引号 frontmatter 被双引号正则改写后产生 134 个名为 `x-toml-ref` 的伪镜像。
- **根因**：移动后大量路径暂时失效，“存在性”不能证明语义正确；通用文件名在全库有数百个同名项。
- **影响**：错误回指比缺失回指更危险——它能通过存在性检查，却把溯源指向无关文档。
- **建议**：批量迁移只接受三类证据：HEAD 原始相对路径、确定的目录前缀映射、当前文档的新目录对应镜像；禁止跨目录按 basename 猜测。脚本需先在小样本验证单/双引号与列表格式。

### I-2.3 “不可达率”必须按读者入口与支撑文件分层

- **现象**：471 篇不可达看似严重，实际只有 1 个 `index.md`。
- **根因**：BFS 沿链接遍历，报告内部的 `README.md`、`facts.md`、task 输出通常只被自身 index 以 toctree 挂载，而 BFS 对部分 toctree/相对链接解析不完整；这些文件本就不需要出现在全局链接图。
- **影响**：把 470 个支撑文件当成导航债务，会诱导批量追加无意义的全站 toctree，制造新的噪音。
- **建议**：核心指标改为 `unreachable_index_pages`；支撑文件只在“所属报告目录本身不可达”时才需要治理。

### I-2.4 物理分组只是 IA 的第一层，报告发现仍依赖组内标签

- **现象**：research 组 1,016 篇，占全部报告近一半；insight-extraction 与 competitive-analysis 仍按方法/主题混放。
- **根因**：四组按读者任务划分，但组内保留了历史形成的方法轴与主题轴。
- **影响**：进入 research 后仍需理解多个历史分类名，长期看会重新长出平级同义目录。
- **建议**：下一轮以 frontmatter 的 `type/topic` 做二级标签导航，不再新增物理一级分类；先对 research 做专题索引试点。

## 5. V 对抗审查

| 视角 | 攻击 | 修正 |
|---|---|---|
| 魔鬼代言人 | “四组只是把 21 个乱目录装进 4 个大筐，URL 全变，收益是否抵得过链接返工？” | 承认物理迁移成本高；保留分类层、重复份与完整映射，并把门禁固化，避免再次扁平化。报告不宣称发现效率已提升，需后续用检索/点击数据验证 |
| 新人 | “旧链接还能打开吗？重复报告哪个是主版本？” | 全量重算正文与 frontmatter；重复份 index 明确“非主入口”；旧 URL 不提供重定向，已在风险中登记 |
| 维护者 | “304 条存量断链是否被故意忽略？” | 用 HEAD 旧路径逐项审计，本轮回归 0；存量按历史债务登记，不混入本次结构提交 |
| 未来 | “下一轮又新增第五组怎么办？” | 四组写入 `CATEGORY_GROUPS` 与 pytest；新增组必须修改契约与测试，不允许直接在 reports 根建目录 |
| 审计者 | “F-012 的 60 与 110 是否说明本轮制造了 50 个无索引目录？” | 基线勘误：上轮输出本身截断，60 不是全量；新增索引只会减少无 index 目录，不可能增加 50 个 |

## 6. 剩余债务

| # | 债务 | 建议 |
|---|---|---|
| R2-D1 | 304 条 HEAD 存量正文断链、约 193 个 HEAD 本就缺失的 x-toml-ref | 按目录分批清账，不与 IA 迁移混提 |
| R2-D2 | `knowledge/dev/tech/index.md` 21 条 toctree 指向不存在页面 | 核对是否漏迁/漏提交；补页或删条目 |
| R2-D3 | 110 个无 index 的含 md 目录 | 只对“读者入口目录”补 index；报告内部章节目录不强制 |
| R2-D4 | 189 个有入站产物目录仍在 reports 阅读面 | 建反向引用索引后分批迁入 archives/runs |
| R2-D5 | research 组 1,016 篇、方法/主题轴混用 | 用 frontmatter 标签做二级导航，停止新增物理分类 |
| R2-D6 | 旧 URL 无重定向 | 若站点有外部收藏/SEO 要求，评估 Sphinx 重定向页 |
| R2-D7 | vendor skill-creator 仍未检出 | 子模块补齐后复核 Skill |

## 7. 复跑命令

```powershell
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py diagnose --path docs --json
python .agents/scripts/retro-methodology/check-report-categorization.py
python -m pytest .agents/scripts/tests/checks/test_check_report_categorization.py -q
python .agents/scripts/docs-metadata/check-links.py --path docs --exclude _build .venv __pycache__ --check-frontmatter-paths
```

## 8. 关联

- 上一轮：[docs 文档中心全面复盘与分组重组报告](../docs-ia-regroup-20261204/index.md)
- Skill：[docs-ia-regroup-cmd](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/docs-ia-regroup-cmd/SKILL.md)
- 分类契约：[check-report-categorization.py](https://github.com/xinetzone/SpecWeave/blob/main/.agents/scripts/retro-methodology/check-report-categorization.py)
