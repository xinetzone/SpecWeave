---
okf_version: "0.2"
type: Reference
id: "meaning-design"
title: "人生意义设计：从「意义是什么」到「此刻可造什么」（OKF 教程知识包）"
description: "把一篇公众号提示词长文转为可溯源教程：60 条编号事实、4 条四元组洞察、2 个可迁移 Skill；厘清《人生意义设计课》的三层框架、那次关键提问改写与一份访谈型提示词的七层结构，附 12 项 P0 核验与四视角对抗审查"
status: "verified"
stale_after: "2027-12-15"
security_level: "public"
knowledge_type: "conceptual+procedural"
validation_status: "verified"
summary: "以方法论编排（R→I→E→V→C，depth=deep）沉淀「人生意义设计」OKF 教程知识包：60 条带来源客观事实（F-001~F-060）、16 个分级信源、4 条四元组洞察。核心结论：源文真正稀缺的不是那本书的观点，而是它做的一次提问作用域改写——把不可完成的「意义是什么」换成可交付的「当下可以多造什么」；那 5000 字手册的可靠性上限由用户输入的具体度决定，而非模型能力；第 4 个意义来源（形成性社群）无法由 AI 提供，这正是该工具最容易被误用的地方。本包对 12 项 P0 声明核验（6✅/4⚠️/2❌），两项 ❌ 均落在译名与机构称谓层，已在正文落实正确口径，故判 verified 而非 flagged。"
author: "SpecWeave Agent（方法论编排 session sc-20261215-meaning-design）"
source: "微信公众号文章 https://mp.weixin.qq.com/s/d-MoIMsMdxtR9qw3dn-8sg ；书籍官方页、作者署名书摘与访谈、OpenAI 与任天堂官方页等 16 个分级信源见 references/source-inventory.md"
source_url: "https://mp.weixin.qq.com/s/d-MoIMsMdxtR9qw3dn-8sg"
generated_by: "SpecWeave Agent / seven-concepts-cmd + blog-article-to-okf-wiki"
generated_at: "2026-12-15T14:00:00+08:00"
verified_by: "process:seven-concepts-v"
verified_at: "2026-12-15T14:00:00+08:00"
x-toml-ref: "../../../../.meta/toml/docs/knowledge/humanities/meaning-design/index.toml"
---

# 人生意义设计：从「意义是什么」到「此刻可造什么」（OKF 教程知识包）

> 一句话摘要：**这篇长文值得学的地方，不是那本书讲了什么，而是博主对它做的一次改写——把「人生的意义是什么」换成了「在我当下所拥有的生活里，我可以怎样创造多一点的意义」。**
> 那份能被跑 30 分钟、产出 6000 字的提示词，只是这次改写的载体。

- **编排 session**：`sc-20261215-meaning-design`
- **场景与链路**：场景 4 知识沉淀，`R→I→E→V→C（入库）`，`depth=deep`
- **采集时点**：2026-12-15（Asia/Shanghai）
- **事实编号**：F-001～F-060；信源键 [S01]～[S16]
- **产出形态**：5 篇原子教程 + 4 份信源/核验/审查记录 + 2 个原生 Skill + 变更日志 + 索引接入

> ⚠️ **本包未读原书正文**。中文版与英文原书均未获取，书中框架全部经由两位作者的**署名书摘（S03）、署名访谈（S12）、播客转录（S13）与课程讲义（S14）**转述，并逐条对到 F 编号。任何「原书练习的原文措辞」，本包都给不出，请回原书。

---

## 0. 快速导航：按你的问题出发

