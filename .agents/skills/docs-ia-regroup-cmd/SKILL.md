---
name: docs-ia-regroup-cmd
version: 1.0.0
description: "当用户提到'文档库体检'、'docs 分组重组'、'文档信息架构'、'IA 审计'、'目录分组太乱'、'导航可达率'、'孤儿页面'、'未挂载页面'、'运行产物隔离'、'分类去重'、'bug-fix 和 bugfix'、'archives/runs'、'文档中心重组'、'docs 太膨胀'时，必须使用此技能。把「文档中心全量扫描 → 分组轴诊断 → 低风险重组 → 链接收尾验证」固化为可复跑流程：只读扫描产出体量/可达性/并行分类/运行产物四类事实，按单一划分轴给出目标结构与迁移映射，只执行零入站引用的孤儿产物归档与重复分类合并，并用既有 check-links / docs-as-product / finalize-atomization 收尾。严禁一次性搬动全站文件。"
argument-hint: "<scan|diagnose|plan> [--path docs] [--json]"
user-invocable: true
paths:
  - "docs/**/*.md"
  - ".agents/skills/docs-ia-regroup-cmd/**"
x-toml-ref: "../../../.meta/toml/.agents/skills/docs-ia-regroup-cmd/SKILL.toml"
title: "文档信息架构体检与分组重组 Skill"
writes-state: false
---
# 文档信息架构体检与分组重组 Skill

> ⚠️ **本 Skill 是脚本命令门面（L1 索引层）**，遵循[渐进式披露三层架构](../../contract/capabilities/ARCHITECTURE.md)：
> - L0：[.agents/ONBOARDING.md](../../ONBOARDING.md)
> - L1：本文件（触发词 + 决策树 + 诊断口径 + 安全清单）
> - L2：脚本 [scan_docs_ia.py](scripts/scan_docs_ia.py) 与实战案例 [docs-ia-regroup-20261204](../../../docs/retrospective/reports/governance/documentation-governance/docs-ia-regroup-20261204/index.md)

## 1. Skill ID
`docs-ia-regroup-cmd`（对外名称：**文档信息架构体检与分组重组**）

## 2. 功能描述

当文档中心规模超过人工可维护阈值（经验值：千篇以上、单一二级目录占比 >50%）时，目录会同时承载四类互不兼容的划分轴：**产物类型**（报告/洞察/导出）、**生产方法**（atomization/insight-extraction）、**主题域**（competitive-analysis/knowledge）、**粒度**（task/project/iteration）。单层目录装四轴，必然长出 `bug-fix` 与 `bugfix` 这类同义双目录。本 Skill 把治理动作拆成"只读体检 + 映射规划 + 低风险执行"三段：

| 子命令 | 作用 | 是否写盘 |
|--------|------|:--------:|
| `scan` | 体量分层、frontmatter 覆盖、无索引目录、重名文件 | 否 |
| `diagnose` | 导航可达率、不可达分布、并行分类、运行产物目录与严格孤儿 | 否 |
| `plan` | 孤儿产物目录 → 归档区的迁移映射、需改索引清单 | 否 |

> **为什么本 Skill 不提供"一键全量迁移"？** 千篇级文档中心的跨目录移动会产生数百条相对链接偏移，且哪些目录是"成品"、哪些是"过程残留"属于判断而非计算。把执行范围收敛到「零入站引用的孤儿产物 + 同义分类合并」，可以让每一步都可机械验证、可回滚；有入站引用的目录留给人工评估后分批处理。

## 3. 何时使用本技能

触发场景：
- 文档库出现"同一类内容两个目录"（`bug-fix`/`bugfix`、`*-review`/`*-reviews`）
- 不知道 `docs/` 里哪些页面读者根本到不了
- 复盘/分析报告目录膨胀，分不清成品报告与命令运行产物
- 需要给文档中心做季度体检、出重组方案或迁移映射
- 刚完成一轮批量生成，想确认新增内容是否都挂上了导航

**不适用**：
- 单篇文档拆分 → 用 `atomization-cmd`
- 只查断链 → 用 `link-check-cmd`
- 只做 Diátaxis 四型分区与质量门 → 用 `docs-as-product-cmd structure`
- 需要移动有入站引用的目录 → 先走本 Skill `plan` 评估，再人工确认并配合 `finalize-atomization`

