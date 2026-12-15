---
okf_version: "0.2"
type: Reference
id: "dan-koe-one-person-business-source-manifest"
title: "信源台账：1 篇公众号策展文 + 3 篇本人原文 + 5 篇第三方转述"
category: "business"
description: "登记本包 9 个信源的分级、采集口径、访问时点、可访问性与未采集缺口，说明为何全部收入/粉丝数字只能标 single-source。"
tags: [信源台账, 公众号, 核验, single-source, not-collected]
status: "draft"
stale_after: "2027-06-30"
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261215-dan-koe-one-person-business-wiki）"
source: "方法论编排 R 阶段采集记录"
summary: "S01 是公众号「星星和时间的朋友们」的 Dan Koe 金句摘编（一手页面，对『文章写了什么』权威，对『Dan Koe 的方法是否有效』只是转述）；S02–S04 为 Dan Koe 本人站点原文，S05–S09 为第三方报道/转述。9 个信源均为公开可读，无 P0 级独立审计数据。"
---

# 信源台账

> 本包的对象是一篇**二手的金句摘编**，不是 Dan Koe 本人论文，也不是他的收入审计。**金句可以逐字核对，收入与粉丝不能。**

## 1. 采集口径（执行前声明）

| 项 | 值 |
|---|---|
| 采集目标 | 对一篇指定公众号文章做系统学习、洞察与可迁移方法萃取 |
| 入口 | 用户直接给出的公开 URL |
| 公开性判定 | 无需登录、无需邀请码即可读全文 → 判为公开内容，走标准工作流 |
| 内容敏感度 | 公开人物与公开文章，无个人隐私、无商业秘密 |
| 访问时点 | 2026-12-15（GMT+8） |
| 停止规则 | 出现登录墙、验证码或限流即停止并登记 `not-collected`，不以搜索摘要补写正文 |
| 快照策略 | 不保存全文镜像，只登记元数据与短句级引用（引语逐字保留） |

## 2. 已采集信源

| ID | 信源 | 性质 | 等级 | 状态 |
|---|---|---|---|---|
| S01 | 公众号文章《Dan Koe：遍地是搞钱机会，可惜多数人只会卖时间》 | 二手策展（金句摘编 + 评论） | P1（对页面内容）/ P2（对 Dan Koe 方法） | collected |
| S02 | Dan Koe 本人文章《The One-Person Business Model (How To Productize Yourself)》 | 一手作者原文 | P1（对作者观点逐字） | collected |
| S03 | Dan Koe 本人文章《Working Less Helps You Make More Money (The 4-Hour Workday)》 | 一手作者原文 | P1（对作者工作习惯自述） | collected |
| S04 | Dan Koe 本人文章《The Most Profitable Niche Is You (How To Create Your Niche)》 | 一手作者原文 | P1（对文章标题/主题） | collected |
| S05 | 虎嗅《Dan Koe,末世圣徒:从反成功学到成功学大师》 | 第三方人物报道（含批评） | P2 | collected |
| S06 | Odaily《Dan Koe新文:AI加速淘汰单一技能后,普通人的护城河是什么?》 | 第三方编译转述 | P2 | collected |
| S07 | 虎嗅《什么是OPC?有哪些成功的OPC商业模式?》 | 第三方行业盘点 | P2 | collected |
| S08 | 喜马拉雅《油管大神DAN KOE的文章专栏》 | 第三方专栏简介 | P3 | collected |
| S09 | 今日头条《"做自己"的流水线:Dan Koe与创作者经济的真实性悖论》 | 第三方评论（含流量/收入拆解） | P3 | collected |

### 关键 URL 与元数据

| 项 | 值 |
|---|---|
| S01 URL | `https://mp.weixin.qq.com/s/dJ7p7IevfU1jZLEWlaN70A` |
| S01 标题 | Dan Koe：遍地是搞钱机会，可惜多数人只会卖时间 |
| S01 账号 / 署名 | 星星和时间的朋友们 / Star周星星（标注原创） |
| S01 发布时点 | 页面显示 2026 年 12 月 14 日 15:09，属地海南 |
| S02 URL | `https://thedankoe.com/letters/the-one-person-business-model-how-to-monetize-yourself/` |
| S03 URL | `https://thedankoe.com/?p=1292/` |
| S04 URL | `https://thedankoe.com/letters/the-most-profitable-niche-is-you-how-to-create-your-niche/` |
| S05 URL | `https://www.huxiu.com/article/4903110.html` |
| S06 URL | `https://www.odaily.news/zh-CN/post/5214427` |
| S07 URL | `https://www.huxiu.com/article/4859739.html` |
| S08 URL | `https://m.ximalaya.com/album/118431979` |
| S09 URL | `https://m.toutiao.com/article/7621548715777524258` |

## 3. 信源等级约定

| 等级 | 本包含义 |
|---|---|
| P0 | 官方文件、审计财报、可复算的一手数据 —— **本包无 P0** |
| P1 | 作者本人站点原文：对「作者说过什么」权威，对「作者多成功」只是自述 |
| P2 | 有编辑流程的第三方报道：可作交叉参照，不构成审计 |
| P3 | 自媒体/平台简介：仅作口径比对材料，不单独支撑结论 |

> **为什么不把「本人说」升级成 P0**：作者对「自己一天工作几小时」有第一手发言权，但同一条陈述也可以是产品叙事的一部分；「收入 1000 万美元」若无审计与年度口径，只能是 self-reported。**信源等级由可核验性决定，不由署名决定。**

## 4. 未采集清单（not-collected）

| # | 缺口 | 失败信号 | 后续允许动作 |
|---|---|---|---|
| N-01 | Dan Koe 收入与粉丝的审计级原始数据 | 全部数字来自本人披露或第三方转述，无财报、无平台官方数据 | 仅引用时标「本人披露/第三方转述」，不用于任何财务或投资判断 |
| N-02 | 引语 1 后三句与引语 4 的逐字原文出处 | 在 S02–S04 中未检索到逐字原文 | 只按「S01 中文转引」引用，不声称逐字 |
| N-03 | Substack「哲学类订阅第一」的排名依据 | 未检索到平台榜单或第三方排名 | 不引用该头衔；需要时以订阅数官方页替代 |
| N-04 | Dan Koe 的失败样本与学员成效数据 | 公开报道提及其失败经历（Kortex 烧掉约 300 万美元）但无系统样本 | 本包不给出「成功率」任何数字，也不做成功概率推断 |
| N-05 | 中文读者语境下的可行性证据 | 信源均为英文创作者生态语境 | 涉及职业与收入决策时，只提供提问框架，不提供承诺 |
