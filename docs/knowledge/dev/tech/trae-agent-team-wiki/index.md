# TRAE Agent Team 知识包：三层编队与已知边界

> **包元信息**（本页为 bundle 落地页，按 `check-frontmatter.py` 规范不带 YAML frontmatter，清单信息以本表登记）
>
> | 字段 | 值 |
> |---|---|
> | okf_version | `0.2` |
> | type | `Index` |
> | id | `trae-agent-team-wiki` |
> | category | `tech` |
> | title | TRAE Agent Team 知识包：三层编队、角色三件套与已知边界（OKF 知识包） |
> | tags | TRAE、Agent Team、团队助理、Subagent、Agent Flow、人机分工、OKF |
> | status | `draft` ｜ maturity `L1-draft` |
> | stale_after | `2027-03-13` |
> | date / last_verified | `2026-12-14` / `2026-12-15` |
> | security_level | `public` |
> | knowledge_type | `conceptual+procedural` |
> | author | SpecWeave Agent（七概念 R→I→E→V） |
> | source | 官方公众号/微博/视频号/社区公告 + 六个官方文档页 + 更新日志与文档索引 + 一篇第三方实测 + 本机客户端取证，台账见 [信源登记](references/source-manifest.md) |
> | summary | 62 条编号事实、15 个信源、5 条四元组洞察；8 篇原子教程 + 5 篇 reference。核心结论：Agent Team 新增的是「入口收敛 + 角色可配 + 流程可外化」这三件事，而 Flow 的配置语法、计费与权限均无官方口径；本包**没有任何 UI 实测**，操作步骤全部转述自公告，视频号仅文案可引。 |

> **一句话**：它卖的不是「更强的助手」，而是「按你的规则做事的团队」（F-003）；但规则怎么写、流程怎么配，官方还没给出可照做的规格。

- **编排**：七概念 `R→I→E→V→C`（事实采集 → 洞察 → 模式 → 对抗审查 → 落盘）
- **采集时点**：2026-12-14（Asia/Shanghai），功能处于逐步放量期
- **事实编号**：F-001～F-062（[事实台账](references/facts.md)）
- **信源编号**：S01～S15（[信源登记](references/source-manifest.md)）
- **证据边界**：全部操作步骤为公告转述；无本机 UI 实测（F-056）；视频号仅文案与互动数据可见、视频本体被扫码墙拦截（F-060）；Flow 触发语法、计费、企业版权限未核验

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 一分钟判断这功能跟我有没有关系 | [00 总览](concepts/00-overview.md) |
| 先知道能不能进得去、第一步做什么 | [01 上手顺序](concepts/01-getting-started.md) |
| 搞清楚团队里到底有谁、各自管什么 | [02 三层构成](concepts/02-team-anatomy.md) |
| 建团队、配角色、带教怎么安排 | [03 组队与角色配置](concepts/03-teaming-and-roles.md) |
| 把重复工作变成可复用流程 | [04 Agent Flow](concepts/04-agent-flow.md) |
| 卡片确认、并行、飞书、Mentor 是怎么回事 | [05 交互与外部入口](concepts/05-interaction-and-entry.md) |
| 判断哪些说法不能信、哪些要自己确认 | [06 边界与未核验](concepts/06-boundaries.md) |
| 把编队设计带走到别的系统 | [07 模式与反模式](concepts/07-patterns.md) |
| 逐条核对事实与信源 | [事实台账](references/facts.md) · [信源登记](references/source-manifest.md) |
| 看每条声明的核验结论 | [P0 核验报告](references/verification.md) |
| 看洞察怎么从事实推出来 | [知识地图](references/knowledge-map.md) |
| 看结论经受了哪些攻击 | [V 对抗审查](references/adversarial-review.md) |

## 1. 三条核心结论

1. **入口、执行、编排是三层，不是三个功能**：团队助理收敛交互、职能子 Agent 承担分工、Agent Flow 决定顺序与卡点（F-012～F-015）。
2. **分工的收益来自上下文隔离**：官方文档明确 Subagent 有独立上下文窗口、按 `description` 委派（F-031、F-032）；共享上下文会让审查与开发同源同错。
3. **结构与参数的可信度不同**：三层构成与组队方式有多源支撑；Flow 的触发语法、确认节点类型、计费与权限没有任何官方口径（F-054～F-056）。

## 2. 质量门

| 门 | 结果 |
|---|---|
| G1 事实可溯源 | 62 条编号事实，每条带 S 编号信源；页面事实与作者主张分开登记 |
| G2 洞察四元组 | 5 条，均含现象/机制/影响/建议，机制层标注 `[官方文档支撑]` 或 `[单源假设]` |
| V 门 对抗审查 | 四视角 10 条攻击，采纳 5、降级 3、驳回 2，见 [对抗审查](references/adversarial-review.md) |
| 可复现性门 | 两项判定均为否 → **不建立 examples/**，以编队设计练习替代 |
| 链接检查 | 全包相对链接可达（提交前执行 `check-links.py`） |

## 3. 局限声明

- 本包**不是产品规格**：公告（B 级）与官方文档（A 级）被明确区分，凡标注「单源」的结论不可升格为事实。
- 本包**不含实测**：采集时本机构建早于发布日，入口与流程均未在真实界面验证。
- 本包**不含计费与权限口径**：必须在订阅页、账单与企业版文档确认。
- 模式卡成熟度 L1，升级条件见 [07 模式与反模式](concepts/07-patterns.md)。

## 4. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-overview
concepts/01-getting-started
concepts/02-team-anatomy
concepts/03-teaming-and-roles
concepts/04-agent-flow
concepts/05-interaction-and-entry
concepts/06-boundaries
concepts/07-patterns
references/source-manifest
references/facts
references/verification
references/knowledge-map
references/adversarial-review
```

## 相关

- [技术类文档索引](../README.md)：本包所属分类
- [知识库首页](../../../README.md)
- [生成日志与已知缺口](log.md)
