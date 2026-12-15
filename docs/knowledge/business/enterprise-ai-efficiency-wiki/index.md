# 企业 AI 提效落地教程

> **包元信息**（本页为 bundle 落地页，按 `check-frontmatter.py` 规范不带 YAML frontmatter，清单信息以本表登记）
>
> | 字段 | 值 |
> |---|---|
> | okf_version | `0.2` |
> | type | `Index` |
> | id | `enterprise-ai-efficiency-wiki` |
> | category | `business` |
> | title | 企业 AI 提效落地教程：三笔账、四步一链、三次验证（OKF 知识包） |
> | tags | 企业AI提效、业务问题卡、人机分工、三次验证、四步一链、OKF、招募页批判阅读 |
> | status | `draft` ｜ maturity `L1-draft` |
> | stale_after | `2027-06-30` |
> | date / last_verified | `2026-12-14` / `2026-12-14` |
> | security_level | `public` |
> | knowledge_type | `conceptual+procedural` |
> | author | SpecWeave Agent（方法论编排 R→I→E→V→C，depth=standard；session `sc-20261214-enterprise-ai-efficiency-wiki`） |
> | source | 单篇公众号招募页 S01，台账见 [信源台账](references/source-manifest.md) |
> | summary | 35 条事实（23 页面事实 + 12 作者主张，零 P0）；4 条四元组洞察（产物链／归责边界／三次验收／信源性质）；1 个 L1 模式「四步一链」（七步五反模式）；7 篇原子教程 + 5 篇 reference。核心结论：提效的分界线不是 AI 能不能做，而是出错后能不能归责；验收周期是三次含异常输入，不是一次成功。全包无效果数据、无产品推荐、成熟度 L1。 |
> | generated_at | `2026-12-14T14:33:00+08:00` |

> **一句话**：这场活动真正设计的不是课程表，是一条**产物链**——问题卡 → 工具理由 → 含报错的实操记录 → 复跑行动卡，四件东西互为入参。链走完才叫落地，跑通一次不算。

- **编排**：`seven-concepts-cmd` 场景 4 知识沉淀（深度 standard），链路 `R→I→E→V→C`
- **采集时点**：2026-12-14 14:33（GMT+8），信源一篇公开公众号招募页
- **事实编号**：F-001～F-035（23 页面事实 + 12 作者主张），源键 S01/S02
- **证据边界**：**零 P0**。全文无任何量化效果数据（F-023），四条洞察均为单源机制假设
- **时效**：活动本体事实冻结在 2026-12；模式卡与三笔账不含产品名与日期，可长期使用

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 一分钟判断这个包跟我有没有关系 | [00 总览](concepts/00-overview.md) |
| 说不上来哪里最费时间，先把账算清 | [01 三笔账](concepts/01-three-accounts.md) |
| 拿到一张能判工具的问题卡（含已填样例） | [02 业务问题卡](concepts/02-task-card.md) |
| 按活的性质选工具，并划清人机责任边界 | [03 工具与边界](concepts/03-tool-and-boundary.md) |
| 一两天内跑通第一条流程 | [04 四步循环](concepts/04-four-step-loop.md) |
| 跑通一次之后，怎么验证、怎么推广 | [05 复跑与验证](concepts/05-rerun-and-verify.md) |
| 拿走模式卡、避开 5 条反模式、学会读这类招募页 | [06 模式与反模式](concepts/06-pattern-antipattern.md) |
| 核查信源、冲突项与缺失数据 | [信源台账](references/source-manifest.md) · [P0 核验](references/verification.md) |
| 逐条核对 35 条事实的类型与定位 | [事实台账](references/facts.md) |
| 看洞察怎么从事实推出来 | [知识地图](references/knowledge-map.md) |
| 看结论经受了哪些攻击、哪些被驳回 | [V 对抗审查](references/adversarial-review.md) |

