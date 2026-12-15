---
type: Specification
title: "PhonePal（xiaoman）Android 助手源码学习 → OKF Wiki 教程"
description: "把开源 Android 助手 PhonePal（aduoge/xiaoman，commit 580fdf7）逐文件通读并转化为 OKF v0.2 源码学习 Wiki：82 条编号事实、4 条架构洞察、11 篇概念、3 个示例与 3 份信源/核验文档"
tags: [spec, okf-wiki, source-code-learning, phonepal, xiaoman, seven-concepts, android-agent]
status: completed
created: "2026-11-12"
backfilled: "2026-12-15"
stale_after: "2027-05-12"
source: "facts.md、insights.md、docs/knowledge/dev/tech/phonepal-wiki/"
---

# PhonePal（xiaoman）Android 助手源码学习 → OKF Wiki 教程

> **补写说明**：本 spec 的 `spec.md` 于 2026-12-15 补写。原始会话只留下 R 阶段
> [facts.md](facts.md)（82 条事实）与 I 阶段 [insights.md](insights.md)（4 条洞察），
> 交付物已在 2026-11 落库为 [phonepal-wiki](../../../../docs/knowledge/dev/tech/phonepal-wiki/index.md)，
> 但 spec 未落盘。本次补写只从既有产物与已交付 wiki 反向还原目标、约束与验收，
> 不新增未经源码支持的事实；凡属还原推断的段落均显式标注「补写还原」。

## Why

选这个仓库做源码学习，不是因为它「又是一个手机 Agent」，而是因为它把三件通常混在一起的事**拆开实现**：

1. **说话与动手分离**：CHAT 模型只理解意图、查记忆、调工具；OPERATOR 模型只看截图与节点列表，每步只决定一个动作；
2. **安全判断在模型之外**：真正决定「这一步能不能执行」的是 `PolicySentinel` 的代码规则（先 deny、再 ask、最后 allow），技能只能追加确认词、删不掉内置词；
3. **平台能力收敛成接口**：5 个 `core-*` 模块不引用 Android API，设备能力被压成 `Device` 的 observe/perform/installedApps 三个方法，于是手机自动化也能在纯 JVM 上跑测试。

学习产出的用途有二：给后续「会操作真实世界的 Agent」提供可抄的架构范式（安全闸门、宽容解析、文件式技能），以及沉淀一套可复用的**源码学习 → OKF Wiki** 工作流样例。

## 内容敏感度预检

| 项 | 判定 |
|----|------|
| 信源 | 公开 GitHub 仓库 `git@github.com:aduoge/xiaoman.git`，无访问控制、无付费墙 |
| 分级 | **Public（公开内容）** → 标准工作流 |
| spec 位置 | 主仓库 `.trae/specs/okf-wiki-ecosystem/phonepal-okf-wiki/` |
| 产出位置 | 根 `docs/` 文档中心：`docs/knowledge/dev/tech/phonepal-wiki/` |
| 只读边界 | 源码以 `external/dev/libs/others/xiaoman` 检出，全程只读，未改动上游任何文件 |

## 信源与采集基线

| 项 | 值 |
|----|----|
| 仓库 | `git@github.com:aduoge/xiaoman.git` |
| 版本锚点 | HEAD = `580fdf750f946a6e411c3f54a86443c66aa46652`（2026-11-01，提交信息「文档中文化并整理 core-agent 代码结构」）；仓库无 tag |
| 工作树 | 采集时干净 |
| 采集方式 | 逐文件通读 `main` 源码 + 脚本计数；行号为该 commit 的 1-based 行号 |
| 代码规模 | 8 个 Gradle 模块；59 个 main Kotlin 文件；测试 2669 行 Kotlin + 739 行 Python（引自已交付 wiki 首页自述） |
| 事实规模 | 82 条（F-001～F-082） |

## 七概念链路与质量门

| 概念 | 动作 | 产物 |
|------|------|------|
| **R** 事实 | 逐文件通读 main 源码，只登记「代码里有什么」，因果与设计意图留给 I 阶段 | [facts.md](facts.md)（82 条，含源码行号） |
| **I** 洞察 | 四条四元组洞察（陈述/证据/反常识/行动）+ 四层知识地图 + 概念页覆盖映射 | [insights.md](insights.md) |
| **E** 萃取 | 按「入门 → 运行主链路 → 数据与扩展 → 迁移」四层拆 11 篇概念 + 3 个示例 | 已交付 wiki |
| **V** 审查 | 四视角对抗审查，记录采纳与驳回 | wiki `docs/knowledge/dev/tech/phonepal-wiki/references/02-adversarial-review.md` |
| **C** 交付 | 原子化落盘 + 索引登记 | 提交 `9492ff67f` |

