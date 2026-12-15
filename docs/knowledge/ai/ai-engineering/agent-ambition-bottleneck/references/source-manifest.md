---
id: "agent-ambition-bottleneck-source-manifest"
type: Reference
title: "信源登记：Addy Osmani 野心瓶颈长文（S01～S21）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/agent-ambition-bottleneck/references/source-manifest.toml"
description: "本包全部事实的信源台账：一篇中文译介页、一篇未直接抓取的 X 原文、作者身份三源、以及电气化史/帝国大厦/英特尔/实验文化等 17 个外部核验源；逐项标注级别、可访问性与采集边界。"
status: verified
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: addy-essay
    - id: addy-identity
    - id: felix-essay
category: "ai"
tags: ["野心瓶颈", "信源登记", "OKF", "参考"]
date: "2026-12-15"
last_verified: "2026-12-15"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "21 个信源：1 篇中文译介页（正文 29,671 字节）、1 篇未被直接抓取的 X 原文、3 个作者身份佐证、16 个史实与数据核验源；含公开性声明、访问方式与 not-collected 失败清单。"
---

# 信源登记

> **公开性声明**：本包唯一的中文信源为微信公众号「Datawhale」公开文章（URL 无 `code`/`token`/邀请码等访问控制参数），其余为公开论文、官方页面、公开访谈与第三方报道。全部页面在**未登录**状态下取回，无验证码绕过、无付费墙。
> **采集时点**：2026-12-15（Asia/Shanghai），单次采集，无增量重跑。
> **原文状态**：S02 的 X 长文**未被直接抓取**（平台反爬），本包依据的是 S01 的中文译介；原文措辞层面的差异由 S03、S18 两个独立第三方引用交叉确认，未确认到段落级的忠实度。

## 信源总表

| 编号 | 信源 | 时点/版本 | 级别 | 可访问性 | 用途 |
|---|---|---|---|---|---|
| S01 | 微信公众号「Datawhale」《你的野心，才是 Agent 的瓶颈》`mp.weixin.qq.com/s/15oEhTEMd21UWjviyejAog` | 抓取 2026-12-15；正文去标签 29,671 字节 | B | 公开，未登录可读；defuddle 抽取成功 | 唯一的中文内容来源；F-001～F-128 除核验类外均出于此 |
| S02 | Addy Osmani，X 长文《Your Ambition is your Agent's Bottleneck》`x.com/addyosmani/status/2128026328871952420` | 发布 2026-12-02（由 S03/S18 佐证） | B | **未直接抓取**：X 平台对无登录抓取返回空壳 | 原文标题、发布日、链接；**未取正文** |
| S03 | Hacker News（Algolia 索引）对该 X 链接的收录条目 | 索引时间晚于发布 | C | 公开 | 证明链接与标题真实存在、发布窗口 |
| S04 | explainx.ai《Addy Osmani Joins Anthropic, Claude Code Team》 | 2026-09 | C | 公开 | 作者 2026-09-08 宣布加入 Anthropic 做 Claude Code |
| S05 | tomrochette.com 人物档案（Addy Osmani） | 更新 2026-11-07 | C | 公开 | 职务表述「Member of Technical Staff on the Claude Code team」 |
| S06 | Paul A. David，《The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox》论文 PDF | 1990（AER Papers & Proceedings） | A | 公开 PDF | 电气化—生产率滞后命题的一手来源 |
| S07 | World Economic Forum《The latest technology isn't enough…》 | 2019-04 | C | 公开 | 「group drive → unit drive」术语与滞后解释 |
| S08 | Engineering News-Record《The 'Race Into the Sky' That Built the Empire State Building》 | 公开报道 | C | 公开 | 410 天建成；1930-07 单月 22 层/22 工作日 |
| S09 | Empire State Building 官方历史页（esbnyc.com） | 官方站点 | A | 公开 | 1930-03-17 开工、1931 年完工 |
| S10 | Tim Ferriss Show 文字稿《Astro Teller (How to Think 10x Bigger)》 | 2018-06 | B | 公开 | 10× vs 10% 的原始表述与 X 的定位 |
| S11 | EE Times《Intel's at a Memory Crossroads - Again》 | 2020-10 | C | 公开 | 1985 年 Grove/Moore 退出 DRAM 的行业记述 |
| S12 | McKinsey《How CEOs can continually improve business performance》 | 公开 | C | 公开 | Intel 1980 年代初利润从 $198M 跌至 $2M 的口径 |
| S13 | Statsig 博客（引 Ronny Kohavi 口述） | 公开 | C | 公开 | 「Amazon 上超过 50% 实验未达预期」的二手转述 |
| S14 | Kohavi 公开幻灯片《Trustworthy Online Controlled Experiments…》 | 2019 | B | 公开 PDF | 微软口径：1/3 显著正向、1/3 持平、1/3 负向 |
| S15 | ABsmartly 访谈（Jonas Alves）+ Apollo 客户页 | 公开 | C | 公开 | Booking.com「任意时刻 1000+ 实验并行」 |
| S16 | Nielsen Norman Group《Why You Only Need to Test with 5 Users》 | 2000-03-18 | A | 公开 | 5 用户测试的经验法则与其本人限定 |
| S17 | Felix Rieseberg《How to be more ambitious: A tutorial for humans with models》 | 2026 | A | 公开 | 「10 倍已验证产出」概念的一手出处 |
| S18 | SNOK 周报 W49《Drobny druk》（波兰语技术周报） | 2026-12-04，更新 12-11 | C | 公开 | 独立确认文章日期、"można przeskakiwać szczeble, ale nie kontrole"（可跳台阶、不可跳检查） |
| S19 | Jordan Times《Alphabet's X lab chief sees Internet reaching billions》 | 公开 | C | 公开 | X 对「杀项目」给奖励/晋升的表述 |
| S20 | Slack 官方帮助页《What is Slack and how does it work?》 | 官方 | B | 公开 | Slack 源自 Glitch / Tiny Speck 的内部聊天工具 |
| S21 | Built In「X, The Moonshot Factory」公司文化页 | 2026 | C | 公开 | 「Rewarded Project Shutdowns」：关项目可获认可与奖金 |

