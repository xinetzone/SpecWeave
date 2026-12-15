# 行动优先：从「想太多」到「做得多」的决策与执行教程

> **包元信息**（本页为 bundle 落地页，按 `check-frontmatter.py` 规范不带 YAML frontmatter，清单信息以本表登记）
>
> | 字段 | 值 |
> |---|---|
> | okf_version | `0.2` |
> | type | `Index` |
> | id | `action-first-wiki` |
> | category | `business` |
> | title | 行动优先：从「想太多」到「做得多」的决策与执行教程（OKF 知识包） |
> | tags | 行动优先、过度思考、可逆性分诊、单点复利、金句信源、OKF |
> | status | `draft` ｜ maturity `L1-draft` |
> | stale_after | `2027-06-30` |
> | date / last_verified | `2026-12-15` / `2026-12-15` |
> | security_level | `public` |
> | knowledge_type | `conceptual+procedural` |
> | author | SpecWeave Agent（方法论编排 R→I→E→V→C，depth=standard；session `sc-20261215-action-first-wiki`） |
> | source | 一手：公众号图片型图文 S01（11 张有效内容页）；核验：S02–S11（见 [信源台账](references/source-manifest.md)） |
> | summary | 46 条事实（20 页面事实 + 14 作者主张 + 12 外部核验，零 P0）；4 条四元组洞察（想得深≠想得多／可逆性分诊／单点复利／金句经济）；1 个 L1 模式「可逆优先四步」（五反模式）；7 篇原子教程 + 5 篇 reference；2 个可复用 Skill。核心结论：可迁移的是动作顺序，不可迁移的是名人归属（马斯克/巴菲特在文内自相矛盾）与成效数字（30w/小 100w/90% 全部单方叙述）。 |
> | generated_at | `2026-12-15T16:30:00+08:00` |

> **一句话**：这篇图文真正能带走的不是「不赚钱的人脑子复杂」，而是一句可执行的判据——**当思考没有让待办清单变短时，它就是内耗**；接下来能收回的立刻做，收不回的先取证。

- **编排**：`seven-concepts-cmd` 场景 4 知识沉淀（depth=standard），链路 `R→I→E→V→C`
- **采集时点**：2026-12-15（GMT+8），核心信源一篇图片型图文 + 10 个核验信源
- **事实编号**：F-001～F-046（20 页面事实 + 14 作者主张 + 12 外部核验事实），源键 S01–S11
- **证据边界**：**零 P0**。4 段引语零段可逐字命中一手；1 段归属在标题与正文之间自相矛盾；全部成效数字为单一来源
- **时效**：人物与平台事实冻结在 2026-12；框架（三问判别器／可逆性分诊／单点任务卡）与具体人物、平台解耦，可长期使用

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 一分钟判断这包值不值得读、术语先对齐 | [00 总览](concepts/00-overview.md) |
| 搞清楚「内耗」到底长什么样、我算不算 | [01 复杂的脑袋](concepts/01-complex-mind-no-money.md) |
| 把「赚钱四件事」变成能执行的规则 | [02 赚钱四件事](concepts/02-four-things-of-money.md) |
| 看到别人的成功案例时，怎么拆出可搬的部分 | [03 案例拆解](concepts/03-case-analysis.md) |
| 判断 AI 该干什么、发布前该查什么 | [04 AI 时代](concepts/04-ai-era-existing-stock-dividend.md) |
| 判断我是在深想还是在空转 | [05 深度思考](concepts/05-deep-thinking-not-overthinking.md) |
| 直接拿模式卡、五条反模式、四问检验 | [06 模式与反模式](concepts/06-pattern-antipattern.md) |
| 核查四段引语的归属与数字口径 | [核验记录](references/verification.md) |
| 逐条核对 46 条事实的类型与定位 | [事实台账](references/facts.md) |
| 看 4 条洞察怎么从事实推出来 | [知识地图](references/knowledge-map.md) |
| 看结论经受了哪些攻击、哪些被驳回 | [V 对抗审查](references/adversarial-review.md) |