| 我想…… | 去读哪一篇 |
|---|---|
| 先弄清这本书的框架由哪几块组成 | [01 两个世界与四个来源](concepts/01-two-worlds-and-four-sources.md) |
| 知道那句「改写」到底动了什么、能不能搬走 | [02 提问重写](concepts/02-question-rewrite.md) |
| 拆开那份提示词，看它凭什么能聊 30 分钟 | [03 Prompt 七层解剖](concepts/03-prompt-anatomy.md) |
| 自己跑一次，并知道那份手册该怎么读 | [04 怎么跑一次，怎么读那份手册](concepts/04-run-and-read.md) |
| 知道什么时候**绝不该**用，以及哪些话不能引用 | [05 边界与口径](concepts/05-boundaries.md) |
| 逐条核对事实出处 | [事实台账](references/facts.md) |
| 核对每个信源的 URL、等级与失败项 | [信源台账](references/source-inventory.md) |
| 看 12 项 P0 核验与 2 项勘误 | [P0 核验报告](references/verification.md) |
| 看结论经受了哪些攻击、哪些被修正 | [V 对抗审查](references/adversarial-review.md) |
| 把这套方法带走复用 | [question-scope-rewrite](../../../../.agents/skills/question-scope-rewrite/SKILL.md) · [elicit-prompt-design](../../../../.agents/skills/elicit-prompt-design/SKILL.md) |

### 0.1 术语速查

| 术语 | 本包内的含义 | 常见混淆 |
|---|---|---|
| **事务世界 / 心流世界** | 两个同时可用的提问方式：问「接下来做什么」/ 问「此刻在发生什么」 | 不是「工作 vs 生活」的二分 |
| **四个意义来源** | 连贯一致、惊奇、心流、形成性社群——判断一个时刻算不算有意义的判据 | 不是「四种人生目标」 |
| **形成性社群**（formative community） | 支持彼此成长的空间；不是普通兴趣群，不是项目团队 | 源文译作「生长型社群」，中文版正式译名待核 |
| **Availability** | 主动保持敞开、不关闭可能性 | 源文译作「在场」，易与 mindfulness 的「临在」混同 |
| **Radical Acceptance** | 先承认事实如此，**不等于认可**（acceptance is not endorsement） | 不是「忍」、不是「认命」 |
| **时刻** | 意义的最小单位；分「提前营造」与「当场接住」两类 | 不是一个时间长度单位 |
| **焦点问题** | 值得花几个月到几年探索、不需要马上有答案的问题 | 不是 To-Do 里的待办 |

---

## 1. R 阶段摘要：事实清单

> G1 已通过：F-001～F-060 共 60 条，全部为可验证的客观陈述，无「因为/所以/导致」等因果推断词；源文观点显式标 `[作者表述]` / `[作者转述]`；书籍框架的来源一律指向作者自述材料而非原书本身。

| 组 | 区间 | 条数 | 内容 |
|---|---|---|---|
| A 源文与采集 | F-001～F-006 | 6 | 标题、账号、时间、URL 参数、结构、采集方式 |
| B 书籍与作者 | F-007～F-013 | 7 | 英文原书元数据、中文版元数据、两位作者身份、官方标语 |
| C 书中框架 | F-014～F-026 | 13 | 两个世界、五种心态、coherence 三件套、形成性社群、flow、Wonder 等式 |
| D 源文转述 | F-027～F-032 | 6 | 四来源中文表述、五心态中文译名、时刻二分、提问改写、失灵信念 |
| E Prompt 结构 | F-033～F-041 | 9 | 角色、6 条理念、7 条禁令、4 阶段、8 段输出、模型推荐、时长 |
| F 作者自测 | F-042～F-052 | 11 | 七处关键回答、手册读后感、强调「亲自读」 |
| G 核验与口径 | F-053～F-060 | 8 | GPT-6.2、火焰纹章新作、Roone 信条、机构称谓与译名差异 |

完整台账见 [事实台账](references/facts.md)，信源见 [信源台账](references/source-inventory.md)。

---

## 2. I 阶段：四条核心洞察

> G2 已通过：4 条各含 **陈述 / 证据（F 编号）/ 反常识 / 行动**，四个维度（命题工程、判据与流程之别、质量归因、伦理边界）互不重叠。

### I-1　真正被搬运的不是书的观点，是一次提问作用域的改写

