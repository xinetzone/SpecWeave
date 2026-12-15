# Gemini 官方 4 个 Skills 教程：写法解剖、声明核验与克制式 Skill 设计

> **包元信息**（本页为 bundle 落地页，按 `check-frontmatter.py` 规范不带 YAML frontmatter，清单信息以本表登记）
>
> | 字段 | 值 |
> |---|---|
> | okf_version | `0.2` |
> | type | `Index` |
> | id | `gemini-official-skills-wiki` |
> | category | `ai-engineering` |
> | title | Gemini 官方 4 个 Skills 教程：写法解剖、声明核验与克制式 Skill 设计（OKF 知识包） |
> | tags | Gemini Skills、Agent Skills、gemini-frontend-design、deep-research、modern-web-guidance、gemini-api-dev、OKF |
> | status | `draft` ｜ maturity `L1-draft` |
> | stale_after | `2027-03-15` |
> | date / last_verified | `2026-12-15` / `2026-12-15` |
> | security_level | `public` |
> | knowledge_type | `conceptual+procedural` |
> | author | SpecWeave Agent（方法论编排 R→I→E→V→C，depth=standard；session `sc-20261215-gemini-official-skills-wiki`） |
> | source | 公开公众号文章 S01 + 三个官方 GitHub 仓库（README / SKILL.md / API 读数）S02–S06 + 未打开博客入口 S07，台账见 [信源登记](references/source-manifest.md) |
> | summary | 60 条编号事实（29 页面事实 + 7 作者主张 + 24 官方核验），4 条四元组洞察，1 个 L1 模式「克制式 Skill 写法」，8 篇原子教程 + 5 篇 reference；17 项文章声明核验：通过 10 / 有条件通过 4 / 单源 3；核心结论：四个 Skill 的增量在「拦默认反射 + 常驻最小 + 事实外置」，而文章的「自动调用 Nano Banana 2」「强制验收」「205 Token 指全文」属层级滑移。 |

> **一句话**：这 4 个 Skill 的写法比它们本身更值得学——**把常驻上下文压到最小，把会过期的事实外置，把默认失败模式写成禁令，再用有/无对照验收**；文章点名的仓库与主要评测数字都对得上，但三处转述需要降级。

- **编排**：`seven-concepts-cmd` 场景 4 知识沉淀（depth=standard），链路 `R→I→E→V→C`
- **采集时点**：2026-12-15（Asia/Shanghai）；文章发布 2026-12-08 15:12
- **事实编号**：F-001～F-060｜**信源**：S01～S07（[信源登记](references/source-manifest.md)）
- **核验**：17 项声明 → 通过 10 / 有条件通过 4 / 单源 3（[P0 核验报告](references/verification.md)）
- **准入前提醒**：评测数字均为官方自评（vendor-run），本包未安装、未运行四个 Skill

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 一分钟搞懂四个 Skill 是什么、文章哪几句不能信 | [00 总览](concepts/00-overview.md) |
| 按宿主选安装命令、锁版本、验证生效 | [01 安装与宿主矩阵](concepts/01-install-and-host-matrix.md) |
| 用 gemini-frontend-design 做页面、看懂它的禁令 | [02 前端设计](concepts/02-frontend-design.md) |
| 用 deep-research 做调研、控制预算与止损 | [03 deep-research](concepts/03-deep-research.md) |
| 用 modern-web-guidance 写原生交互、查评测/遥测 | [04 modern-web-guidance](concepts/04-modern-web-guidance.md) |
| 接 Gemini API：模型/SDK 禁用清单、v1beta、存储 | [05 gemini-api-dev](concepts/05-gemini-api-dev.md) |
| 自己写 / 审一个 Skill：六步写法与七条反模式 | [06 模式：克制式 Skill 写法](concepts/06-skill-authoring-restraint.md) |
| 判断哪些说法能照抄、哪些数字会过期 | [07 边界与核验](concepts/07-boundaries-and-verification.md) |
| 逐条核对事实、信源与运算 | [事实台账](references/facts.md) · [信源登记](references/source-manifest.md) · [核验报告](references/verification.md) |
| 看洞察怎么从事实推出来、结论挨了哪些攻击 | [知识地图](references/knowledge-map.md) · [V 审查](references/adversarial-review.md) |

## 1. 三条核心结论

1. **Skill 的增量来自「拦住默认反射」，不是「告诉模型更多」**：四个 Skill 的主体是禁令与顺序约束（反模板、禁用旧模型、先查再写、交付前截图）；评测用偏好率/通过率计量 [F-044][F-045][F-047][F-056][F-039][F-040]。
2. **常驻 Token 与知识新鲜度靠「按需检索 + 权威外链」解耦**：deep-research 21 行；modern-web-guidance 描述层 ~205 tokens 却覆盖 284 特性；gemini-api-dev 637 行里放 67 个在线文档 URL 并强制写前抓取 [F-041][F-047][F-052][F-051]。
3. **收益有成本**：官方把拒绝域写进 description，作者实测耗时与 Token 上升（单源）；不做有/无对照、不写「何时不用」，成本就被藏起来 [F-042][F-056][F-032][F-035]。