## 1. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-overview
concepts/01-three-accounts
concepts/02-task-card
concepts/03-tool-and-boundary
concepts/04-four-step-loop
concepts/05-rerun-and-verify
concepts/06-pattern-antipattern
references/source-manifest
references/facts
references/verification
references/knowledge-map
references/adversarial-review
log
```

## 2. R 阶段：35 条事实的分组

> G1 通过：A 组 23 条页面事实、B 组 12 条作者主张，全部无因果词与评判词，逐条可定位到页面章节。**两类严格分账**——把 B 组当 A 组读，会得到「已被证实的方法论」的错觉。

| 组 | 范围 | 主题 |
|---|---|---|
| A 组（`page_fact`） | F-001～F-023 | 活动本体、议程、交付物、价格、边界；含页面自身的 3 处不一致（F-006/F-007、F-008/F-003、F-014）与「零效果数据」（F-023） |
| B 组（`author_claim`） | F-024～F-035 | 三个常见结果、三笔账、先卡后器、人机三问、四个卡点、四步与交接物、三次验收、可验性、责任留人、方法定义、卡点优于案例 |

逐条见[事实台账](references/facts.md)。

## 3. I 阶段：四条四元组洞察

| # | 陈述 | 反常识点 | 落在哪 |
|---|---|---|---|
| I-1 | 真正被设计的是**产物链**，不是课程表；验收标准从「听懂没」换成「下一段能不能接着用」 | 直觉认为培训价值在内容密度，于是把议程排满；这里先声明验收物，再倒推议程 | [04](concepts/04-four-step-loop.md) |
| I-2 | 分界线不是「AI 能不能做」，而是「出错后能不能归责」 | 按技术可行性划线会得到**不同**的集合：不可归责的环节交出去，等于把风险转移给个人 | [03](concepts/03-tool-and-boundary.md) |
| I-3 | 验收周期是**三次且含一次输入不完整**，不是一次成功 | 多数落地清单把「跑通」当里程碑；这里把跑通降级为起点 | [05](concepts/05-rerun-and-verify.md) |
| I-4 | 这是销售页：方法论可用，成熟度必须另标 | 恰恰因为它是销售页，作者把客户最常踩的坑讲得比学术材料更直白——低等级信源 ≠ 低价值信息 | [06](concepts/06-pattern-antipattern.md) |

完整四元组（现象/机制/影响/建议）与三层知识地图见[知识地图](references/knowledge-map.md)。

## 4. E 阶段：模式摘要

### 模式：四步一链（Four-Step Deliverable Chain，L1）

| 要素 | 摘要 |
|---|---|
| 七步 | 算三笔账选一件事 → 写问题卡 → 判活的性质（四类）→ 答三问（谁担/谁查/何时禁用）→ 试跑留报错 → 写复跑卡 → 三次验证后推广 |
| 五反模式 | 演示驱动倒置／单次成功即推广／只写能做什么不写错了谁担／经验留在个人身上／把招募页当案例研究 |
| 三问检验 | 有别人照着能做的卡？有含报错原文的记录？有具名验收人与第一周动作？ |
| 迁移 | 设备点检 / 新员工带教 / 客户交接（判据：做对了有客观标准 + 出错有人承担） |
| 成熟度 | **L1**。升级 L2 条件：≥2 个独立组织跑完三次验证并留下可核验记录，且报错类型分布可比较 |

全文（边界、步骤详解、迁移表、招募页两栏读法）见[06 模式与反模式](concepts/06-pattern-antipattern.md)。

## 5. V 阶段：对抗审查摘要

> 完整 11 条攻击与裁定见 [V 审查记录](references/adversarial-review.md)。V 门结论：4 视角全覆盖、意见 11 条（采纳 8 / 部分采纳 2 / 驳回 1）、**PASS**。

主要修正：① 成熟度统一降为 L1 并单列缺失数据清单；② 冲突项不替页面择一，两处原文并列；③ 四步链加前置条件声明（本链解决「会做但没跑通」，不解决「不想做」）；④ 问题卡补填写规则+已填样例+三种填错；⑤ 四个产品名降为「活的性质」四分类的示例；⑥ 补最小脱敏四项与禁用清单责任人；⑦ 复跑给不依赖外部社群的自组织版本；⑧ 驳回「替读者判断这场活动值不值」。

## 6. 质量门与编排记录

| 门 | 标准 | 结果 |
|---|---|---|
| G1 | 事实 ≥20、无因果词、可溯源 | PASS（35 条：A 组 23 + B 组 12，全部定位到页面章节） |
| G2 | 洞察 ≥3 且四元组完整、维度独立、含反常识与行动 | PASS（4 条：产物链／归责边界／验收周期／信源性质） |
| G3 | 模式含边界、3-7 步骤、≥3 反模式、检验、跨域迁移、成熟度 | PASS（四步一链，七步五反模式，L1 附升级条件） |
| V 门 | 4 视角、意见 ≥5、采纳 ≥2 并回归确认 | PASS（11 条，采纳 8 + 部分 2 + 驳回 1，10 项改进全部回归关闭） |
| G4 | 原子文件、可独立验证、命名与链接规范、索引登记 | PASS（17 个文件 = 14 个内容文件〔index + log + 概念 7 + references 5〕+ 3 个目录 README；上层索引已登记） |

**局限声明**：

1. **单信源、零实证**。全部事实来自同一篇活动招募页；四条洞察是机制假设，不是实证结论。
2. **零效果数据**。页面未给出人数、转化率、成本节省、时长缩短中的任何一项（F-023）。本包拒绝代拟任何「提效 X%」类表述。
3. **页面自身有 4 处不一致**（C-01 日期 19/20、C-02 主办/联办角色、C-03 议程重复占格、C-04 标题已修改），本包并列保留原文，不替其择一。
4. **无产品推荐**。Codex/WorkBuddy/Octop/AI 智能体团队仅作为「某类活」的示例出现，本包不做能力排名，亦不构成采购建议。
5. **非合规意见**。最小脱敏四项是降低风险的最小集合；医疗、金融等强监管行业须按行业规范升级。
6. **复查触发器**：活动举办后（2026-12-20 之后）核对实际执行与本页描述是否一致；2027-06-30 到期复查；若获得 ≥2 个组织的三次验证记录，升级 L2。

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261214-enterprise-ai-efficiency-wiki | msg=全面学习+洞察一篇企业AI提效活动招募页并生成OKF wiki教程 | ctx={"scenario":"knowledge","depth":"standard"}
[CMD-LOG] | step=S1 | event=SCENARIO_DETECTED | msg=场景4知识沉淀（"生成…教程"+"全面学习"，非复盘非故障非重构）
[CMD-LOG] | step=S2 | event=CHAIN_SELECTED | msg=R→I→E→V→C（E在V后，C为落盘交付；最小闭环R→I→C满足）
[CMD-LOG] | step=G1 | event=GATE_PASSED | msg=35条事实（23 page_fact + 12 author_claim），无因果词，单信源S01
[CMD-LOG] | step=G2 | event=GATE_PASSED | msg=4条四元组洞察，维度独立（产物链/归责/验收周期/信源性质）
[CMD-LOG] | step=V | event=GATE_PASSED | msg=四视角11条攻击（3/3/3/2），采纳8/部分2/驳回1，成熟度降L1
[CMD-LOG] | step=G3 | event=GATE_PASSED | msg=四步一链七步五反模式，L1附升级条件
[CMD-LOG] | step=S99 | event=CHAIN_COMPLETED | msg=35事实/4洞察/1模式(L1)/7教程/13原子文件 | ctx={"gates":["G1","G2","G3","V","G4"],"deliverable":"docs/knowledge/business/enterprise-ai-efficiency-wiki/"}
```
