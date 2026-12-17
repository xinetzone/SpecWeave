---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-derivative-count-sync-20261210"
title: "复盘：同一个数字被抄了三次——派生计数副本的同步治理"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-derivative-count-sync-20261210/README.toml"
source: "facts.md"
---

# 复盘：同一个数字被抄了三次

> 固定链路 **R→I→K→P→M** 的产物包。对象：2026-12-09 ~ 2026-12-10 工业质检两段级联 MVP 全过程中，派生数字（事实条数、测试数、文件数、NMS 折算值）在**多份手写副本**之间的同步动作与当前状态。

## 1. 一句话结论

**派生数字的正确率上限由「副本数量 × 实测更新频率」决定，与作者改得多仔细无关。** 本过程中测试数在一天内出现 8 个取值、位于至少 3 处手写副本；其中「147」那次是主动同步且当时正确，数小时后仍差 5 项。巡检脚本报绿只覆盖它被设计时想到的 4 类，另外 3 处漂移同时在跑。

## 2. 五段产物

| 段 | 产物 | 门禁 |
|---|---|---|
| **R** | [facts.md](facts.md) —— 33 条编号事实（F-001~F-033），6 节：交付规模 / 事实编号面 / 计数副本面 / 派生数字与结论留痕 / 巡检覆盖 | G1 ✅ 无因果词、编号连续、每条带来源 |
| **I** | [insights.md](insights.md) —— 3 条四元组洞察（副本漂移速度 / 局部绿 / 结论留痕） | G2 ✅ 四元组齐全、维度不重叠 |
| **K** | [skill-guidance-correction-propagation](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/skill-guidance-correction-propagation/SKILL.md) **v1.0.0 → v1.1.0** | G3 ✅ 质量门 100/100（32 项）、链接门 0 断链 |
| **P** | 本文件 + [index.md](index.md) + 4 份 TOML 镜像 | 计数一致 ✅ 33 条事实 / 3 条洞察 / v1.1.0 三处一致 |
| **M** | [派生计数副本同步](../../../../patterns/methodology-patterns/derivative-count-copy-sync.md) `bp-derivative-count-copy-sync` | G3 ✅ 4 步 + 5 反模式 + 5 项检验 + 4 域迁移 |

## 3. 为什么 K 是 update 而不是新建

先做三根查重，命中两个近邻：`skill-guidance-correction-propagation`（口径纠错传播，已有「一条事实全部耦合面」+「按依赖顺序修补」+「门禁归因」框架）与 `cross-period-retro-drift`（跨期台账漂移对标）。

缺口正好是框架里没有的那一块：**数字型耦合面没有引用关系**——索引里的「87 条」不指向事实台账，路由表的「147 项」不指向 `pytest` 输出，它只是被抄了一份。新建 Skill 会产生第二份会各自漂移的真相，因此按 update 处理，把这一块嵌进既有框架：

1. **§1.1 派生数字是第二类耦合面** —— 规则型问「谁在教这条规则」，数字型问「谁抄了这份统计」。
2. **§2.5 副本表四列 + 三个动作** —— 单点声明优先 / 登记副本位置 / 派生值连系数一起登记。
3. **§3 留痕不替换** —— 旧判断被推翻时加「已被 X 推翻」并保留原句，别删。
4. **§5.5 把这次的漂移类纳入巡检脚本** —— 宣布闭环前先问「这类漂移有脚本看着吗」。

## 4. 本轮现场实测的三处活体漂移（2026-12-11 已修）

| # | 副本位置 | 声明值 | 实测值 | 差 |
|---|---|---|---|---|
| 1 | `docs/knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md` L33 | 「F-001～F-087……87 条」 | 96 条 / 最大 F-096 | 9 条 / 9 号 |
| 2 | `apps/AGENTS.md` L80 | 「pytest 147 项通过、1 项跳过」 | 152 passed / 1 skipped（收集 153） | 5 项 |
| 3 | `apps/samples/qc-cascade-pytorch/README.md` L50 | 「tests/ # 11 个测试文件」 | 17 个 `test_*.py` | 6 个 |

**处置（2026-12-11 获授权后执行）**：三处全部对齐到权威命令输出——索引改为 F-001~F-096 / 96 条；`apps/AGENTS.md` 改为「pytest 153 项中 152 项通过、1 项跳过」；参考实现 README 改为 17 个测试文件，并把用法行的测试数与「共 **N 项**」一并更新为 153（152 通过 / 1 跳过）。
首版实测的 `51 passed` 一句**保留并标注为历史锚点**，按 I-3「留痕不替换」处理。

**巡检扩项**：`audit-wiki-consistency.py` 由 4 类扩到 6 类——第 5 类校验索引声明区间与全包实际最大号/条数，第 6 类校验跨目录计数副本（路由表与 README 测试数互校、README 测试文件数与 glob 比对）。三类缺陷各用一份临时副本做破坏性探针，确认脚本按预期报红；不带 `--pytest` 时保持秒级门禁。

## 5. 门禁与计数一致性

```text
check-skill-quality  skill-guidance-correction-propagation: 100/100（32 项通过）  exit 0
check-links          --check-frontmatter-paths: 0 断链                          exit 0
事实台账             F-001~F-033，33 条，编号连续无缺号                          ✅
洞察                 3 条，均引 F 编号 + 反常识 + 行动                           ✅
四处登记             README 行 v1.1.0 / 02-skills 触发词 +3 / CHANGELOG v1.100 / TOML version 1.1  ✅
```

计数一致性：`33 条事实`、`3 条洞察`、`v1.1.0`、`100 分` 四个数字在本文件、facts.md、insights.md、SKILL.md、CHANGELOG v1.100、README 表行、TOML 镜像中逐处核对。

## 6. 未验证项

| 项 | 状态 |
|---|---|
| 三处活体漂移的修复 | 未执行（本轮不扩大范围，等授权） |
| 巡检脚本扩项（把「上界/计数副本」写成检查） | 未执行（属脚本行为变更，需单独授权） |
| 副本数压到 1 的改造（改用脚本生成计数） | 未执行（方案级改动，需评估影响面） |
| 模式升级 L2 | 单案例，标 L1-draft |
