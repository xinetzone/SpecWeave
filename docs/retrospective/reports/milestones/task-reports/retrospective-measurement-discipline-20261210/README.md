---
id: "docs-retrospective-reports-milestones-task-reports-retrospective-measurement-discipline-20261210-readme"
title: "复盘：把「这次数据凭什么能用」变成前置门——工业质检级联 MVP 的测量纪律"
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/milestones/task-reports/retrospective-measurement-discipline-20261210/README.toml"
source: "../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md"
---

# 复盘：把「这次数据凭什么能用」变成前置门

> **链路**：固定链路 R→I→K→P→M（`/retro-to-assets-cmd`），session `sc-20261210-assets`
> **来源**：本会话对「工业质检两段级联 MVP」调研包（15 章）、参考实现、压测工具链的全部改动，
> 事实 34 条（[facts.md](facts.md)），洞察 3 条（[insights.md](insights.md)）。
> **敏感度**：公开（技术复盘，无私有数据），产出全部入根 `docs/`。

## 1. 一句话结论

这场实践的真正产出不是 15 章 wiki 或 152 个测试，而是**发现「测量纪律」缺了第 0 步**：
以往我们把力气花在"怎么测得更准"（交替、多轮、长跑、效度自检），却从未先判定
**这台机器此刻凭什么允许我出数**。补上这一步后，同一批代码的数字从不可用到可用，
并且暴露出两处已经写进文档的错误结论。

## 2. R 阶段：事实（34 条，摘关键）

完整的编号台账见 [facts.md](facts.md)，均无因果词、均可追溯到 commit / JSON / 章节事实号。

| 组 | 关键事实 |
|---|---|
| 交付规模 | 当日 30 笔提交中 23 笔属本会话；wiki 12→15 章；事实台账 F-001~F-096；测试 51→152 项（F-001~F-004） |
| 一致性审查 | 6 类机械检查（初版 4 类，2026-12-11 补索引声明区间与跨目录计数副本）；修前检出 6 处不一致，含事实编号重号、3 章未进 toctree、索引计数过期（F-005~F-010） |
| 机器争用 | 争用窗口：单轮 817.9 ms、3 轮中位 998.1 ms，安静基线 225.9 ms，偏高 3.62×/4.42×；7/7 组合离散 18.2%~43.2%（F-011~F-014） |
| 测法缺陷 | 交替用错域：轻组合三轮 247/492/556 ms，同组合连跑后 271.8 ms、离散 1.6%（F-015~F-018） |
| 结论修正 | int8 比值随骨干变号（1.44~2.07 vs 0.67~0.89）；640+P2 由 275.0 → 112.3 ms，逆序消失（F-019~F-023） |
| fp16 长跑 | stable：25.23 ms、1316.1 图/秒、0/20 功耗墙（F-024~F-027） |
| 操作事故 | 默认输出路径覆盖受跟踪产物（已按 blob 还原）、残留 index.lock（已核验后清除）（F-028~F-031） |

## 3. I 阶段：三条洞察（四元组见 [insights.md](insights.md)）

| 编号 | 洞察 | 反常识点 |
|---|---|---|
| I-1 | 多轮测量修不了系统性偏移，只有资格判定能 | 多轮给出的"更稳"是**更自信的错误**——本次三轮中位比单轮更差 |
| I-2 | 异质子群求平均会把方向性结论抹成「打平」 | 「基本持平」听上去最谨慎，其实是信息量最低、最误导的结论 |
| I-3 | 「交替测量」有适用域，越界后它自己变成污染源 | 上一轮总结出的正确做法，在跨量级批测里造成 2 倍高估 |

三条的共同结构：**资格（能不能测）→ 聚合（能不能这样平均）→ 编排（用什么顺序测）**，
任何一步缺失，后面的结论都会以"看起来更严谨"的形式错下去。

## 4. K 阶段：可复用 Skill（更新，非新建）

| 项 | 内容 |
|---|---|
| 目标 | `.agents/skills/bench-claim-discipline/`（查重后确认同族已存在，按 update 处理，不新建第二份） |
| 版本 | v1.3.0 → **v1.4.0** |
| 新增 | **S0 窗口资格门**（占用<10% / 离散≤15% / 物理不变量）、误判表 +3、反模式 +3（11~13）、Gotchas +3、检验项 +2 |
| 修正 | S3「两组对比必须交替」补适用域：**同量级交替、跨量级分组**；工具默认值改为 `--order grouped` |
| 登记面 | `CHANGELOG` v1.99、`README` 行 v1.4.0、`02-skills.md` 步骤 5→6 与触发词、`.meta/toml` 镜像 1.4.0 |
| 门禁 | `check-skill-quality.py --score --threshold 100` → **100/100、退出码 0**；链接门 0 断链 |

> 为什么是更新而不是新建？K 阶段的前置查重发现 `bench-claim-discipline` 正是同一问题的宿主
> （它已有交替、多轮、长跑、效度自检四层），新建会产生第二份会漂移的真相。

## 5. M 阶段：沉淀模式

| 项 | 内容 |
|---|---|
| 模式 | [测量窗口资格门](../../../../patterns/methodology-patterns/measurement-window-eligibility.md)（`bp-measurement-window-eligibility`） |
| 层级 | L1-draft（单案例，跨域迁移示例 4 条，待第二独立案例升级 L2） |
| 结构 | 触发场景（适用/不适用）· 核心 4 步 · **5 条反模式** · 5 项检验标准 · 4 领域迁移示例 |
| 索引 | 已登记 `patterns/methodology-patterns/index.md` 模式清单 |
| 与相邻模式分工 | 破坏性探针门管「校验器会不会装死」，本模式管「数据能不能进」，静默失效面盘点消费本模式信号 |

## 6. 计数一致性

| 项 | 数值 | 出现位置 |
|---|---|---|
| R 事实条数 | 34 | 本文 §2、`facts.md` 合计行 |
| I 洞察条数 | 3 | 本文 §3、`insights.md` 三条 |
| K 版本 | v1.4.0 | 本文 §4、SKILL.md frontmatter、README 行、TOML 镜像 |
| K 门禁得分 | 100/100 | 本文 §4、CHANGELOG v1.99 条目 |
| M 模式编号 | bp-measurement-window-eligibility | 本文 §5、模式页 frontmatter、索引行 |

## 7. 未验证项（如实列出）

| 项 | 状态 |
|---|---|
| 模式升级到 L2 | 需第二独立案例；本模式当前只有一次实践支撑 |
| 真实缺陷数据上的召回（MVP A-1/A-2） | 阻塞于用户提供数据与权重 |
| 目标工控机锁频（GPU A-3） | 阻塞于管理员权限 |
| fp16 在更大骨干（convnext_tiny）上的保真度 | 未测，优先级低 |

## 8. 关联

- 事实与洞察：[facts.md](facts.md) · [insights.md](insights.md)
- 上游复盘包：[MVP](../retrospective-edge-vision-cascade-mvp-20261210/README.md) · [GPU](../retrospective-edge-vision-gpu-path-20261210/README.md)
- 调研包：[15 章 wiki](../../../../../knowledge/ai/engineering/industrial-inspection-cascade-wiki/index.md)
- Skill：[bench-claim-discipline v1.4.0](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/bench-claim-discipline/SKILL.md)
- 模式：[测量窗口资格门](../../../../patterns/methodology-patterns/measurement-window-eligibility.md)