## 4. 方案选择决策树

```
文档中心要做什么？
├─ 只想量化现状（体量/索引/元数据）？ → scan
├─ 想定位结构病（不可达/并行分类/过程残留）？ → diagnose
├─ 想拿到可执行的迁移映射与索引改动清单？ → plan
├─ 想执行迁移？
│   ├─ 目标目录零入站 md 引用？ → 可执行（配套 finalize + check-links）
│   └─ 有入站引用？ → 只出方案，人工确认后分批
└─ 只想修复断链？ → 移交 link-check-cmd
```

## 5. 核心步骤

### S1 只读体检（scan）

```bash
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py scan --path docs --json
```

产出：md 总量、各顶层目录体量与占比、二级目录 Top15、无 `index.md` 目录、frontmatter 字段覆盖率。

### S2 结构诊断（diagnose）

```bash
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py diagnose --path docs --json
```

产出：
- **导航可达率**：从 `index.md` 出发，沿 toctree + 本地 md 链接 BFS，统计不可达页面与分布
- **并行分类**：同级目录名归一化（小写、去复数、统一连字符）后撞名的目录对
- **运行产物目录**：同一目录内 ≥3 个命令标记文件（`insight-extraction.md` / `execution-retrospective.md` / `export-suggestions.md`）
- **严格孤儿产物**：上述产物目录中，来自目录外的 md 入站链接为 0 的集合

### S3 迁移规划（plan）

```bash
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py plan --path docs \
  --strip-prefix retrospective/reports \
  --archive-root retrospective/archives/runs --full --json
```

产出：`from → to` 映射、需要删除 toctree 条目的父级 `index.md` 清单。**默认不写盘。**

### S4 低风险执行（人工确认后）

执行顺序固定，每步可独立回滚：

1. 建归档区索引：`archives/runs/index.md` + 各分类 `index.md`（列出被归档目录）
2. 移动严格孤儿产物目录（保留分类层级）
3. 从父级 `index.md` 的 toctree 删除对应条目
4. 同义分类合并：保留命名更规范的一方，移入后更新保留方 `index.md`，删除空目录与旧条目
5. 修复相对链接偏移：对每个被移动目录，按"旧位置解析目标存在、新位置解析不存在"判定，重算相对路径
6. 收尾验证（见第 7 节）

> **为什么先建索引再移动？** 归档区没有索引时，被移动的目录会从"有 toctree 可达"退化为"完全不可达"，重组反而制造新的导航债务。先建索引让归档区自带入口，再移动，读者路径始终连续。

### S5 回归验证

```bash
python .agents/scripts/docs-metadata/check-links.py --paths docs/retrospective/archives docs/retrospective/reports
python .agents/skills/docs-ia-regroup-cmd/scripts/scan_docs_ia.py diagnose --path docs --json
```

比对迁移前后的断链数与不可达数；断链增加即回滚该批移动。

## 6. 诊断口径（四类硬指标）

| 指标 | 定义 | 健康阈值（经验值） |
|------|------|-------------------|
| 单目录集中度 | 最大二级目录 md 数 / 全站 md 数 | >50% 视为结构失衡 |
| 导航不可达率 | 从 `index.md` BFS 不可达的**入口 `index.md`** / 全站入口页；支撑文件单列 | >5% 需治理；README/章节/task 输出不计入导航债务 |
| 运行产物占比 | 含三件套目录内 md / 全站 md | >20% 需隔离 |
| 并行分类数 | 归一化后撞名的同级目录组 | >0 即为重复分类 |

## 7. 质量门与验收

- **G1 事实无因果**：scan/diagnose 输出只含计数与路径，不写"因为/导致"
- **G2 诊断四元组**：每条结构病须给出「现象 + 证据路径 + 影响 + 处置建议」
- **G3 方案可迁移**：迁移映射须含 from/to 与父索引改动清单，换仓库仍可用
- **G4 变更可回滚**：每批移动前后断链数与可达数可对比；链接修复只改目标路径，不改正文
- **不破坏既有门禁**：`check-links.py` 新增断链为 0；Sphinx 构建告警数不高于迁移前