## 级别定义

- **A**：一手权威（论文原文、官方站点、经验法则原始出处、当事人自述文章）。可逐页复核，是本包最稳的依据。
- **B**：第一方或准一手发布物（公众号译介、作者本人 X 帖、访谈文字稿、官方帮助页）。可引用为「作者/官方怎么说」，但不是可执行规格。
- **C**：第三方报道、二手转述、行业周报。只作交叉确认与线索，不单独支撑关键数字。
- **D**：本机取证（本包未使用）。

## 访问方式与可复现性

```powershell
# 中文译介页：defuddle 可稳定抽取，正文约 29KB
npx --yes defuddle parse "https://mp.weixin.qq.com/s/15oEhTEMd21UWjviyejAog?from=industrynews&color_scheme=light" --md `
  -o ".temp/exports/20261215-wechat-article/article.md"

# 原文 X 长文：无登录抓取返回空壳，本轮未取正文
# 复核建议：登录取 x.com/addyosmani/status/2128026328871952420 后人工比对四处：四级对照表、五堵墙、三信号、两组提示词
```

- 译介页正文抽取为「去标签纯文本」，**未保存原文全文镜像**，本包只保留转述与必要短语。
- 四级对照表（F-008）在译文中是图片，未做 OCR，故本包按**可核验的文字部分**重建该表，并在正文显著标注「表格为重建，非原文截图转写」。

## 失败与未采集清单

| 对象 | 状态 | 失败信号 | 重试边界 | 后续允许动作 |
|---|---|---|---|---|
| S02 X 长文正文 | `not-collected` | 无登录抓取返回空壳；平台需登录态 | 不绕过登录 | 有登录态时人工比对四处关键段落，回填 F 编号 |
| F-008 四级对照表原图 | `not-collected` | 图片承载、译文未展开 | 不做 OCR 猜测 | 拿到原文截图后逐格转写，替换本包的重建表 |
| 译文第一组提示词第 2 条 | `unverified` | 编号断裂（F-126） | 以原文为准 | 取得原文后补全，本包不臆造该条 |
| 「垃圾内容成本低 1000 倍」 | `single-source/flagged` | 作者主观观察，无计量口径 | 无外部源可核 | 只能作为作者判断引用，禁止写成统计事实 |
| 古登堡「几十年后书变便宜」 | `single-source` | 未找到本轮可引的具体研究 | 可补书籍史研究 | 保留为类比，不写成年份数据 |
| 帝国大厦「一周长好几层」 | `verified-low-precision` | 原文为概略表述 | — | 以 S08 的「单月 22 层/22 工作日」作为精确口径 |