- **G1**：事实不含因果词；设计意图与推断一律进 I 阶段。
- **G2**：4 条洞察按四元组书写，证据只引 F 编号，洞察之间不重叠。
- **G3**：工程模式可脱离本项目成立（接口收敛带来可测试性、规则层带来安全性、宽容解析带来鲁棒性）。
- **G4**：概念页与示例按单一职责拆分，均可独立阅读并回指 F 编号。

## ADDED Requirements

### REQ-1 事实可溯源

- F 编号从 F-001 起连续，每条事实带源码文件与行号；`facts.md` 之外不得新增事实。
- 概念页与示例中出现的具体声明（方法名、常量、阈值、格式）必须能回指 F 编号。

### REQ-2 事实与推断分离

- `facts.md` 只描述「代码里有什么」；机制解释、设计意图与取舍判断只能出现在 `insights.md` 与概念页，并标注为推断。
- 反常识判断必须给出「直觉是什么 / 代码为什么相反 / 证据在哪条 F」三段，不允许只给结论。

### REQ-3 覆盖完整性

- 8 个模块全部有落点：`core-api`、`core-llm`、`core-memory`、`core-skills`、`core-sentinel`、`core-agent`、`hands`、`app`。
- 概念页与事实的覆盖关系以 `insights.md` 文末映射表登记，不得有「被引用但无落点」的章节。

### REQ-4 导航与索引

- wiki 根 `index.md` 的 toctree 含 `concepts/index`、`examples/index`、`references/index` 与 `log`。
- 落库后在上层索引登记（`docs/knowledge/dev/tech/README.md` 的 Wiki 教程系列表）。
- 交叉引用一律相对路径，交付前通过链接检查。

### REQ-5 时效与版本锚定

- 源码无 tag，版本以 commit `580fdf7` + 日期锚定，写进 wiki 首页与 `docs/knowledge/dev/tech/phonepal-wiki/references/00-source-inventory.md`。
- `stale_after` 默认 +6 个月（2027-05-12）；上游仓库一旦大幅改动，须按同一方法重跑 R 阶段。

### REQ-6 只读与零侵入

- 不修改上游仓库、不提交 PR、不在 `external/` 下留下构建产物。
- 不把源码片段整段抄进知识库：只保留解释所需的短片段与方法签名。

## 交付物

| 交付物 | 路径 | 规模 |
|--------|------|------|
| Wiki 首页 | `docs/knowledge/dev/tech/phonepal-wiki/index.md` | 含包元信息、阅读路径与计数 |
| 概念教程 | `docs/knowledge/dev/tech/phonepal-wiki/concepts/00-overview.md` ～ `10-engineering-patterns.md` | 11 篇 |
| 示例 | `docs/knowledge/dev/tech/phonepal-wiki/examples/01-skill-anatomy.md` ～ `03-test-doubles.md` | 3 篇 |
| 信源与核验 | `docs/knowledge/dev/tech/phonepal-wiki/references/00-source-inventory.md`、`01-api-map.md`、`02-adversarial-review.md` | 3 篇 |
| 过程件 | 本目录 `facts.md`、`insights.md` | 82 条事实 + 4 条洞察 |

## 验收结果

| 验收项 | 结果 |
|--------|------|
| 事实条数 | 82 条（F-001～F-082），脚本按 `^F-\d{3}:` 计数复核一致 |
| 概念页 / 示例 | 11 / 3，与 `insights.md` 映射表一致 |
| 链接检查 | 2026-12-15 复跑 `check-links.py --path docs/knowledge/dev/tech/phonepal-wiki`：26 个 Markdown 文件、162 条本地引用全部有效，退出码 0 |
| 索引登记 | 已登记于 `docs/knowledge/dev/tech/README.md`；主题看板于 2026-12-15 补登记 |

## 已知差异与缺口

| 项 | 现状 | 处理口径 |
|----|------|----------|
| `insights.md` 头部 `source` 写 F-001～F-076 | 与 `facts.md` 实际 82 条不一致（头部为早期快照，后续补采未回改） | 以 `facts.md` 为准；不擅改过程件正文，登记于此 |
| 缺 `tasks.md` 与 `review.md` | 本次只补 `spec.md`；审查记录实际存在于 wiki `docs/knowledge/dev/tech/phonepal-wiki/references/02-adversarial-review.md` | 如需三件套齐备，另行补 tasks/review 并把审查记录回指 |
| 无实机运行验证 | `facts.md` 只描述代码；未安装 APK、未跑真机 | 若需行为结论，另立实测 spec |
| 上游无 tag | 版本只能靠 commit 锚定，长期可能失配 | 重跑前先确认 HEAD 是否仍为 `580fdf7` |

## 后续可选

1. 补 `tasks.md`（按 11 篇概念 + 3 示例拆任务并标注完成）与 `review.md`（引用 wiki 对抗审查四点结论），使本 spec 三件套齐备；
2. 把 `insights.md` 头部 `source` 回改为 F-001～F-082；
3. 若上游继续演进，按 REQ-5 重跑 R 阶段并更新 `stale_after`。
