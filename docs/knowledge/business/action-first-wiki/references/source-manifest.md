---
okf_version: "0.2"
type: Reference
id: "action-first-wiki-source-manifest"
title: "信源台账：1 篇图片型公众号图文 + 10 个核验信源"
category: "business"
description: "登记本包 11 个信源的分级、采集口径、访问时点、可访问性与未采集缺口，说明为何四段引语全部只能标「中文转述」、所有成效数字只能标 single-source。"
tags: [信源台账, 公众号, 图片型图文, 核验, single-source, not-collected]
status: "draft"
stale_after: "2027-06-30"
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261215-action-first-wiki）"
source: "方法论编排 R 阶段采集记录"
summary: "S01 是公众号「创业商机」的图片型图文（11 张有效内容页），对『文章写了什么』权威，对『名人真的这么说过吗』只是转述；S02–S11 为同名引语的其他转述页与三个可查证的一手/权威页（巴菲特简洁论、马斯克第一性原理、Dan Koe 本人文章）。11 个信源均公开可读，零 P0。"
---

# 信源台账

> 本包的对象是一篇**图片型公众号图文**（正文不在网页文本层，需逐图读取），不是名人访谈，也不是任何成效数据的出处。**金句可以追归属，成效数字不能。**

## 1. 采集口径（执行前声明）

| 项 | 值 |
|---|---|
| 采集目标 | 对一篇指定公众号图文做系统学习、洞察与可迁移方法萃取 |
| 入口 | 用户直接给出的公开 URL |
| 公开性判定 | 无需登录、无需邀请码即可打开 → 判为公开内容，走标准工作流 |
| 内容敏感度 | 公开文章、公开人物，无个人隐私、无商业秘密 |
| 访问时点 | 2026-12-15（GMT+8） |
| 采集方式 | curl 取页面 → 解析 `cgiDataNew` 元数据 → 下载 23 个图页 URL → 逐页读取（有效内容页 11 张） |
| 停止规则 | 出现登录墙、验证码或限流即停止并登记 `not-collected`，不以搜索摘要补写正文 |
| 快照策略 | 不保存全文镜像到 `docs/`；图页缓存在 `.temp/`，只登记元数据与短句级引用 |

## 2. 已采集信源

| ID | 信源 | 性质 | 等级 | 状态 |
|---|---|---|---|---|
| S01 | 公众号图文《马斯克"凡是不赚钱的人，脑子都非常复杂"》（创业商机） | 二手策展（金句 + 案例 + 评论），图片型 | P1（对页面内容）/ P2（对名人原话） | collected |
| S02 | 支付宝社区《巴老爷子说赚钱很容易，财富自由=少想+多做》 | 第三方转述（同句归巴菲特） | P3 | collected |
| S03 | BOSS 直聘企业页「长春市昕语百货店」发展历程段落 | 第三方转述（同句归巴菲特） | P3 | collected |
| S04 | 老虎社区用户主页帖「巴菲特说：凡是不赚钱的人，脑子都非常复杂」 | 第三方转述 | P3 | collected |
| S05 | The Motley Fool《87 Reasons We Love Warren Buffett》 | 权威引语汇编（含巴菲特简洁论原话） | P2 | collected |
| S06 | The Independent《Elon Musk uses this ancient critical-thinking strategy…》 | 权威媒体报道（含第一性原理原话） | P2 | collected |
| S07 | elonmuskarchive.org「Foundation with Kevin Rose — 2012-09-08」访谈实录 | 一手访谈转录 | P1（对马斯克原话） | collected |
| S08 | thedankoe.com《The One-Person Business Model (How To Productize Yourself)》 | 一手作者原文 | P1（对 Dan Koe 自述） | collected |
| S09 | thedankoe.com《Working Less Helps You Make More Money (The 4-Hour Workday)》 | 一手作者原文 | P1（对 Dan Koe 工作习惯自述） | collected |
| S10 | thedankoe.com Letters 归档页 | 一手站点目录 | P1（对文章是否存在） | collected |
| S11 | 新浪新闻微博转载页（ETF的微笑Pro77）「巴菲特：凡是不赚钱的人，脑子都非常复杂！」 | 社交平台转载汇编 | P3 | collected |

### 关键 URL 与元数据

