# 「六小时闭环」拆解：一篇搞钱短文的六步动作、证据边界与可执行日循环

> **包元信息**（本页为 bundle 落地页，按 `check-frontmatter.py` 规范不带 YAML frontmatter，清单信息以本表登记）
>
> | 字段 | 值 |
> |---|---|
> | okf_version | `0.2` |
> | type | `Index` |
> | id | `six-hour-loop-wiki` |
> | category | `business` |
> | title | 「六小时闭环」拆解：一篇搞钱短文的六步动作、证据边界与可执行日循环（OKF 知识包） |
> | tags | 搞钱、副业、发布驱动、复利、纳瓦尔、信源核验、OKF |
> | status | `draft` ｜ maturity `L1-draft` |
> | stale_after | `2027-06-30` |
> | date / last_verified | `2026-12-15` / `2026-12-15` |
> | security_level | `public` |
> | knowledge_type | `conceptual+procedural` |
> | author | SpecWeave Agent（方法论编排 R→I→E→V→C，session `sc-20261215-six-hour-loop-wiki`） |
> | source | 一手：微信图片消息 S01（含主图）；外部：纳瓦尔访谈站 S02/S03；页面元数据 S04；检索未得记录 S05（见 [信源台账](references/source-manifest.md)） |
> | summary | 39 条事实（17 页面事实 + 10 作者主张 + 12 外部核验/检索未得）、5 个信源、5 条四元组洞察、1 个 L1 模式「发布驱动日循环」、7 篇原子教程 + 5 篇 reference、1 个可复用 Skill。核心结论：六步是**可执行的过程建议**，但「100 万 / 6 小时」没有任何样本与口径，纳瓦尔引语被从「回报来自复利」压缩成了「财富本质是复利」。 |
> | generated_at | `2026-12-15T15:30:00+08:00` |

> **一句话**：真正可迁移的不是「每天 6 小时就能赚 100 万」，而是一个更朴素的顺序——**先筛需求，再交一个最小作品，用可归因的反馈一次只改一个变量**。

- **编排**：`seven-concepts-cmd` 场景 4 知识沉淀（depth=standard），链路 `R→I→E→V→C`
- **采集时点**：2026-12-15（GMT+8）
- **事实编号**：F-001～F-039（[事实台账](references/facts.md)），源键 S01–S05
- **证据边界**：**零 P0**；唯一可逐字引用的是纳瓦尔两页访谈（F-028、F-029、F-032）；收益与工时两项 `unverified`
- **时效**：平台与账号事实冻结在 2026-12；机制层（先发布、按缺口学、单变量改）可长期使用

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 一分钟判断这篇短文值不值得信 | [00 总览](concepts/00-overview.md) |
| 知道这六步每一步到底要做什么 | [01 六步逐条拆解](concepts/01-six-steps.md) |
| 理解「为什么先发后学」、什么时候不该这样 | [02 发布优先的机制](concepts/02-publish-mechanism.md) |
| 核查 100 万、6 小时、纳瓦尔、一人公司 | [03 主张与证据](concepts/03-claims-and-evidence.md) |
| 把它用到写作 / 开源 / 产品 / 求职 | [04 迁移](concepts/04-transfer.md) |
| 避免把它做坏 | [05 反模式与风险](concepts/05-antipatterns.md) |
| 今天就排一个时间盒、定一条止损线 | [06 执行清单](concepts/06-daily-loop-checklist.md) |
| 逐条核对事实与信源 | [事实台账](references/facts.md) · [信源台账](references/source-manifest.md) |
| 看每条声明的核验结论 | [P0 核验报告](references/verification.md) |
| 看洞察怎么从事实推出来 | [知识地图](references/knowledge-map.md) |
| 看结论经受了哪些攻击 | [V 对抗审查](references/adversarial-review.md) |

## 1. 三条核心结论

1. **动作可借，承诺要剥离**：六条动作（搜、拆、学、发、测、盘）都能今天就做（F-012）；但「100 万」没有任何口径、周期与失败率（F-010、Q-01），只能当标题修辞。
2. **六步的真实结构是「发布优先」**：第 ③ ④ 步把学习后置到交付之后（F-021、F-022），机制是「学习范围由交付缺口决定」（I-2）；它的风险是方向偏移，因此第 ① 步必须补上三条件筛需求。
3. **纳瓦尔的复利被换了口径**：复利机制在本人页面逐字可证（F-028、F-029），但纳瓦尔对财富的定义是「睡后仍在赚钱的资产」（F-032）；「财富本质是复利」是把机制写成了定义（Q-03、C-01）。

