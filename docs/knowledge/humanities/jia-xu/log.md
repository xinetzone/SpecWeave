---
okf_version: "0.2"
type: Reference
id: "jia-xu-log"
title: "变更日志：贾诩研读教程"
description: "记录从启动协议、敏感度预检、落点判定、R-I-E-V-C 全链路到质量门与索引接入的完整生成过程"
status: "verified"
stale_after: "2027-11-17"
security_level: "public"
author: "SpecWeave Agent（session sc-20261117-jia-xu）"
source: "方法论编排 session sc-20261117-jia-xu 执行记录"
generated_by: "SpecWeave Agent / seven-concepts-cmd"
generated_at: "2026-11-17T23:10:00+08:00"
verified_by: "process:seven-concepts-v"
verified_at: "2026-11-17T23:10:00+08:00"
x-toml-ref: "../../../../.meta/toml/docs/knowledge/humanities/jia-xu/log.toml"
---

# 变更日志：贾诩研读教程

## 2026-11-17｜feat｜初始版本（v1.0）

**任务**：全面洞察与学习贾诩，生成 OKF wiki 教程到恰当位置。挂载场景 `创作文档`（#47）与 `深度研究`（#50），方法论引擎 `seven-concepts-cmd`。

### 启动协议与敏感度预检

- 从磁盘原文回读 `AGENTS.md`，确认三锚点：① 首部「启动协议」；②「文档边界」声明根 `docs/` 为唯一文档中心（不是 `.agents/docs/`）；③「内容敏感度预检」声明公开内容产出物入根 `docs/`。
- 读取 `.agents/context-routing.md`、`.agents/rules/content-sensitivity-precheck.md`、`.agents/skills/seven-concepts-cmd/references/compiled-methodology.md`。
- **判定：公开内容（Public）**。贾诩为三国历史人物，材料为《三国志》《后汉书》《资治通鉴》等公开史料及公开网页，无访问控制参数、无 PII、无商业秘密 → 标准工作流，产出落根 `docs/`，不进 `playground/`。
- **route 决策**：`chaptered-summary`（深度摘要 + 原创改写）。古籍原文只作短语级引用并逐条标注，连续引用控制在 80 字内，不作逐字转录汇编（见 `content-sensitivity-precheck.md` §扫描版版权材料附加条款精神与 [05 边界](concepts/05-boundaries-and-claims.md) §四）。

### 落点判定（含规范张力披露）

**定案**：`docs/knowledge/jia-xu/`。

| 依据 | 内容 |
|---|---|
| `AGENTS.md` §文档边界（PRIORITY ZERO） | 根 `docs/` 为唯一文档中心，明确承载「Wiki 教程、知识包」；「新增对外可读文档一律入 `docs/`」；落盘前三查第 1 查即「查目标目录是否在根 `docs/` 下」 |
| `content-sensitivity-precheck.md` | 公开内容 → 最终产出物 `docs/` 下对应分类目录 |
| 同族最新判例 | 同日 `docs/knowledge/emotional-sovereignty/`（同为 `seven-concepts-cmd` 场景 4 教程）的 `log.md` 明确记「未误入技术域 `projects/awesome-okf-xs/doc/bundles/`」 |
| 结构可用性 | `docs/knowledge/` 已有 `cake-cutting-rule/`、`what-is-life/`、`mindfulness-positivity/` 等同类 OKF 教程知识包 |

**已披露的并行惯例（本次未采用）**：`docs/knowledge/index.md` §接入约定第 1 条写「系统化学习 Wiki 一律沉淀至 `projects/awesome-okf-xs/doc/bundles/`」；该子模块 `guoxue/shiji-renwu/ji-an/`（汲黯研读教程）是**史部人物研读教程**的直接先例，其七件套结构、异文对勘、形象层累标记已被本包吸收为内容规范。未采用理由：① 与 `AGENTS.md` 文档边界及「projects/ 为不可直接修改的 git submodule」冲突；② 贾诩为三国人物，塞入「史记人物」分组属语义错配，为其新建分组违反最小变更原则；③ 需连带改动子模块总索引 `total_bundles`、域束数、组束数及三级 toctree，成本高且涉及共享计数文件隔离暂存。

