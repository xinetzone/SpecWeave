---
name: retro-to-assets-cmd
version: 1.1.0
description: "固定链路 R→I→K→P→M 的编排执行器：全面复盘→洞察→萃取可复用 Skill→导出报告→沉淀模式。当用户点名这条固定链路，或说「一条龙复盘」「全流程复盘」「从头到尾复盘」「把这次实践做成 Skill 再出报告」「把经验变成可复用的东西」「沉淀成 Skill+报告+模式」「复盘到底」「沉淀闭环」时，必须使用此技能。串联 retrospective-cmd、insight-cmd、skill-creator、export-report-cmd、extraction-cmd 五段既有能力，逐段过 G1/G2/G3 质量门，产出事实台账、洞察四元组、可触发 Skill 包、复盘报告与入库模式。不替代 seven-concepts-cmd 的自动选链（用户没指定链路时用那个），不用于单段操作或只复盘、只导出报告的轻量请求。"
argument-hint: "[主题或来源会话] [公开/私域] [目标目录]"
user-invocable: true
paths:
  - ".agents/commands/retrospective.md"
  - ".agents/commands/insight.md"
  - ".agents/commands/extraction.md"
  - ".agents/skills/skill-creator/SKILL.md"
  - ".agents/skills/export-report-cmd/SKILL.md"
  - ".agents/skills/extraction-cmd/SKILL.md"
  - "docs/retrospective/patterns/"
title: "复盘到可复用资产固定链路编排 Skill"
source: "用户指定固定链路 R→I→K→P→M；底层方法论见 docs/retrospective/patterns/methodology-patterns/governance-strategy/seven-concepts-methodology-index.md"
compatibility: "SpecWeave 主权区 Skill 体系；需可加载 retrospective-cmd / insight-cmd / skill-creator / export-report-cmd / extraction-cmd"
x-toml-ref: "../../../.meta/toml/.agents/skills/retro-to-assets-cmd/SKILL.toml"
writes-state: false
---

# 复盘到可复用资产固定链路（R→I→K→P→M）

## 1. 这个技能解决什么

`seven-concepts-cmd` 会按场景**自动选链**（里程碑 R→I→E→C、知识沉淀 R→I→E→V→C 等）。本技能处理另一种需求：用户已经指定了链路，要求把一次实践**按固定顺序**走完五个环节，且中间两环的产物形态与标准七概念不同——K 萃取的是**可触发的 Skill 包**，M 沉淀的是**可复用的模式文档**。

| 段 | 全称 | 委托能力 | 必产 | 门禁 |
|----|------|---------|------|------|
| R | 全面复盘 | `retrospective-cmd` | 编号事实台账（≥20 条、无因果词） | G1 |
| I | 洞察 | `insight-cmd` | ≥3 条四元组洞察 | G2 |
| K | 萃取可复用 Skill | `skill-creator` | SKILL.md + 四处登记 + 质量门满分 | G3 变体 + 双门 |
| P | 导出报告 | `export-report-cmd` | 复盘报告（落点按敏感度分流） | 计数同族比对 |
| M | 沉淀模式 | `extraction-cmd` | 模式文档 + 索引/交叉引用更新 | G3 |

> **为什么 K 和 M 不能合并成一步？** 两者同源不同形态：K 的产物是**给 Agent 触发用的可执行门面**（SKILL.md + 登记面 + 捆绑脚本），M 的产物是**给人读的可迁移方法论文档**（`docs/retrospective/patterns/` 下的模式页）。合并会导致 Skill 里塞满模式正文、模式页里塞满触发词，两边都不可用。七概念的 E 只覆盖 M 这一半。

> **为什么不自己重写这五段的细节？** 每段在仓库里都已有成熟能力与质量门，重复实现会产生第二份会漂移的真相。本技能只负责**固定顺序、段间契约、门禁纪律和落点分流**，具体做法委托给对应 Skill。

## 2. 何时使用本技能

用户提到以下任意一个信号时使用：

- 「固定链路」「按 R→I→K→P→M 走」「全面复盘→洞察→萃取 Skill→导出报告→沉淀模式」
- 「一条龙复盘」「全流程复盘」「从头到尾复盘」「复盘到底」「沉淀闭环」
- 「把这次实践做成 Skill 再出报告」「把经验变成可复用的东西」「沉淀成 Skill+报告+模式」
- 已有来源（会话、事件、项目阶段、文档集），且明确要求五段产物齐全

不使用的场景：

- 只说「复盘一下」「导出报告」「萃取个模式」——那是单段命令，用对应的 `*-cmd`
- 说「用方法论」「系统性分析」但没指定链路——用 `seven-concepts-cmd` 自动选链
- 没有可追溯来源——先补来源，不要凭记忆开链