## 2. R / I / E / V 摘要

| 阶段 | 产出 | 摘要 |
|---|---|---|
| **R** | 60 条编号事实 | 三组分账：[A 组页面事实 29](references/facts.md)、B 组作者主张 7、C 组官方核验 24；三仓 README / SKILL.md 实测与 API 读数 |
| **I** | 4 条四元组洞察 | I-1 拦默认反射｜I-2 常驻最小与权威外链｜I-3 拒绝域与有/无对照｜I-4 二手转述的层级滑移（[知识地图](references/knowledge-map.md)） |
| **E** | 1 个 L1 模式 | **克制式 Skill 写法**：六步、七反模式、四问检验、四场景迁移；配套原生 Skill `skill-restraint-authoring`（[06](concepts/06-skill-authoring-restraint.md)） |
| **V** | 12 条攻击 | 四视角（魔鬼／新人／老板／未来）：采纳 10、部分 1、驳回 1；修正见 [V 审查记录](references/adversarial-review.md) |

## 3. 质量门

| 门 | 标准 | 结果 |
|---|---|---|
| G1 事实无因果词 | ≥20 条、可溯源、无推断词；三组分账 | PASS（60 条：29 + 7 + 24，逐条带 S 编号） |
| G2 洞察四元组 | ≥3 条、维度独立、反常识、可执行 | PASS（4 条：拦反射 / 解耦 / 成本 / 层级滑移） |
| G3 模式可迁移 | 触发+边界、3–7 步、≥3 反模式、检验、跨域迁移、成熟度 | PASS（六步、七反模式、四问、四场景，L1 附升级条件） |
| V 门 | 四视角、≥5 条、采纳 ≥2 并回归 | PASS（12 条：采纳 10 / 部分 1 / 驳回 1） |
| G4 原子化 | 单一职责、可独立验证、命名与链接规范、索引登记 | PASS（18 个 md：8 篇概念 + 5 篇 reference + 3 个 README + index/log；概念页 2,986～4,297 字符；双处索引登记） |

## 4. 局限声明

1. **评测均为厂商自评**：67%/75%、>90%、87%/96%、229 任务评测表均由对应团队公布，无第三方复现。
2. **本包未安装实测**：没有在 Antigravity / Claude Code / Codex 中运行四个 Skill；操作与效果均来自 README 与 SKILL.md 原文，作者实测属 B 组单源。
3. **数字会过期**：特性数、评测行、Star 数在一次版本发布内就会变（v1.0.4→v1.0.5）；引用必须带日期与版本。
4. **跨宿主未核验**：评测只覆盖官方列出的宿主/模型组合；文章提到的 Qoder、Pi Agent 未验证。
5. **模式成熟度 L1**：单篇文章 + 三个仓库的写法观察；升级 L2 需 ≥2 个独立 Skill 的有/无对照复现。

## 5. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-overview
concepts/01-install-and-host-matrix
concepts/02-frontend-design
concepts/03-deep-research
concepts/04-modern-web-guidance
concepts/05-gemini-api-dev
concepts/06-skill-authoring-restraint
concepts/07-boundaries-and-verification
references/source-manifest
references/facts
references/verification
references/knowledge-map
references/adversarial-review
```

## 6. 相关

- [AI Engineering 知识库](../index.md)：本包所属子域
- [知识库首页](../../../index.md)
- [生成日志与已知缺口](log.md)

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-gemini-official-skills-wiki | msg=全面学习+洞察一篇 Gemini 官方 Skills 文章并生成 OKF wiki 教程、萃取可复用 Skill、导出报告 | ctx={"scenario":"knowledge","topic":"gemini-official-skills-wiki","depth":"standard"}
[CMD-LOG] | step=S1 | event=SCENARIO_DETECTED | msg=场景4 知识沉淀（"全面学习+洞察"+"生成教程"，非复盘、非故障、非重构）
[CMD-LOG] | step=S2 | event=CHAIN_SELECTED | msg=R→I→E→V→C（C 为落盘交付 + 索引登记 + 原子提交；最小闭环 R→I→C 满足）
[CMD-LOG] | step=G1 | event=GATE_PASSED | msg=60 条事实（29 页面事实 + 7 作者主张 + 24 官方核验），无因果词、三组分账
[CMD-LOG] | step=G2 | event=GATE_PASSED | msg=4 条四元组洞察，维度独立（拦默认反射/常驻解耦/成本与拒绝域/层级滑移）
[CMD-LOG] | step=V | event=GATE_PASSED | msg=四视角 12 条攻击（3/3/3/3），采纳 10 / 部分 1 / 驳回 1
[CMD-LOG] | step=G3 | event=GATE_PASSED | msg=克制式 Skill 写法：六步七反模式，L1 附升级条件
[CMD-LOG] | step=S99 | event=CHAIN_COMPLETED | msg=60 事实 / 4 洞察 / 1 模式（L1）/ 7 教程 / 1 原生 Skill / 17 项核验 | ctx={"gates":["G1","G2","G3","V","G4"],"deliverable":"docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/"}
```