## 8. 安全检查清单

- [ ] 迁移前 `git status` 干净，或已确认变更归属（共享工作树场景）
- [ ] 只移动"零入站 md 链接"的目录，有引用的一律留给人工
- [ ] 归档区索引先于移动创建
- [ ] 每批移动后立即跑链接检查，新增断链即回滚
- [ ] 同义分类合并前确认子项无同名冲突
- [ ] 不修改被移动文件的正文，只重算相对链接
- [ ] 不把 `.chaos/`、`.temp/` 等非入库路径写入受跟踪文档
- [ ] 变更拆成独立原子提交（结构移动 / 链接修复 / 报告），不与内容修改混提

> **为什么"零入站"是硬门槛？** 入站链接代表读者路径与证据链。移动有入站引用的目录，等于在没有全量映射的情况下改别人的引用；断链检查只能发现"路径不存在"，发现不了"语义指错"。零入站目录的移动不改变任何既有引用关系。

## 9. Gotchas

1. **toctree 不是 md 链接**：`diagnose` 的严格孤儿按 md 链接计算，一个目录可能"无 md 入站但仍在 toctree 里"。移动这类目录必须同步删父级 toctree 条目，否则 Sphinx 报 `toctree contains reference to nonexisting document`。
2. **同深度移动不等于链接安全**：`reports/a/x` → `archives/runs/a/x` 深度相同，但 `../../patterns` 的解析基数变了，出链可能整体偏移。
3. **标记文件名会被正文复用**：`insight-extraction.md` 可能只是报告的章节文件，不是过程产物。用 `--min-markers 3` 要求三件套齐全，避免误判。
4. **`README.md` 不是导航入口**：Sphinx 认 `index.md`；大量 `README.md` 不产生导航能力，不要用它替代索引。
5. **移动会改变文档 URL**：对外发布的站点若已有读者收藏，需评估重定向；内部文档中心可接受。
6. **先修链接再改索引**：顺序反了会导致同一文件被改两次，diff 不可审计。
7. **只改“被指向的已移动文件”不够**：被移动文档自身的出链也会因目录深度变化而失效。第二遍必须遍历被移动文件，对“当前路径不存在、旧位置可解析”的出链按旧目标重算，否则会出现数千条假回归。
8. **`x-toml-ref` 禁止按 basename 猜**：`README.toml`、`insight-extraction.toml` 全库数百个，存在不等于语义正确。只接受 HEAD 原始回指、确定的旧目录映射、当前文档新目录下的同名镜像；单引号/双引号都要保留解析，写回前先在小样本验证。
9. **不可达总数不是导航债务**：报告内部的 `README.md`、`facts.md`、task 输出可能只被自身 toctree 挂载。必须拆分 `unreachable_index_pages` 与 `unreachable_supporting_md`，只对前者批量补导航。
10. **Git rename 检测会漏未跟踪目录**：含未跟踪生成材料的目录 `git mv` 可能失败并退化为普通移动，`git diff -M` 因而没有 rename 对。迁移映射必须同时保留确定性的“旧前缀→新前缀”表，不能只依赖 Git 状态。

## 10. 关键参考

| 参考 | 用途 |
|------|------|
| [scan_docs_ia.py](scripts/scan_docs_ia.py) | 三段式只读扫描器（零依赖） |
| [docs-as-product-cmd](../docs-as-product-cmd/SKILL.md) | 复用 `structure` 子命令做未挂载页与四型分区校验 |
| [link-check-cmd](../link-check-cmd/SKILL.md) | 迁移后断链检查与 `--fix` |
| [atomization-finalize-cmd](../atomization-finalize-cmd/SKILL.md) | 文件移动后的导航与断链收尾 |
| [实战案例：docs 分组重组 20261204](../../../docs/retrospective/reports/governance/documentation-governance/docs-ia-regroup-20261204/index.md) | 4,449 篇文档的完整事实、洞察与执行台账 |

## 11. Changelog

- **v1.0.0** (2026-12-04): 初始版本。从 `docs/` 全量复盘（4,449 篇 / 40.6 MB）中萃取：三段式只读扫描、四类硬指标口径、零入站孤儿产物归档与同义分类合并的低风险执行顺序。