> **关于触发**：固定链路一旦被用户点名，就不要自作主张裁剪成 R→I→E。用户指定链路往往意味着对产物形态有明确预期（例如要拿 Skill 去复用），裁剪等于交付了另一种东西。

## 3. 前置检查（进入链路前，一次做完）

1. **读磁盘原文契约**：若工作区有 `AGENTS.md`，以磁盘原文为准完成启动协议；系统内联副本可能过期。
2. **内容敏感度预检**：公开内容最终产出落根 `docs/`；私域内容（内部会议、付费材料、个人笔记、带 code/token 的链接）落 `.chaos/out/<主题>/`，不入库。不确定时按私域处理或询问。
3. **来源盘点**：确认 R 阶段的事实来源（会话 ID、文档路径、git 历史、事件时间线）。来源为空则停止，不臆造事实。
4. **同族查重**：在 `.agents/skills/`、`~/.qoder/skills`、工作区三根查 K 阶段拟产出的 Skill 名；同名已存在转更新或复用，禁止造第二份。
5. **工作树预检**：确认是否有他方在途 rebase/merge 或未跟踪的登记面改动。共享工作树中登记面只做最小追加，提交动作必须交还用户授权。

> **为什么前置检查要一次性做完？** 敏感度决定 P/M 的落点，落点决定后续所有相对链接；查重决定 K 是 create 还是 update。这两项若拖到链路中段才发现，前面写的产物要整包迁移，链接全部重算。

## 4. 执行协议

启动时先输出结构化日志：

```
[CMD-LOG] | level=INFO | cmd=retro-to-assets | step=S0 | event=CMD_START | session=sc-YYYYMMDD-<topic> | msg=固定链路开始 | ctx={"chain":"R-I-K-P-M","sensitivity":"public/private","source":"..."}
```

每段完成输出 `CONCEPT_COMPLETED`，每道门输出 `GATE_PASSED` 或 `GATE_FAILED`。失败时停在本段返工，不带着不合格产物推进。

### 4.1 R — 全面复盘

- 按 `retrospective-cmd` 采集事实，编号 `F-001` 起。
- 事实数量 ≥20 条；纯客观陈述，禁止「因为/所以/导致/错误/失误」等因果与评价词。
- 每条可追溯到来源（会话消息定位、文档行号、commit）。数字、URL、命令、版本完整保留。
- 输出事实台账 + 时间线 + 关键事件表。
- **步骤1：验证**事实条数、编号连续性、来源可追溯性，再过 G1。

> **为什么事实里不能有因果词？** 「因为沟通不畅导致延期」看起来是事实，实则已把解释塞进了观察。I 阶段的三条洞察价值取决于事实底座是否干净——底座混了推断，后面只会把推断换个说法重述一遍。

### 4.2 I — 洞察

- 输入必须是 R 的事实编号，每条洞察引用 `F-xxx`。
- 产出 ≥3 条，每条含完整四元组：**陈述 + 证据（F 编号）+ 反常识 + 行动**。
- 三条维度独立、不重叠；行动指向具体行为，不是口号。
- 过 G2 后把三条洞察固定下来，作为 K/M 的共同输入。

> **为什么要反常识字段？** 只有「陈述 + 证据」的洞察通常是正确的废话。反常识字段强制回答「这挑战了什么默认假设」，是区分洞察与摘要的分水岭。

### 4.3 K — 萃取可复用 Skill

- 从 I 的洞察里选出**可重复执行的操作方法**，交给 `skill-creator`。
- 来源若是会话，按 `session-to-skill` 的取证纪律：用户原话与工具失败输出优先于助手自述。
- 产出 `.agents/skills/<kebab-case-name>/SKILL.md`，必含五要素：触发就绪 description、决策树、渐进式披露、Why 解释、安全检查清单；正文 ≤500 行。
- 新建 Skill 必须完成四处登记：`.agents/skills/README.md`、`.agents/contract/capability-registry/02-skills.md`、`.agents/skills/CHANGELOG.md` 首条、`.meta/toml/.agents/skills/<name>/SKILL.toml` 五字段镜像，并同步分类计数。
- **步骤2：跑机械双门**——`check-skill-quality.py --path <dir> --score --threshold 100` 得 100/100，`check-links.py --paths ... --check-frontmatter-paths` 得 0 断链。两门都过才算 K 完成。

> **为什么要用机械双门而不是人工通读？** 质量门能抓到「Gotchas 章节写了但不算数」「清单项不足 5 条」这类结构性欠账，链接门能抓到登记面路径层级错误。人工通读在长文档上会漏，且同一处错误下次还会犯。

