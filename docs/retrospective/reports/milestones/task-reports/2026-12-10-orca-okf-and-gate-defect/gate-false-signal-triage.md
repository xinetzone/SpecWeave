---
id: "retro-20261210-orca-okf-and-gate-defect-extraction"
title: "E 阶段：门禁假信号分诊 skill 萃取"
scope: "task"
type: "extraction"
source: "seven-concepts-cmd 场景1 里程碑复盘的 E 阶段，来源为 index.md 三条洞察"
related_patterns: []
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/2026-12-10-orca-okf-and-gate-defect/gate-false-signal-triage.toml"
---

# E 阶段：门禁假信号分诊 skill 萃取

> **产出**：`.agents/skills/gate-false-signal-triage/`（执行时的本地镜像路径不入库）
> **质量门**：`check-skill-quality.py` 100/100，32 项全 PASS
> **脚本验证**：`scripts/triage_gate_warnings.py` 已实跑，输出与手工测量一致

## 1. 为什么萃取这个 skill

本次会话最有复用价值的不是「怎么做 OKF wiki」，而是**一个差点被执行的动作**：

> 上一轮我提议「顺手把 `<私域输出目录>` 里那批 bundle 的 frontmatter 补齐到 0 警告」。

这个提议看起来合理（门禁红着、修复是收敛动作），实际会**在入库的 `.meta/toml/` 下建 232 个私域内容镜像**——为一个零入库目录把私域路径写进公开仓库。

它被推翻的过程包含三个可复用的判断：

| 判断 | 若无此判断的后果 |
|------|----------------|
| 先判目录入库性质 | 在零入库目录上执行入库动作，制造违规 |
| 不信任门禁输出的字段值 | 把 50 个合规文件改错 |
| 区分「口径不匹配」与 bug | 把 73 个正确字段删掉 |

这三判断此前散落在会话里，没有 skill 覆盖——`ci-gate-effectiveness-audit` 查的是「门禁存在但不生效」，与「门禁生效但报假信号」是不同问题。

## 2. skill 构成

| 文件 | 内容 | 行数 |
|------|------|------|
| `SKILL.md` | 五步分诊法 + 三种高代价误判 + Gotchas + 安全清单 + 相邻技能边界 | 159 |
| `scripts/triage_gate_warnings.py` | 只读分诊脚本：独立复算 + 三类归因 + 计数边界输出 | 190 |
| `references/verified-case-20261210.md` | 完整实证：578 条 title 告警 91% 真 / 8% 误读；112 条 source 告警 65% 口径不匹配 | 130 |

## 3. G3 门核验

| 检查项 | 结果 |
|--------|------|
| 模式名称 4-8 字 | 「门禁假信号分诊」7 字 ✅ |
| 触发场景清晰（含适用/不适用边界） | ✅ description 列 9 个触发词；第 6 节列相邻技能边界 |
| 核心做法 3-7 步可执行 | ✅ S0-S4 五步，每步含命令或代码 |
| 至少 3 个反模式 | ✅ 三种高代价误判表 + 6 条 Gotchas |
| 有明确检验标准 | ✅ 安全清单 8 项可打勾 |
| ≥1 个跨场景迁移示例 | ✅ 实证案例第 7 节列出三类通用模式（解析器不区分层级 / 命名口径不匹配 / 零入库目录上的入库门禁） |
| 多案例支撑或标注单案例 | ✅ 标注为单案例（见下） |
| frontmatter 字段完整、id 唯一 | ✅ 质量门 32 项全 PASS |

**成熟度：L1（单案例待验证）**

单案例来源：本次 `check-frontmatter.py` 分诊。跨场景迁移已在实证案例中给出三类通用模式，但**未在其他校验器上实测**——故不标 L2。

## 4. 与既有 skill 的边界（查重结果）

| 既有 skill | 覆盖 | 本 skill 的差异 |
|-----------|------|----------------|
| `ci-gate-effectiveness-audit` | 门禁**存在但不生效**（`continue-on-error`、`\|\| true`）；失败分环境伪失败与真实缺陷 | 它查「门有没有开」，本 skill 查「门开了但报的是不是真红」。它的「环境伪失败」是超时/网络，本 skill 的「误读」是解析逻辑 |
| `artifact-consistency-audit` | 产物 ↔ 源文档一致性 | 它核产物与源，本 skill 核产物与校验器 |
| `declared-consistency-fix` | 跨文件声明漂移的**修复** | 它动手修，本 skill 只分诊 |

**查重方法**：全库 grep `SKILL.md` 搜「校验器自身逻辑缺陷」「解析器误读」「先判该修文档还是该修校验器」——后者 0 命中，确认空白。

## 5. V 阶段对 skill 的修正

| 意见 | 修正 |
|------|------|
| A1 真缺陷 ≠ 该修 | S2 表「真缺陷」处置由「修产物」改为「再判一层：错误还是体例选择」，并补 Why 解释 |
| A2 阈值是经验值 | S3 标注「10% / 3% 是经验阈值，非外部标准」 |

## 6. 未验证项

- **未在其他校验器上测试**：本 skill 只在 `check-frontmatter.py` 上验证，`check-links.py` / `check-line-form.py` 的假信号形态不同（空转 vs 误读），未验证 S1 复算方法是否通用。
- **脚本未做异常输入测试**：未测门禁脚本不存在、目录为空、frontmatter 畸形等边界。
- **`--sample` 抽样模式未实跑**：只跑了全量模式。
