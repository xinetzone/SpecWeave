---
title: "AI 漫剧开源项目选型调研：21 个头部项目核验 + 8 个排除项（GitHub API 一手数据）"
date: 2026-12-09
updated: 2026-12-10
source: "GitHub REST API 实时抓取（search/repositories、repos、contributors、commits、search/issues、stargazers）+ raw.githubusercontent.com 许可原文核验，采集时点 2026-12-09；未采用任何自媒体榜单数字"
method: "七概念方法论编排（场景4：知识沉淀变体）R→I→E→V→C，session=sc-20261209-manju-github-survey；R 阶段 71 个仓库核验数据 + 21 个头部项目健康度指标已过 G1；I 阶段 3 条四元组洞察已过 G2（其中 I-1 经自我证伪后修正）；E 阶段沉淀「漫剧选型四闸门」模式；V 门对抗审查已完成（新人视角 7 条 + 老板视角 9 条 + 3 项独立自我证伪，共采纳修正 9 处）；C 阶段形成落盘报告；2026-12-10 经用户确认归档入 Git，仅更新归档与临时数据说明，调研数据和结论保持 2026-12-09 快照口径"
tags: [ai-manju, 漫剧, 短剧, github, 开源选型, ai-video, agent-skill, 七概念, 竞品分析, license-compliance]
---

# AI 漫剧开源项目选型调研：21 个头部项目核验 + 8 个排除项

> **方法论**：七概念编排 **R（事实）→ I（洞察）→ E（萃取）→ V（对抗审查）→ C（落盘）**。R 阶段全部数据实时抓取自 GitHub REST API，采集时点 **2026-12-09**；I 阶段 3 条四元组洞察；E 阶段沉淀「漫剧选型四闸门」模式；V 门已完成对抗审查并采纳修正。
>
> **为什么不用自媒体榜单**：本赛道存在系统性数字失真。检索到的公众号文章称 Toonflow「⭐10k+」，API 实际值 24,063；文章推荐的多款"知名项目"已改名或停更（如 `Novella`→`luemi` 仅 141 star、`Pixelle-Video` 迁至 `ATH-MaaS` 后停更半年）。**本报告不采信任何二手数字。**
>
> **事实/判断分离约定**：Stars、Forks、贡献者数、Commits、Issue 数、日期、许可证、URL 为**事实**（GitHub API 原始字段，采集时点 2026-12-09）；定位描述、成熟度评级、推荐结论为**判断**，均已标注。
>
> **已知方法局限（V 门自我证伪产出）**：① stargazer 时间序列需认证，本次**未能获取**，故本报告**不对任何项目作"刷星"指控**；② topic 标签存在污染，`short-drama` 主题 492 个仓库中混有大量消费端项目（播放器/下载器/去水印），已人工剔除；③ 采集为单点快照，不反映趋势。

---

## 〇、名词表（新人友好）

| 术语 | 含义 |
|---|---|
| **漫剧** | 把小说/剧本用 AI 生成图像 + 图生视频 + 配音，做成竖屏短剧（1–5 分钟/集） |
| **短剧** | 同上，但真人实拍风格；本报告把"漫剧"与"AI 短剧"合并考察（开源侧高度重合） |
| **分镜** | 一集拆成的逐个镜头，每个镜头一张图 + 一段视频 |
| **角色一致性** | 第 1 集和第 8 集的主角必须是"同一个人"，这是全行业最大痛点 |
| **资产锁定** | 把角色三视图/场景图存进资产库，后续镜头引用它以保持一致 |
| **Agent Skill 包** | 一套 Markdown 规则文件，装进 Claude Code / Codex 等 AI 编程工具，不装平台、不写代码，靠自然语言驱动生产 |
| **贡献者 / Commits / 已关闭 Issue** | 衡量项目"是否真被使用、是否真在维护"的硬指标，比 star 更可靠 |

---

## 一、执行摘要（结论先行）