### 4.4 P — 导出报告

- 按 `export-report-cmd` 生成复盘报告，内容须覆盖 R 事实台账、I 三条洞察、K 产物路径、M 模式入口。
- 落点：公开 → `docs/retrospective/reports/<分类>/`；私域 → `.chaos/out/<主题>/`。报告族若有 manifest/副本/TOML 镜像，按既有族规范补齐。
- 做**同族口径机械比对**：正文、父级索引归档行、spec 三件套中的关键计数（事实条数/冲突项数/缺口项数/检验标准问数）逐词一致。不一致退回同步。
- 校验器输出 WARN 时回原文人工核对——编号唯一不等于指向正确。

> **为什么计数要机械比对而不是目视？** 同一个数字在报告、索引、spec 里各写一遍，任何一次手工修改都会造成漂移。审查退化成逐字挑错时，真正的问题（结论是否成立）反而没人看。

### 4.5 M — 沉淀模式

- 按 `extraction-cmd` 把 K 的方法论内核抽象为模式，落 `docs/retrospective/patterns/<分类>/`。
- G3 判据：名称 4–8 字；触发场景含「适用于/不适用于」；核心步骤 3–7 个；≥3 个来自实际案例的反模式；明确检验标准；≥1 个非当前领域的迁移示例；多案例支撑标 L2，单案例标「单案例待验证」。
- 更新模式库索引与交叉引用；若从 K 的 Skill 反指模式页，确认路径层级正确（跨 bundle `../../../`，bundle 内同级 `../`）。
- **步骤3：检查**模式页与 Skill 页的引用闭环、索引条目、frontmatter 溯源字段。

> **为什么 M 放在最后？** 模式是对整条链路的元抽象。若先写模式，K 的 Skill 定稿后必然反向修改模式文字，造成两处不一致。让模式最后定型，等于让它只做一次收敛。

### 4.6 完成汇总

输出 `CHAIN_COMPLETED`，列出五段产物路径、各门通过记录、未验证项。若链路中产生文件变更，提示用户另行授权提交——本技能**不含原子提交段**。

> **为什么不含 C（原子提交）？** 用户指定的链路止于 M。共享工作树中他方 WIP 常见，自动提交会误带入他人改动；提交必须按 `atomic-commit-cmd` 或 `scoped-commit-shared-worktree` 的授权流程单独走。

## 5. 质量门总表

| 门 | 判据 | 失败处理 |
|----|------|---------|
| G1 | 事实 ≥20 条、无因果词、可追溯、计数一致 | 返回 R 重写台账 |
| G2 | 洞察 ≥3 条、四元组齐全、维度独立 | 返回 I 补齐证据与行动 |
| G3（K） | Skill 五要素齐全、≤500 行、双门满分、四处登记无漂移 | 返回 K；先修质量门 error 再修 warn |
| P 门 | 同族关键计数逐词一致、落点符合敏感度 | 返回 P 同步计数与落点 |
| G3（M） | 模式名称/触发/步骤/反模式/检验/迁移齐全 | 返回 M 提升抽象层级 |

> **为什么质量门是硬关卡？** 没有门禁的链路只是五个步骤的罗列：事实混推断、洞察变吐槽、Skill 不可发现、模式不可迁移。每道门拦住一类垃圾，才让「固定链路」等于「可预测产出」。

## 6. 写操作安全门（dry-run 预览）

K/P/M 三段都会落盘，正式写入前必须走预览确认：

```
步骤4：预览——展示拟新建/修改文件清单、登记面增量行、落点路径、计数口径
步骤5：验证——确认用户授权、确认幂等查重结果（同名 Skill / CHANGELOG 条目 / toctree 条目）
步骤6：写盘——只做预览中列过的动作，不追加计划外文件
步骤7：检查——写后回读首行、复跑机械双门与链接门
```

- **幂等**：Bash 可能被重放，追加内容一律先判重（如 `if marker not in raw`）；CHANGELOG 条目先查版本是否已存在。
- **确认门**：私域内容对外发布、用户级目录写入、跨根复制，必须明确获得用户确认。
- **不可撤销操作**：删除、覆盖同名 Skill、强推，须单独警告并获得二次确认。

> **为什么预览门排在实际写入之前？** 这四段产物互相引用，一处落点写错会连锁污染 Skill 登记、报告索引和模式交叉引用；预览是成本最低的纠错点。

## 7. 安全检查清单