**切换成本（若治理者要求对齐汲黯先例）**：新建 `guoxue/<新组>/jia-xu/` → 改 `guoxue/index.md` 分组表 + toctree → 改 `bundles/index.md` 三处计数 → 子模块内先提交 → 主仓更新指针。两套体系**不可混放**，避免同主题双份。

**落盘前三查**：① 在根 `docs/` 下 ✅；② 同类产出物现有位置 `docs/knowledge/` ✅；③ 路径规则取自磁盘原文而非内联副本 ✅。未向 `.agents/docs/` 写入任何内容。

### 方法论编排（场景 4 知识沉淀，R→I→E→V→C，depth=deep）

| 阶段 | 产出 |
|---|---|
| **R** | F-001~F-066 共 **66 条**客观事实（无因果词）、S01~S22 共 **22 个**信源、V-01~V-08 共 **8 组**异文；12 项 P0 声明核验，拦截 **4 项**（E-1~E-4） |
| **I** | 3 条四元组洞察：I-1 目标函数 / I-2 三把尺 / I-3 层累分层 |
| **E** | 2 个可迁移模式：P-1 四层判源、P-2 归主三问（均 L1-draft，附升级 L2 条件） |
| **A** | 原子化拆分为 6 概念页 + 2 示例页 + 4 信源核验页 + 3 子目录索引 + 4 根文件，每概念页 500–5000 字符 |
| **V** | 4 视角 **8 条**意见，**6 采纳 2 部分采纳**，全部回归关闭；另执行回归对抗 1 轮 |
| **C** | **19 个**原子 md + **19 份** TOML 镜像 + `docs/knowledge/index.md` 双处索引接入 |

**为何不选 F（第一性原理）**：本任务为「事实采集 → 洞察 → 模式沉淀」，非问题解决或创新突破；按编译方法论 §5 反模式 5，知识沉淀场景强行加 F 属过度拆解。

### P0 核验拦截（4 项）

1. **魏寿乡侯／谥曰肃侯**：网络作「魏寿亭侯」「肃候」「溢曰肃侯」→ 正文采本传原文（E-1）。
2. **「毒士」「文和乱武」**：误作正史定评 → 降为 ④ 层标签，结论限定为「核验范围内未见」（E-2）。
3. **「《三国志·贾诩传》记载贾诩策划宛城」**：本传全篇无载 → 建 V-08 四层对照，排除「曹魏系统性抹除」推论（E-3）。
4. **工具书口径升格**：生卒日、配享、著作、贾谊后裔说 → 全部标 `[工具书口径]` / `[二手转引]`，年表按三级分列（E-4）。

### 文件清单

```
docs/knowledge/jia-xu/
├── index.md                              # 主索引（R/I/E/V/C 全链路 + toctree + CMD-LOG）
├── facts.md                              # F-001~F-066 + 计数核对表
├── insights.md                           # 3 洞察 + 2 模式 + G2/G3 自检
├── log.md                                # 本文件
├── concepts/
│   ├── index.md                           # 导航表 + toctree
│   ├── 00-overview.md                     # 三重身份 / 史料四层 / 术语速查 / 年代分级
│   ├── 01-life-chronology.md              # 仕宦年表 / 三级年代 / 三条地理线
│   ├── 02-four-decisions.md               # 四例五栏 + 横向对照
│   ├── 03-source-layers.md                # P-1 操作版 / 宛城分层 / 异文不合并
│   ├── 04-evaluation-split.md             # 三把尺 / 时间线 / 三标签模板
│   └── 05-boundaries-and-claims.md        # 禁用场景 / 引用红线 / 伦理声明
├── examples/
│   ├── index.md
│   ├── 01-reading-map.md                  # 本传 10 段结构 + 三轨读法
│   └── 02-decision-casebook.md            # 可自填五栏模板 + 跨域练习
└── references/
    ├── index.md
    ├── source-inventory.md                # S01~S22 + 分级 + 未核项清单
    ├── textual-variants.md                # V-01~V-08
    ├── verification.md                    # E-1~E-4 + 勘误四清单
    └── adversarial-review.md              # P0-1~P0-8 + 回归确认
```