- **陈述**：源文的核心动作是把「人生的意义到底是什么」改写成「在我当下所拥有的生活里，我可以怎样创造多一点的意义」（F-031）。这一次改写把命题从**名词性追问**变成**动词性追问**，从「无法验证的定义」变成「可试可改的方法」。
- **证据**：F-031（改写原句与「当下」的三重允许）、F-012（官方标语「Don't search for meaning. Design it.」同向）、F-034（Prompt 的六条理念全部围绕「时刻」而非「终极答案」）。
- **反常识**：直觉认为这类内容的价值在「书讲了什么」。但书里的框架（两个世界、四个来源、五种心态）都是**公开可查的既有知识**，真正新的、也是真正被这个博主贡献出来的，是那句问法的替换。
- **行动**：遇到任何「X 是什么」型的大问题，先做一次四步重写（判型 → 找隐含前提 → 换动词加限定 → 定一周内可完成的交付物），再决定要不要交给 AI。见 [02 提问重写](concepts/02-question-rewrite.md)。

### I-2　书给判据，Prompt 给采集流程，两者不可互换

- **陈述**：四个意义来源是**判据**（用来判断一个时刻算不算有意义），四种阶段提问是**采集流程**（用来把这些判据需要的素材问出来）。读过书不等于能做出这份手册——中间隔着一次工程转译。
- **证据**：F-017～F-022（判据层）、F-036（四阶段与问题数量上限）、F-035 第 2 条（追问「在哪、和谁、什么感觉」）、F-037（八段骨架）。
- **反常识**：通常以为「把书读完 + 让 AI 扮演专家」就能得到同样结果。实际上这份 Prompt 里最关键的几句全是工程约束（禁止一次抛完、禁止中途总结、采集完才合成），而它们在任何一本书里都不会写。
- **行动**：复用任何框架类内容时，先分清两件事：哪些是判据（靠读书获得），哪些是采集流程（必须自己设计或借用）。把判据直接塞给模型，只会得到一篇关于该框架的散文。

### I-3　输出质量的上限由输入的具体度决定，不由模型档位决定

- **陈述**：Prompt 反复要求「在哪、和谁、看见了什么、那一刻什么感觉」（F-035 第 2 条），并在输出端要求「不要复述他说过的话」（F-037）。两条合起来意味着模型只能重组用户给的素材。源文自己把关键变量放在「多说细节，越真诚、越具体，效果就越好」（F-041）。
- **证据**：F-035、F-037、F-041、F-052（强调亲自读），以及 F-042～F-049 这八条具体到可复用的自答。
- **反常识**：常识是「换更强的模型 = 更好的输出」。但这份 Prompt 里，模型只负责**组织**，素材完全由用户提供；一个把三件具体小事写下来的人，用普通模型得到的结果会超过一个什么都没准备、只换了顶配模型的人。
- **行动**：把成本前置到准备阶段——先写三个含「哪一天 / 和谁 / 什么感觉」的瞬间，再开始对话。见 [04 §1 开场前的准备](concepts/04-run-and-read.md)。

### I-4　第四个意义来源无法由 AI 提供，而这正是本工具最容易被误用的地方

- **陈述**：书里第四个来源是形成性社群（F-022，需要真实的人支持彼此成长）；而源文作者在「身边有谁可以聊这些」一问答「好像真的没有」，并称「这两年，我更多是在跟AI聊」（F-049）。一份用 AI 讨论「你需要真实关系」的提示词，其自身结构里就带着这个缺口。
- **证据**：F-022、F-049、F-037 第 7 段（「陪你一起变好的人」）、F-051（手册给的第一条建议是「真的开始做一个自己的游戏」）。
- **反常识**：这类工具的常见叙事是「AI 更懂我、更不会评判我」。但「不会评判」恰好是它的局限——它无法提供**被一个会不同意你的人看见**这种体验，而那才是形成性社群的定义。
- **行动**：把对话产物强制转成现实动作：读完手册先约一个人、定一个时间（手册第 5 段给出的「本月可完成的时刻」必须落到日历）。否则这次对话只增加自我叙事，不增加意义来源。