- [ ] 已读磁盘原文 `AGENTS.md`，完成启动协议与内容敏感度预检
- [ ] 事实来源已明确，F 编号连续、可追溯、无因果词（G1 已验证）
- [ ] ≥3 条洞察均含证据 F 编号与反常识字段（G2 已验证）
- [ ] K 已完成三根查重，未覆盖同名 Skill，无遗漏登记面
- [ ] K 新建 Skill 质量门 100/100、链接门 0 断链（已验证）
- [ ] P 报告落点与敏感度一致，关键计数逐词一致、无断链
- [ ] M 模式含 ≥3 反模式与 ≥1 跨领域迁移示例，索引已更新
- [ ] 写盘前已展示预览并获得用户明确授权
- [ ] 追加动作已做幂等查重，未产生重复条目
- [ ] 写后已回读并复跑门禁，未验证项已如实列出
- [ ] 未自动提交，提交授权已交还用户

## 8. 错误处理

| 场景 | 处理 |
|------|------|
| R 阶段来源为空 | 停止，向用户索取来源；禁止凭记忆生成事实 |
| K 阶段质量门 <100 | 按 error→warn 定位；先补 Why 解释、Gotchas 编号标题、安全清单项 |
| K 阶段同名 Skill 已存在 | 转 update 或复用补登记，不新建第二份 |
| P 阶段计数漂移 | 退回同步正文/索引/spec 三处，机械比对归零后继续 |
| 工作树有他方 rebase | 共享登记面写入延后；只交付包内内容，恢复后再补登记 |
| 私域内容被要求入 `docs/` | 拒绝并说明敏感度分流，改落 `.chaos/out/<主题>/` |

## 9. Gotchas（固定链路特有陷阱）

1. **把 K 当成七概念的 E**——E 只萃取模式文档，K 要产出可触发的 Skill 包并过双门；少做登记就等于没做 K。
2. **P/M 落点跟着 K 走**——K 在 `.agents/skills/` 是治理资产，不代表 P 的报告也该入库；私域来源必须整条链路对外隔离。
3. **报告族只改正文不改索引**——父级索引归档行与 spec 三件套的计数是同一事实的多个副本，改一处等于制造漂移。
4. **WARN 当通过**——编号唯一不等于指向正确；校验器只打 basename 时要在限定路径下重搜原文。
5. **私域目录门禁静默空转**——`.chaos/out/` 被 gitignore，`check-links.py` 报「0 个 md 通过」是空通过；长文档要自建脚本实解析内联链接与 toctree。
6. **共享工作树自动提交**——路径级提交挡不住同路径他人改动；本链路不提交，提交另行授权。
7. **Skill 名用了中文**——文件名一律 ASCII slug，中文只进 frontmatter `title` 与正文；toctree 条目不带 `.md`，改名要逐行处理。
8. **toctree 断链 unnoticed**——改完 Skill 名只替换内联链接会漏掉全部 toctree 条目，验收必须内联链接与 toctree 双解析。
9. **把「用户没说用 skill」当不触发**——用户点名固定链路时，五个产物形态已经是明确预期，不要降级成自动选链。

## 10. 关键参考

| 目标 | 路径 |
|------|------|
| 编排上游（自动选链） | [seven-concepts-cmd/SKILL.md](../seven-concepts-cmd/SKILL.md) |
| 方法论编译参考 | [compiled-methodology.md](../../skills/seven-concepts-cmd/references/compiled-methodology.md) |
| 复盘/洞察/萃取命令 | [commands/](../../standards/commands/README.md) |
| Skill 创建权威规范 | [skill-development.md](../../standards/rules/skill-development.md) |
| 报告导出 | [export-report-cmd/SKILL.md](../export-report-cmd/SKILL.md) |
| 模式库入口 | [patterns/index.md](../../../docs/retrospective/patterns/index.md) |

## 11. Changelog

- **v1.1.0** (2026-12-05): 名称 `retro-to-pattern-cmd` → `retro-to-assets-cmd`（旧名只指向模式终点，漏掉 Skill 包与报告两类产物；新名覆盖三件可复用资产）。触发词扩到口语表达：新增「一条龙复盘」「全流程复盘」「从头到尾复盘」「复盘到底」「沉淀闭环」「把经验变成可复用的东西」「沉淀成 Skill+报告+模式」，并强化与自动选链的互斥信号。四处登记面与 TOML 镜像目录同步改名。
- **v1.0.0** (2026-12-05): 初始版本（发布名 `retro-to-pattern-cmd`）——按用户指定的固定链路 R→I→K→P→M 固化五段编排，明确 K/M 形态分工、G1/G2/G3 门禁、双门验证、敏感度落点分流与「不含提交段」边界。