## 2. 质量门

| 门 | 标准 | 结果 |
|---|---|---|
| G1 事实 | ≥20 条、可溯源、无因果词 | **PASS**（39 条：17 + 10 + 12，逐条带 S 编号） |
| G2 洞察 | ≥3 条、四元组完整、含反常识与行动 | **PASS**（5 条：收益锚点／发布优先／负反馈可归因／指标层级／复利三前提） |
| G3 模式 | 触发 + 步骤 + ≥3 反模式 + 检验 + 迁移 + 成熟度 | **PASS**（发布驱动日循环，六步六反模式，L1 附升级条件） |
| V 门 | 四视角、≥5 条意见、采纳 ≥2、回归 | **PASS**（11 条：采纳 7 / 部分 3 / 驳回 1） |
| G4 原子文件 | 单一职责、可独立验证、索引登记 | **PASS**（17 个文件 = 14 内容 + 3 目录 README；上层索引双登记） |
| 可复现性门 | 输入/过程/输出可定义且可核对 | **不通过** → 不建 `examples/`，改以执行清单替代 |

## 3. 局限声明

1. **单篇短文 + 两页访谈**。5 条洞察全部是 `[单源假设]`，没有实验数据，也没有行业基准。
2. **零 P0**。「100 万」「6 小时」「一人公司」三项都拿不到口径；公开检索未得同口径统计（F-034、F-035）。
3. **图文口径不一致**。卡片图说「一人公司闭环」，449 字正文不含该词（F-016、C-03）；本包不推测作者意图。
4. **不构成职业/投资建议**。涉及辞职、贷款、投入积蓄的决策，本包只给提问框架（05 篇 §3）。
5. **复查触发器**：2027-06-30 到期复查；若出现 ≥2 个独立实践者按 06 篇跑满 4 周并留下记录，把模式升级 L2。

## 4. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-overview
concepts/01-six-steps
concepts/02-publish-mechanism
concepts/03-claims-and-evidence
concepts/04-transfer
concepts/05-antipatterns
concepts/06-daily-loop-checklist
references/source-manifest
references/facts
references/verification
references/knowledge-map
references/adversarial-review
log
```

## 5. 编排记录（CMD-LOG）

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-six-hour-loop-wiki | msg=全面学习+洞察一篇微信搞钱短文并生成OKF wiki教程、萃取可复用Skill、导出报告 | ctx={"scenario":"knowledge","depth":"standard"}
[CMD-LOG] | step=S1 | event=SCENARIO_DETECTED | msg=场景4知识沉淀（"全面学习+洞察"+"生成教程"，非复盘非故障非重构）
[CMD-LOG] | step=S2 | event=CHAIN_SELECTED | msg=R→I→E→V→C（C为落盘交付与索引登记）
[CMD-LOG] | step=G1 | event=GATE_PASSED | msg=39条事实（17 page_fact + 10 author_claim + 12 external_fact），无因果词
[CMD-LOG] | step=G2 | event=GATE_PASSED | msg=5条四元组洞察，维度独立（收益锚点/发布优先/负反馈可归因/指标层级/复利三前提）
[CMD-LOG] | step=V | event=GATE_PASSED | msg=四视角11条攻击（4/4/2/1），采纳7/部分3/驳回1
[CMD-LOG] | step=G3 | event=GATE_PASSED | msg=发布驱动日循环六步六反模式，L1附升级条件
[CMD-LOG] | step=S99 | event=CHAIN_COMPLETED | msg=39事实/5洞察/1模式(L1)/7教程/1Skill | ctx={"gates":["G1","G2","G3","V","G4"],"deliverable":"docs/knowledge/business/six-hour-loop-wiki/"}
```

## 相关

- [商业与变现索引](../index.md)：本包所属分类
- [知识库首页](../../index.md)
- [生成日志与已知缺口](log.md)