外加 `.meta/toml/docs/knowledge/jia-xu/` 下 19 份 frontmatter 镜像，及 `docs/knowledge/index.md` 的 toctree 与分类表格各增 1 行。

### 质量门

| 门 | 结论 |
|---|---|
| G1 | PASS（66 条事实无因果词，A/B/C 三级标注，异文并列不合并，关键计数跨文件一致） |
| G2 | PASS（3 条洞察四元组完整、维度独立、均含反常识与可执行行动） |
| G3 | PASS（2 模式含适用／不适用边界、7 步与 6 步、各 5 反模式、检验标准、跨域迁移、L1-draft 成熟度） |
| V 门 | PASS（4 视角 8 意见，6 采纳 2 部分采纳，全部回归关闭） |
| G4 | PASS（19 原子 md 单一职责、可独立验证、toctree 三级可达、双索引接入、门禁自检） |

### 门禁基线说明

- 同族先例 `mindfulness-positivity/` 6 个文件因缺 `x-toml-ref` 报 error、`date/category` 报 warning —— 经实测为**存量红**，本包不沿用。
- 本包新增文件均带 `id` + 按 `compute_x_toml_ref()` 计算的 `x-toml-ref`，`date/tags/version/category/changelog` 全部外置 TOML，做到**零新增红**。
- 工作区存在**他人同构任务** `?? docs/knowledge/chengyu-wiki/`（同日、同 `seven-concepts-cmd` 链路的程昱人物研读），其已改动 `docs/knowledge/index.md` 并生成 `categories/history.md` 等自动分片。本包**未触碰**其文件；对共享的 `docs/knowledge/index.md` 仅做 toctree 与分类表格各 1 行精确追加，不覆盖他人新增行。
- 作为对照，该在途包 `check-frontmatter.py` 实测为 33 error / 33 warning（YAML 内混入 `date`/`category`/`tags` 等禁止字段）；本包 19 文件为 **0 error / 0 warning**。此差异仅用于说明本包遵守「禁止字段外置 TOML」，**不构成对他人 WIP 的修改依据**。

### 未执行项

- **未做 git commit**：遵循并发 WIP 隔离约定，不代提交他人在途变更；交付为工作区文件，按需原子提交。
- **未运行** `docgen.py nav`：分类／标签自动分片由该生成器统一维护，而他人同构任务刚刷新过该批分片（`categories/history.md` 等，2026-11-17 23:17:52）。全量重跑会覆盖他人在途内容，故本次只在 `docs/knowledge/index.md` 做 toctree 与分类表格各 1 行精确追加；**本包 19 篇暂不在 `categories/`、`tags/` 自动分片中**，待并发平息后由治理者统一刷新。G4 所称「双索引接入」指主索引内 toctree 与分类表格两处，不含自动分片。
- **未 push**。
- **未修改** `projects/awesome-okf-xs` 子模块（理由见落点判定）。
- 未创建 `.trae/specs/` 公共规划三件套：本任务为公开内容，但采用与同日 `emotional-sovereignty` 一致的「知识包直出」路径，规划与执行记录合并在 `log.md` 与 `index.md`，避免双份台账口径漂移。

### 已知边界

- 未核《资治通鉴》《隋书·经籍志》《新唐书·艺文志》《唐会要》原刻、裴注引《吴书》原刻、历代别集、《三国演义》原文、易中天《品三国》原书（见 [信源台账 §四](references/source-inventory.md)）。
- 「未见『毒士』」为核验范围内的否定，非全称断言。
- P-1 / P-2 均为 L1-draft，待第二领域实证回填后升 L2。
- ④ 层（当代二创与网络标签）为 2026-11 时点快照，`stale_after: 2027-11-17`，不持续追踪。