## 1. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-overview
concepts/01-complex-mind-no-money
concepts/02-four-things-of-money
concepts/03-case-analysis
concepts/04-ai-era-existing-stock-dividend
concepts/05-deep-thinking-not-overthinking
concepts/06-pattern-antipattern
references/source-manifest
references/facts
references/verification
references/knowledge-map
references/adversarial-review
log
```

## 2. R 阶段：46 条事实的分组

> G1 通过：三组分开记账，全部中性陈述，逐条可定位到信源章节或图页。**三类严格分账**——把作者主张当统计、把中文转述当名人原话，是本包要拦截的两类误读。

| 组 | 范围 | 主题 |
|---|---|---|
| A 组（`page_fact`） | F-001～F-020 | 元数据与图片型结构、五节标题、两个案例叙述、四段转述引语 |
| B 组（`author_claim`） | F-021～F-034 | 想太多/内耗、赚钱四件事、深度思考、单点复利、专注力修行 |
| C 组（`external_fact`） | F-035～F-046 | 同句其他转述页、巴菲特与马斯克可查证原话、Dan Koe 本人自述工时、检索未得项 |

逐条见[事实台账](references/facts.md)。

## 3. I 阶段：四条四元组洞察

| # | 陈述 | 反常识点 | 落在哪 |
|---|---|---|---|
| I-1 | 想得深≠想得多：区分标准是**有没有收敛到更小的行动集合** | 默认「想得久=想得周全」，实际只看输出形态——待办有没有变短 | [01](concepts/01-complex-mind-no-money.md) · [05](concepts/05-deep-thinking-not-overthinking.md) |
| I-2 | 思考成本应与决策的**可逆性**匹配：可逆立刻做、不可逆先取证、信息不足做小实验 | 不是「别想直接干」，而是把 90% 思考预算花在 10% 不可逆决策上 | [02](concepts/02-four-things-of-money.md) |
| I-3 | 单点复利：把工时从低复利事项转移到一件可复利的事，关键变量是**可累积性**而非工时 | 「每天 2-3 小时」不是少干就赚，而是换地方用时间 | [05](concepts/05-deep-thinking-not-overthinking.md) |
| I-4 | 金句经济：可迁移的是动作顺序，不可迁移的是归属与数字 | 低等级信源≠低价值信息——把它当假设生成器，别当证据 | [06](concepts/06-pattern-antipattern.md) |

完整四元组（陈述/证据/反常识/行动）与事实→洞察→模式映射见[知识地图](references/knowledge-map.md)。

## 4. E 阶段：模式与技能摘要

### 模式：可逆优先四步（Reversible-First，L1）

| 要素 | 摘要 |
|---|---|
| 四步 | 定性（三问判别）→ 分诊（可逆/不可逆/信息不足）→ 单点（单点任务卡）→ 验证（90 天三次复盘） |
| 五反模式 | 把准备活动当行动／把「先干起来」读成 All in／把名人归属当论据／AI 批量同质内容充数／同时调多个变量 |
| 四问检验 | 30 分钟内收敛到 1 个今天可做的动作？做错 1 周内能撤回？有单点任务卡且「本周不做」非空？90 天内 3 次复盘且每次只调一个变量？ |
| 迁移 | 求职转行／学生科研／组织试点／内容创作／个人理财（判据：动作当日可完成 + 结果可计数 + 一次一变量） |
| 成熟度 | **L1**。升级 L2 条件：≥2 个独立实践者完成 90 天执行并留下含失败样本的可核验记录 |

全文（边界、步骤详解、迁移表、四问检验）见[06 模式与反模式](concepts/06-pattern-antipattern.md)。

### 可复用 Skill（2 个，均 v1.0.0 / L1）

| Skill | 覆盖 | 何时用 |
|---|---|---|
| `action-first-triage` | 模式①②步：三问定性 + 三分类分诊 + 最小动作生成 | 纠结超过一周、方案比较做不完、迟迟不开始 |
| `single-leverage-task` | 模式③④步：单点任务卡 + 90 天验证表 | 事多但没产出、多项目并行、想砍掉不重要的事 |

## 5. V 阶段：对抗审查摘要

> 完整 11 条攻击与裁定见 [V 审查记录](references/adversarial-review.md)。V 门结论：4 视角全覆盖、意见 11 条（采纳 8 / 部分采纳 2 / 驳回 1）、**PASS**。

主要修正：① 两个案例降级为叙事并补失败样本缺口；② 显式披露作者利益相关并加读法三问；③ 补三问判别器、可逆性分诊与单点任务卡；④ 增加搬运内容的合规边界；⑤ 数字全部标 `single-source/unverified`；⑥ 补「AI 生成后人工校验」与同质化反模式；⑦ 平台依赖标注为审慎提示。

## 6. 质量门与编排记录

| 门 | 标准 | 结果 |
|---|---|---|
| G1 | 事实 ≥20、无因果词、可溯源 | PASS（46 条：A 20 + B 14 + C 12，全部定位到图页或信源章节） |
| G2 | 洞察 ≥3 且四元组完整、维度独立、含反常识与行动 | PASS（4 条：想得深≠想得多／可逆性分诊／单点复利／金句经济） |
| G3 | 模式含边界、3-7 步骤、≥3 反模式、检验、跨域迁移、成熟度 | PASS（可逆优先四步 + 5 反模式 + 四问检验，L1 附升级条件） |
| V 门 | 4 视角、意见 ≥5、采纳 ≥2 并回归确认 | PASS（11 条，采纳 8 + 部分 2 + 驳回 1，7 项修正回归关闭） |
| G4 | 原子文件、可独立验证、命名与链接规范、索引登记 | PASS（17 个文件 = 14 个内容文件〔index + log + 概念 7 + references 5〕+ 3 个目录 README；上层索引双登记） |

**局限声明**：

1. **核心信源是一篇图片型图文**。正文由 11 张有效内容页承载（23 个图页 URL 中其余为重复副本），不含任何出处或数据。
2. **四段引语零段可逐字命中一手**。标题署马斯克、正文称巴菲特，归属在文内自相矛盾（C-01）；纳瓦尔两段引语检索无果。
3. **两个案例都是叙事**。无账号、截图、时间线；30w 粉丝、小 100w、90% 全部为单一来源或不可核验量化。
4. **不构成职业或收入建议**。文中「存款不到 30 万就去做自媒体」是作者个人阈值，无失败样本。
5. **利益相关已披露**。作者自述「自媒体创业 10 年」，建议方向与其业务一致。
6. **复查触发器**：2027-06-30 到期复查；若两个 Skill 获得 ≥2 份独立实践者的 90 天记录（含失败样本）则升级 L2。

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-action-first-wiki | msg=全面学习+洞察一篇公众号图片型图文并生成OKF wiki教程、萃取可复用Skill、导出报告 | ctx={"scenario":"knowledge","depth":"standard"}
[CMD-LOG] | step=S1 | event=SCENARIO_DETECTED | msg=场景4知识沉淀（"全面学习+洞察"+"生成教程"，非复盘非故障非重构）
[CMD-LOG] | step=S2 | event=CHAIN_SELECTED | msg=R→I→E→V→C（C为落盘交付与索引登记；最小闭环R→I→C满足）
[CMD-LOG] | step=G1 | event=GATE_PASSED | msg=46条事实（20 page_fact + 14 author_claim + 12 external_fact），无因果词
[CMD-LOG] | step=G2 | event=GATE_PASSED | msg=4条四元组洞察，维度独立（想得深≠想得多/可逆性分诊/单点复利/金句经济）
[CMD-LOG] | step=V | event=GATE_PASSED | msg=四视角11条攻击（3/3/2/3），采纳8/部分2/驳回1
[CMD-LOG] | step=G3 | event=GATE_PASSED | msg=可逆优先四步+五反模式，L1附升级条件
[CMD-LOG] | step=S99 | event=CHAIN_COMPLETED | msg=46事实/4洞察/1模式(L1)/7教程/2Skill | ctx={"gates":["G1","G2","G3","V","G4"],"deliverable":"docs/knowledge/business/action-first-wiki/"}
```