---

## 3. E 阶段：两个可迁移 Skill

> G3 已通过：两个模式各自具备触发场景、3～7 步核心步骤、≥3 条反模式、检验标准、跨域迁移示例与成熟度标注；均以原生 Skill 形态落盘并通过质量门。

| Skill | 一句话 | 萃取自 | 成熟度 |
|---|---|---|---|
| [question-scope-rewrite](../../../../.agents/skills/question-scope-rewrite/SKILL.md) | 把不可完成的终极命题改写成「在当前条件下可以怎样多一点 X」，并强制落成一个一周内可完成的交付物 | 源文那一次提问改写（F-031） | L1（单案例 + 三域迁移推演） |
| [elicit-prompt-design](../../../../.agents/skills/elicit-prompt-design/SKILL.md) | 设计「多轮采集 + 延后合成」的访谈型提示词：角色带禁令、单轮一问、分阶段采集、采集完才合成、交付物带段落骨架 | 源文 Prompt 的七层结构（F-033～F-039） | L1（单案例 + 七层拆解） |

**两者的关系**：`question-scope-rewrite` 解决「问什么」，`elicit-prompt-design` 解决「怎么问」。前者没有后者，得到一个好问题但你仍会一次性把它抛出去；后者没有前者，流程很漂亮但采集的是抽象自评。

---

## 4. V 阶段：四视角对抗审查（摘要）

> 完整问题清单、裁定与回归确认见 [V 审查记录](references/adversarial-review.md)。V 门结论：4 视角全覆盖、意见 10 条（≥5）、采纳 7 条并部分采纳 2 条（≥2）、驳回 1 条，**通过**。

主要修正：

1. **新增边界页并把心理健康声明前置**（魔鬼代言人）——原文只有一句「不是心理咨询」，本包升为独立章节并给出「什么时候停下来」决策树。
2. **把「未读原书正文」写进首页首屏**（魔鬼代言人）——初稿只在 references 里标注缺口，等于把最硬的限制藏起来。
3. **区分「判据层 / 采集层 / 本包提炼」三层口径**（老板视角）——初稿把本包反推的四步流程与书中框架混排，读者会误以为流程来自原书。
4. **补「对他人使用的伦理边界」**（未来视角）——这份 Prompt 一旦用于评估下属或候选人，真话前提即被摧毁；源文没有写，知识包必须写。
5. **补术语速查表与一页速查**（新人视角）——初稿直接进入框架，第一次接触的读者不知道「时刻」是单位而非时长。
6. **纠正两处引用错位**（魔鬼代言人）——初稿把「刷手机式的沉浸」挂到 F-035（禁令表），实为 F-036（提问流程）；把「想了很久」挂到 F-046（鲁尼信条），实为无编号的作者表述，已改标 `[作者表述]`。

---

## 5. 质量门与编排记录

| 门 | 标准 | 结果 |
|---|---|---|
| G1 | 事实 ≥20、无因果词、可溯源、数字/URL 完整、口径差异显式标注 | PASS（F-001～F-060 共 60 条，S01～S16；源文口径与权威口径并列保留；`[作者转述]` 显式标注） |
| G2 | 洞察 ≥3 且四元组完整、维度独立、含反常识与行动 | PASS（I-1～I-4：命题工程 / 判据与流程 / 质量归因 / 伦理边界） |
| G3 | 模式含适用与不适用边界、3～7 步、≥3 反模式、检验标准、跨域迁移、成熟度 | PASS（2 个原生 Skill，均 L1，附反模式与迁移矩阵） |
| V 门 | 4 视角、意见 ≥5 且具体、采纳 ≥2 并回归确认 | PASS（10 条意见，7 采纳 2 部分采纳 1 驳回，全部回归关闭或记录理由） |
| G4 | 产出原子化：单一职责文件、可独立验证、链接与命名规范、索引登记 | PASS（14 个原子 md + 14 份 TOML 镜像 + 2 个 Skill 包 + 双索引接入） |
| P0 核验 | 12 项送检，核心声明零失败 | PASS（6✅ / 4⚠️ / 2❌，两项 ❌ 在名词层，判 `verified`） |