| 项 | 值 |
|---|---|
| S01 URL | `https://mp.weixin.qq.com/s/9LRUh99qn17wHIgbjvuTbw` |
| S01 标题 | 马斯克"凡是不赚钱的人，脑子都非常复杂" |
| S01 账号 | 创业商机（`gh_dcbec6b90a63`） |
| S01 署名 | 无独立署名；正文自称「项目哥」 |
| S01 发布时点 | 页面 `create_time` 显示 2026-12-11 09:00 |
| S01 形态 | `item_show_type=8` 图片型图文；23 个图页 URL，有效内容页 11 张，其余为重复副本 |
| S02 URL | `https://render.alipay.com/p/yuyan/180020010001268694/index.html?commentId=2030096929340397DG95e930de76ef4dc5aa4c93f7c97d88a5` |
| S03 URL | `https://activity.zhipin.com/gongsi/03e5409f1c07b9f803B739W5GVA~.html` |
| S04 URL | `https://www.laohu8.com/m/user/4109775930456800/hot` |
| S05 URL | `https://www.fool.com/investing/2017/08/30/87-reasons-we-love-warren-buffett.aspx` |
| S06 URL | `https://www.the-independent.com/news/business/elon-musk-uses-this-ancient-criticalthinking-strategy-to-outsmart-everybody-else-a7990601.html` |
| S07 URL | `https://www.elonmuskarchive.org/video/foundation-kevin-rose-2012-09-08` |
| S08 URL | `https://thedankoe.com/letters/the-one-person-business-model-how-to-monetize-yourself/` |
| S09 URL | `https://thedankoe.com/?p=1292/` |
| S10 URL | `https://thedankoe.com/letters` |
| S11 URL | `https://www.sina.cn/media/1456671722` |

## 3. 信源等级约定

| 等级 | 本包含义 |
|---|---|
| P0 | 官方文件、审计财报、可复算的一手数据 —— **本包无 P0** |
| P1 | 本人文章/一手访谈实录：对「这个人说过什么」权威，对「这套方法有没有效」只是自述 |
| P2 | 有编辑流程的媒体：可作交叉参照，不构成效果证据 |
| P3 | 自媒体/社交平台转载：仅作「这句话在中文互联网怎么流传」的口径材料，不单独支撑任何结论 |

> **为什么不把「马斯克/巴菲特说过」当 P0**：一篇图片型图文里的四段引语全部是中文转述，没有时间、场合、媒体名或原文链接。**引语的可信等级由能否追到一手出处决定，不由被引者的名气决定。**

## 4. 未采集清单（not-collected）

| # | 缺口 | 失败信号 | 后续允许动作 |
|---|---|---|---|
| N-01 | 「凡是不赚钱的人，脑子都非常复杂」的英文原文与说话场合 | 中文转述遍布多个平台（S02–S04、S11），但检索未获得任何英文原文、股东信或访谈实录 | 只按「中文互联网流传、归属存疑」引用；不得写成「巴菲特原话」或「马斯克原话」 |
| N-02 | 纳瓦尔「财富来自清晰，而不是混乱」的一手出处 | 检索无结果；相近表述来自其他财经/播客内容（非本人原文） | 不引用该句作为论据；需要时改用可核验的纳瓦尔公开表述并另行核验 |
| N-03 | 「世界没有不可能，只是你还没找到底层逻辑」的英文原文 | 检索未获马斯克一手出处 | 只引用有实录的第一性原理表述（S07），不引用该句 |
| N-04 | Dan Koe「造物主极简进攻模式」的命名出处 | 检索未发现该名称；其站点有《Mental Minimalism – Stop Thinking》等相近主题文章（S10） | 按「S01 的中文概括」引用，不写成 Dan Koe 的命名模型 |
| N-05 | 「半个月 30w 粉丝」「靠广告赚了小 100w」「超过身边 90%」的原始记录 | 全部为作者单方叙述，无截图、后台数据或第三方报道 | 只作叙事案例引用；不得作为收益预期或成功率依据 |
| N-06 | 文章所用 AI 写作工具的名称、提示词与质量校验步骤 | 正文只写「做好选题、写好提示词、丢给 AI」 | 只描述分工原则；不给工具推荐 |