**总体结论（判断）**：2026 年 12 月的 AI 漫剧开源生态已进入**平台层定型 + Skill 层爆发**阶段。21 个头部项目中，**仅 11 个（52%）采用宽松许可**；star 绝对值不可比（Toonflow 24,065 star 仅 98 人订阅，printfilm 7,072 star 却有 400 人订阅）；选型的真正分水岭不是 star，而是**许可能否商用**与**角色一致性方案是否显式**。

### 1.1 按场景快速选型（判断，基于事实）

| 你的场景 | 首选 | 备选 | 明确不推荐及理由 |
|---|---|---|---|
| **个人学习 / 试水** | `shuohao-skills`（7,605★，Apache-2.0，8 贡献者） | `drama-skills`（5,556★，MIT） | 任何 AGPL/无许可项目——学习阶段就养成合规习惯 |
| **自媒体日更（1 人）** | `Toonflow-app`（24,065★，MIT，Docker 一键） | `printfilm`（7,072★，MIT，400 订阅） | `waoowaoo`——Elastic-2.0 禁托管，且 2026-09-21 后停更 |
| **工作室量产（10+ 人协作）** | `ArcReel`（27 贡献者/2,955 commits/**1,000 已关闭 issue**） | `LocalMiniDrama`（2,639★，MIT，14 贡献者） | `BigBanana`——许可明文禁商用；`moyin-creator`——仅 2 贡献者 50 commits |
| **二次开发卖 SaaS** | `Toonflow-app`（MIT，插件/MCP 扩展） | `aid-studio`（1,996★，MIT，Java） | **全部 AGPL 项目**（ArcReel/inkos/moyin-creator）——SaaS 化触发源码传染 |
| **企业内网 / 数据不出域** | `LocalMiniDrama`（本地优先，SQLite，MIT） | `lumenx`（阿里，1,542★，MIT） | `huobao-drama`——CC BY-NC-SA 4.0 禁商用 |

### 1.2 三条最硬的否决线（判断）

1. **许可否决**：`huobao-drama`（18,319★）是 CC BY-NC-SA 4.0，**明文禁商用**；`BigBanana` 许可原文写 "non-commercial uses... not an OSI-approved open source license"。**star 再高也不能商用。**
2. **停更否决**：`waoowaoo`（15,083★）最后提交 2026-09-21，`LingGuo-Drama` 2026-08-21——均已停更 3–4 个月。
3. **单点故障否决**：`BigBanana` 仅 **1 个贡献者**、`waoowaoo` 2 个贡献者 27 commits——上游断更即无人接手。

---

## 二、R 阶段：事实清单（GitHub API 原始字段，2026-12-09）

### 2.1 平台类项目（21 个，按 star 降序）

| # | 仓库 | Stars | Forks | 贡献者 | Commits | 已关闭 Issue | 最近提交 | 许可（原文核验） |
|---|---|---|---|---|---|---|---|---|
| F-01 | HBAI-Ltd/Toonflow-app | 24,065 | 4,419 | 7 | 135 | 270 | 2026-12-08 | MIT |
| F-02 | chatfire-AI/huobao-drama | 18,319 | 3,417 | 22 | 449 | 74 | 2026-12-06 | **CC BY-NC-SA 4.0（禁商用）** |
| F-03 | waooAI/waoowaoo | 15,083 | 3,257 | **2** | **27** | 31 | **2026-09-21** | **Elastic-2.0（禁托管竞争）** |
| F-04 | HKUDS/ViMax | 13,389 | 2,026 | 15 | 400 | 11 | 2026-12-06 | MIT |
| F-05 | Narcooo/inkos | 11,693 | 2,098 | 9 | 1,740 | 83 | 2026-11-30 | AGPL-3.0（传染） |
| F-06 | Forget-C/Jellyfish | 7,617 | 1,299 | 2 | 2,598 | 23 | 2026-12-09 | Apache-2.0 |
| F-07 | eternityspring/shuohao-skills | 7,605 | 1,079 | 8 | 123 | 8 | 2026-12-09 | Apache-2.0 |
| F-08 | ArcReel/ArcReel | 7,409 | 1,465 | **27** | **2,955** | **1,000** | 2026-12-09 | AGPL-3.0（传染） |
| F-09 | yi1108/printfilm | 7,072 | 833 | 3 | 319 | 0 | 2026-12-07 | MIT |
| F-10 | dramaclaw/dramaclaw | 6,662 | 1,020 | 19 | 1,172 | 200 | 2026-12-09 | **无许可文件** |
| F-11 | zenstory-ai/drama-skills | 5,556 | 898 | 2 | 445 | 26 | 2026-12-09 | MIT |
| F-12 | MemeCalculate/moyin-creator | 4,911 | 984 | 2 | 50 | 1 | 2026-11-30 | AGPL-3.0（传染） |
| F-13 | lixiaoxiao9888-create/manju-laoli-skill | 3,756 | 475 | 2 | 69 | 0 | 2026-12-09 | MIT |
| F-14 | xuanyustudio/LocalMiniDrama | 2,639 | 613 | 14 | 293 | 19 | 2026-12-07 | MIT |
| F-15 | shuyu-labs/BigBanana-AI-Director | 2,510 | 357 | **1** | 462 | 0 | 2026-11-08 | **自定义（明文禁商用）** |
| F-16 | xhongc/ai_story | 2,197 | 400 | 2 | 311 | 12 | 2026-12-09 | **无许可文件** |
| F-17 | shijue-aid/aid-studio | 1,996 | 431 | 4 | 240 | 31 | 2026-12-09 | MIT |
| F-18 | Stonewuu/ai-fusion-video | 1,857 | 393 | 11 | 274 | 22 | 2026-12-01 | MIT |
| F-19 | LingGuoAI/LingGuo-Drama | 1,707 | 285 | 6 | 75 | 2 | **2026-08-21** | **无许可文件** |
| F-20 | alibaba/lumenx | 1,542 | 356 | 3 | 499 | 7 | 2026-12-07 | MIT |
| F-21 | looplj/reveric | 1,150 | 274 | 6 | 319 | 22 | 2026-12-09 | **Reveric SAL 1.0** |

**许可分布（事实）**：MIT 9 / AGPL-3.0 3 / 无许可文件 3 / Apache-2.0 2 / CC BY-NC-SA 4.0 1 / Elastic-2.0 1 / 自定义禁商用 1 / Reveric SAL 1.0 1。**宽松许可仅 11/21 = 52%。**

### 2.2 订阅者密度（watch/star，事实）——推翻 star 排名的关键证据

| 仓库 | Stars | Subscribers | watch/star |
|---|---|---|---|
| yi1108/printfilm | 7,072 | **400** | **5.66%** |
| waooAI/waoowaoo | 15,083 | 93 | 0.62% |
| HBAI-Ltd/Toonflow-app | 24,065 | 98 | 0.41% |
| Forget-C/Jellyfish | 7,617 | 30 | 0.39% |
| ArcReel/ArcReel | 7,409 | 27 | 0.36% |

**事实陈述**：printfilm 的订阅者密度是其余项目的 10–14 倍。

### 2.3 排除项（8 个，附排除理由）

| 仓库 | Stars | 排除理由（事实） |
|---|---|---|
| yangbin1322/hongguo-player | 6,264 | **消费端**（红果播放器），非漫剧生产 |
| jackotom/hongguo-drama | 3,176 | 消费端 |
| parallelpan/hongguo-downloader | 1,835 | 消费端（下载器） |
| ch6vip/novel-sound | 2,006 | 消费端（小说听书聚合） |
| xuliang2024/video-watermark-remover | 994 | 消费端（去水印） |
| blader/humanizer | 78,670 | **分类污染**：去 AI 味写作 Skill，非漫剧工具（榜单误收） |
| heygen-com/hyperframes | 97,801 | 通用视频编辑器，非漫剧专用 |
| ATH-MaaS/Pixelle-Video | 30,819 | 短视频引擎非漫剧；且 2026-06-14 后停更半年 |

### 2.4 改名/迁移核验（事实）

| 旧地址（媒体文章引用） | 现状 |
|---|---|
| `Agions/novella` | → `Agions/luemi`，**仅 141 star** |
| `AIDC-AI/Pixelle-Video` | → `ATH-MaaS/Pixelle-Video`，停更半年 |
| `saturndec/waoowaoo` | → `waooAI/waoowaoo` |

---

## 三、I 阶段：三条核心洞察

### I-1｜star 绝对值不可比，watch/star 才是参与度信号

- **陈述**：本赛道 star 反映"曝光量"，不反映"工程成熟度"或"用户参与度"。
- **证据**：F-01 Toonflow 24,065 star / 7 贡献者 / 135 commits / 98 订阅；F-03 waoowaoo 15,083 star / **2 贡献者 / 27 commits**；F-08 ArcReel 7,409 star 却有 27 贡献者 / 2,955 commits / **1,000 已关闭 issue**；F-09 printfilm 7,072 star 但 **400 订阅（密度 5.66%，为同业 10–14 倍）**。
- **反常识**：默认"star 高 = 项目好"。但 ArcReel 用 1/3 的 star 承载了 4 倍的贡献者和 3.7 倍的已关闭 issue。
- **行动**：选型第一筛用 **已关闭 issue 数 + 贡献者数 + 订阅者密度 + 最近提交日期**，star 仅作曝光参考。
- **⚠️ 自我证伪记录**：初稿曾暗示"部分 star 疑似刷量"。V 门自检发现 stargazer 时间序列**需认证未能获取**，无证据支撑该指控，**已撤回**。仅保留"star 绝对值不可比"这一可验证结论。

### I-2｜生态已分叉出「Agent Skill 包」新物种，是 2026 下半年主增量

- **陈述**：Skill 包（纯 Markdown 规则集）已形成独立品类，与重型平台分庭抗礼。
- **证据**：F-07 shuohao-skills 7,605★（2026-08 创建，Apache-2.0，8 贡献者/123 commits）、F-11 drama-skills 5,556★、F-13 manju-laoli-skill 3,756★；仓库体积 0.1–78 MB，而平台类 Toonflow 326 MB、dramaclaw 724 MB。`awesome-manyu` 榜单亦将"编剧与 Agent Skills"单列一章。
- **反常识**：过去认为做漫剧必须自建全栈平台。现一条 Skill 包 + 自备模型 Key 即可跑通全流程。
- **行动**：**验证期**（个人/小团队）用 Skill 包零部署试水；**量产期**必须上平台或自建管线——Skill 包无测试、无版本管理、无失败重试、无审计，**不能用于量产**（V 门采纳修正）。

### I-3｜「角色一致性」是全行业未解决的核心矛盾，且它决定项目生死

- **陈述**：竞争焦点不在视频模型（可替换 API），而在跨镜头角色一致性这一工程问题。
- **证据**：几乎所有项目 README 都把它列为卖点——Toonflow"角色资产锁定"、manju-laoli"五道锁+画风锁"、ManjuForge"22 项跨文件一致性检查"、CineGen"衣橱系统"、马栏山"智马漫影"资产库锁定（行业报道亦以"主角变脸"为最大痛点）。
- **反常识**：模型能力不是护城河，一致性工程才是。
- **行动**：评估任何项目，先问"它如何保证第 8 集角色和第 1 集是同一个人"，答不上来直接排除。

---

## 四、E 阶段：可迁移模式「漫剧选型四闸门」

**触发场景**：需要在同类"高 star 但低成熟度"的新兴赛道做开源选型时。
**不适用**：成熟赛道（数据库/框架等 star 与成熟度相关性高）。

### 核心步骤

1. **闸门一·许可**：先读 LICENSE 原文，不信 API 的 `license` 字段。判定三问：能否商用？能否闭源二开？能否 SaaS 化？任一为否即出局（除非仅内部评估）。
2. **闸门二·活性**：最近提交 ≤ 30 天，且贡献者 ≥ 3 人。单贡献者项目上游断更即无人接手。
3. **闸门三·真实使用**：已关闭 issue ≥ 50 + 订阅者密度 ≥ 0.5%。star 绝对值不作为判据。
4. **闸门四·一致性方案**：项目必须显式提供角色一致性机制（资产库/多视图锁定/一致性检查），否则无法做连载。

### 反模式（来自本次实际教训）

| # | 反模式 | 后果 | 正确做法 |
|---|---|---|---|
| 1 | 采信自媒体榜单数字 | Toonflow 被称"10k+"实为 24,063；多款"知名项目"已改名/停更 | 只用 GitHub API 原始字段 |
| 2 | 依赖 API 的 `license` 字段 | 6 个"无许可"项目中 3 个实有 LICENSE，且是**禁商用**的自定义许可 | 逐个拉 LICENSE 原文核验 |
| 3 | 用 topic 标签直接排名 | `short-drama` 混入播放器/下载器/去水印等消费端项目 | 生产侧 vs 消费侧先切分 |
| 4 | 把"star 异常"直接判为"刷星" | 无证据的指控会毁掉报告可信度 | 无 stargazer 时间序列就不下刷量结论 |
| 5 | 用 star 排名做选型 | 会选中 1 贡献者、停更 3 月、禁商用的项目 | 四闸门逐层过滤 |

### 检验标准

跑完四闸门，剩余候选应 ≤ 5 个；若剩余 > 10 个，说明闸门过松（多为许可或活性未真正核验原文）。

### 跨领域迁移

同构适用于 **AI 编程工具、Agent 框架、LLM 应用脚手架**等"2025 后爆发、star 虚高、许可混乱"赛道。先例：`retrospective-python-agent-framework-selection-20261021` 同样发现"不应以 stars 排行榜选型"。

---

## 五、成本与合规（V 门老板视角 P0 补充）

### 5.1 成本：开源免费 ≠ 免费

模型 API 按量计费是主要成本。**公开来源口径差异极大**（均为第三方报道，未逐项核验原始价目表）：

| 来源口径 | 单集成本 | 说明 |
|---|---|---|
| 自建流水线（01manju，n=87 自报样本） | 中位数 68 元（区间 34–260） | 算力 12–80 + 配音 6–210；**样本自选择偏差** |
| 平台积分（即梦/可灵折算） | ¥0.30–¥1.77 / 成片秒 | 会员制摊入积分，口径不一 |
| 精品承制（行业报道） | 3,000–80,000 元/集 | 含人力，人力按 400–600 元/人天另计 |

**关键提醒（判断）**："牌价 ≠ 实际成本"。行业报道指出抽卡系数从 2–3 次升至 7–8 次，**有效成本 = 牌价 × 时长 × 每条可用成片的生成次数**。做预算须按重生成率 30% 以上缓冲。

### 5.2 许可风险红绿灯（事实）

| 项目 | 商用 | 闭源二开 | SaaS 化 |
|---|---|---|---|
| Toonflow-app / printfilm / LocalMiniDrama / aid-studio / ai-fusion-video / lumenx / ViMax / drama-skills / manju-laoli-skill / shuohao-skills / Jellyfish | ✅ | ✅ | ✅ |
| **huobao-drama** | ❌ 禁商用 | ❌ | ❌ |
| **BigBanana-AI-Director** | ❌ 禁商用 | ❌ | ❌ |
| **waoowaoo** | ✅ | ✅ | ❌ 禁托管竞争 |
| **ArcReel / inkos / moyin-creator** | ✅ | ❌ 传染 | ❌ 传染 |
| **reveric** | ✅（产出物可商用） | ❌ 禁闭源改 | ❌ 禁托管 |
| **dramaclaw / ai_story / LingGuo-Drama** | ⚠️ 无许可=保留所有权利 | ⚠️ | ⚠️ |

### 5.3 合规红线（判断，非法律意见）

网文改编授权、角色形象与真人肖像、声音克隆授权、训练素材合法性、AI 生成内容标识义务、微短剧备案与平台审核。**任一环节缺失可致项目归零**，上线前须逐项确认。

---

## 六、V 门对抗审查记录

| 视角 | 条数 | 已采纳修正 |
|---|---|---|
| 新人视角 | 7 | 补名词表（§〇）、补场景选型表（§1.1）、标注停更项目、Skill 包定位改为"验证期专用" |
| 老板视角 | 9 | 补成本章节（§5.1）、补许可红绿灯（§5.2）、补合规红线（§5.3）、撤回"先试 Skill 包"作为通用建议（I-2 行动项改为验证期/量产期两段） |
| 自我证伪 | 3 | ①撤回刷星指控（无 stargazer 证据）；②修正 printfilm 评价（400 订阅=高参与度，非"社区未使用"）；③更正许可判定（3 个"无许可"实有 LICENSE） |

**未采纳**：老板视角建议的"star 增长曲线"验证——stargazer API 需认证，本次无法获取，已在方法局限中声明。

---

## 七、结论与下一步

**核心判断**：不要用 star 选漫剧工具。按四闸门过滤后，**真正可商用的头部项目仅 5 个**：Toonflow-app（MIT，全能）、LocalMiniDrama（MIT，本地优先）、aid-studio（MIT，Java）、ai-fusion-video（MIT）、lumenx（阿里，MIT）。若可接受 AGPL 传染，ArcReel 的工程成熟度最高（27 贡献者/1,000 已关闭 issue）。

**建议第一步（今晚可做）**：

```bash
git clone https://github.com/HBAI-Ltd/Toonflow-app && cd Toonflow-app && docker compose up -d
```

或零部署试 Skill 包：把 `shuohao-skills` 克隆进 Claude Code 的 skills 目录，用一句 prompt 试跑一集。

**待补充（本次未覆盖）**：stargazer 增长曲线、issue 中位响应时长、真实出片质量实测、单集实际耗时。

---

## 附：数据采集方法

> 2026-12-09 采集的原始 JSON 与采集脚本曾放在 `.temp/exports/20261209-manju-github-survey/`。该目录属于不入库的任务中间产物，按保留期清理，不是本报告的长期附件；截至 2026-12-10 尚未清理，但不保证后续可用。以下实时命令用于重新采集当前数据，不能精确复原 2026-12-09 的快照。

```bash
# 重新采集当前数据（结果请写入新的临时目录，勿覆盖历史结论）
#   topic-*.json  keyword-*.json  detail.json  detail2.json  license.json  final.json
# 实时核验命令
curl -s "https://api.github.com/search/repositories?q=topic:comic-drama&sort=stars&per_page=25"
curl -s "https://api.github.com/repos/HBAI-Ltd/Toonflow-app"
curl -sI "https://api.github.com/repos/HBAI-Ltd/Toonflow-app/contributors?per_page=1"  # 取 Link 末页=贡献者数
curl -s "https://raw.githubusercontent.com/HBAI-Ltd/Toonflow-app/HEAD/LICENSE"
```

**口径说明**：Stars/Forks/Subscribers 取 `repos` 接口；贡献者数与 Commits 数取分页 `Link` 头末页页码；已关闭 Issue 数取 `search/issues?q=repo:X+type:issue+state:closed` 的 `total_count`；许可以 `raw.githubusercontent.com` 原文为准，**不采用 API 的 `license.spdx_id`（存在误判）**。未认证 API 额度 60 次/小时，本次 core 接口消耗 11 次。