**局限声明**：

1. 本包为概念性知识沉淀，**未读原书正文**（中英均未获取），书中框架全部经作者自述材料转述。
2. 源文的作者自测为 **n=1 单人案例**，不构成对这套 Prompt 效果的验证。
3. 「多数人 98% 时间在事务世界」为作者自述口径，无独立研究出处，不可作统计事实引用。
4. 源文 Prompt 为原作者作品，本包**不复现全文**，仅做结构拆解与短语级引用。
5. 中文版正文译名（formative community / Availability）本次未取得，正文保留英文并注明源文译名。
6. `stale_after: 2027-12-15`——到期需复核：书籍版本与译名、源文 Prompt 是否有更新版、GPT-6.2 后续档位变化。

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261215-meaning-design | msg=方法论编排开始：公众号提示词长文转 OKF 教程 + 萃取 Skill + 导出报告 | ctx={"scenario":"knowledge","topic":"meaning-design","depth":"deep"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261215-meaning-design | msg=场景4知识沉淀：全面学习+洞察+生成教程+萃取Skill | ctx={"matched":["全面学习","洞察","生成 okf wiki 教程","萃取可复用 skills","导出报告"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261215-meaning-design | msg=R→I→E→V→C 入库，depth=deep 不裁剪 | ctx={"chain":["R","I","E","V","C"],"depth":"deep"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=R | event=CONCEPT_COMPLETED | session=sc-20261215-meaning-design | msg=R阶段完成：60条客观事实+16信源+12项P0核验 | ctx={"facts":"F-001~F-060","sources":"S01~S16","p0":12}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G1 | event=GATE_PASSED | session=sc-20261215-meaning-design | msg=60条事实无因果词，源文/权威口径并列，作者转述显式标注 | ctx={"facts":60}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=I | event=CONCEPT_COMPLETED | session=sc-20261215-meaning-design | msg=I阶段完成：4条四元组洞察 | ctx={"insights":["I-1","I-2","I-3","I-4"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G2 | event=GATE_PASSED | session=sc-20261215-meaning-design | msg=4条洞察四元组完整、四维互不重叠 | ctx={"insights":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E | event=CONCEPT_COMPLETED | session=sc-20261215-meaning-design | msg=E阶段完成：question-scope-rewrite + elicit-prompt-design 两个原生 Skill | ctx={"skills":["question-scope-rewrite","elicit-prompt-design"]}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V | event=GATE_PASSED | session=sc-20261215-meaning-design | msg=4视角10意见，7采纳2部分采纳1驳回，含2处引用错位纠正 | ctx={"opinions":10,"adopted":7,"partial":2,"rejected":1}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G4 | event=GATE_PASSED | session=sc-20261215-meaning-design | msg=14原子md+14 TOML镜像+2 Skill包+双索引接入 | ctx={"md":14,"toml":14,"skills":2}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261215-meaning-design | msg=60事实/4洞察/2 Skill/12项P0(6✅4⚠️2❌)/4视角10意见/14原子文件 | ctx={"gates":["G1","G2","G3","V","G4"],"deliverable":"docs/knowledge/humanities/meaning-design/"}
```

```{toctree}
:maxdepth: 2
:hidden:

concepts/01-two-worlds-and-four-sources
concepts/02-question-rewrite
concepts/03-prompt-anatomy
concepts/04-run-and-read
concepts/05-boundaries
references/source-inventory
references/facts
references/verification
references/adversarial-review
log
```

## 相关

- [人文与心智分类索引](../index.md)
- [知识库首页](../../../index.md)
- [变更日志与已知缺口](log.md)
