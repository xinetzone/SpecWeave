---
okf_version: "0.2"
type: Reference
id: "ai-physical-world-monetization-source-manifest"
title: "信源台账：1 篇公众号长文 + 5 个 OpenAI 官方页 + 4 个第三方核验源"
category: "business"
description: "登记本包 10 个信源的分级、采集口径、访问时点、可访问性与未采集缺口，说明官方能力、作者主张与创作者自述三者的证据边界。"
tags: [信源台账, 公众号, OpenAI, 核验, not-collected]
status: "draft"
stale_after: "2027-06-30"
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261215-ai-physical-world-monetization-wiki）"
source: "方法论编排 R 阶段采集记录"
summary: "S01 为公众号作者「瑞思科」的公开长文（对『文章写了什么』权威，对『商业结论是否成立』只是观点）；S02–S05 为 OpenAI 官方介绍页、发布说明、马自达合作文与开发者文档；S06–S10 为第三方媒体对创作者演示的核验与整理。10 个信源均为公开可读。"
---

# 信源台账

> 本包的对象是一篇**公众号观点长文**，不是 OpenAI 白皮书，也不是行业调研报告。**官方能力可以核对，作者的商业判断不能；博主演示多数只是自述。**

## 1. 采集口径（执行前声明）

| 项 | 值 |
|---|---|
| 采集目标 | 对一篇指定公众号文章做系统学习、洞察、OKF 教程沉淀与可复用 Skill 萃取 |
| 入口 | 用户直接给出的公开 URL |
| 公开性判定 | 无需登录、无需邀请码即可读全文 → 判为公开内容，走标准工作流 |
| 内容敏感度 | 公开文章、公开产品与公开演示，无个人隐私、无商业秘密 |
| 访问时点 | 2026-12-15（GMT+8） |
| 停止规则 | 出现登录墙、验证码或限流即停止并登记 `not-collected`，不以搜索摘要补写正文 |
| 快照策略 | 不保存全文镜像，只登记元数据与短句级引用 |

## 2. 已采集信源

| ID | 信源 | 性质 | 等级 | 状态 |
|---|---|---|---|---|
| S01 | 公众号文章《GPT-6.3发布后，我发现AI赚钱的方向可能全错了》 | 作者观点长文（案例 + 判断） | P1（对页面文本）/ P3（对商业结论） | collected |
| S02 | OpenAI《GPT-6.3 Astra 隆重登场》模型介绍页 | 官方一手发布 | P0（模型能力、官方示例） | collected |
| S03 | OpenAI 发布说明（Release Notes） | 官方一手文档 | P0（发布日期、能力开放范围、限制说明） | collected |
| S04 | OpenAI《How Mazda and OpenAI are rethinking automotive design with Astra》 | 官方合作研究披露 | P0（合作内容与仿真数字）/ 仍为厂商口径 | collected |
| S05 | OpenAI Developers《GPT-6.3 Astra》文档 | 官方开发者文档 | P0（持续模式、音视频能力） | collected |
| S06 | 腾讯新闻《从读唇语到盲猜笔迹，GPT-6.3的音视频理解能力到底有多强》 | 第三方媒体报道（含博主自述转述） | P2 | collected |
| S07 | Dev48《GPT-6.3 Astra Lip-Reading Claim: What 44% Really Shows》 | 第三方技术分析（区分两段测试） | P2 | collected |
| S08 | AITOP100《GPT-6.3 Astra 魔改成「测谎仪」…》 | 第三方媒体报道（含定性限制） | P2 | collected |
| S09 | 澎湃新闻《GPT-6.3 影视级大片刷屏，LLM 正在吞噬视频模型？》 | 第三方行业报道（技术路线区分） | P2 | collected |
| S10 | 什么值得买社区《GPT-6.3 Astra 的 3D 实测：出得了可编辑工程，逐帧查仍露缝》 | 第三方整理与批评（含失败案例） | P2 | collected |

### 关键 URL 与元数据

| 项 | 值 |
|---|---|
| S01 URL | `https://mp.weixin.qq.com/s/h6DYYc5IY7dyjK5YXTi4Ng` |
| S01 标题 | GPT-6.3发布后，我发现AI赚钱的方向可能全错了 |
| S01 署名 | 瑞思科（文末「我是瑞思科」） |
| S01 发布时点 | 2026 年 12 月 14 日 20:03，属地上海 |
| S02 URL | `https://openai.com/zh-Hans-CN/index/introducing-gpt-6-3-astra/` |
| S03 URL | `https://openai.com/zh-Hant/products/release-notes` |
| S04 URL | `https://openai.com/index/mazda-openai-automotive-design-astra/`（页面日期 2026-12-09） |
| S05 URL | `https://developers.openai.com/codex/whats-new/gpt-63-astra` |
| S06 URL | `https://news.qq.com/rain/a/20261215A09M6C00` |
| S07 URL | `https://dev48.org/en/articles/gpt-63-astra-lip-reading-claim-what-44-really-shows` |
| S08 URL | `https://www.aitop100.cn/infomation/details/35145.html` |
| S09 URL | `https://www.thepaper.cn/newsDetail_forward_34694305` |
| S10 URL | `https://post.m.smzdm.com/p/a4q64z6l` |

## 3. 信源等级约定

| 等级 | 本包含义 |
|---|---|
| P0 | 官方发布页、官方文档、官方合作披露：对「模型做了什么、官方说了什么」权威；厂商自测数字仍标「官方口径」 |
| P1 | 指定原文页面：对「文章写了什么」权威，对「商业判断是否成立」只是观点 |
| P2 | 有编辑流程的第三方报道或技术分析：可作交叉参照与反证，不构成基准 |
| P3 | 自媒体观点、未经审计的创作者自述、行业传闻：仅作方向信号 |

> **为什么不把「官方演示」升级成「稳定能力」**：官方自己也写明音视频分析可能不完整或不准确（F-034），马自达数据是仿真或代理模型预测（F-040）。**信源等级由可核验性与适用条件共同决定，不由出处名气决定。**

## 4. 未采集清单（not-collected）

| # | 缺口 | 失败信号 | 后续允许动作 |
|---|---|---|---|
| N-01 | S01 的公众号账号/主体信息 | 直接抓取页面返回验证页，仅取得署名作者、发布时点与属地 | 引用时只写「作者瑞思科」，不推断账号归属 |
| N-02 | 「老板用 AI 装修一键施工图」的工具、客户与精度依据 | S01 未给出任何可检索线索 | 仅记为 `unverified`（P-08），不作能力或商业依据 |
| N-03 | 卡兹克案例的原始工程、公开视频与第三方复现 | 只有媒体转述与创作者自述，耗时/Token 口径不一 | 引用时标「创作者自述」；不用具体耗时/Token 作能力基线 |
| N-04 | 读唇语/遮纸猜字的原始视频、脚本与盲测协议 | 只有博主公开帖与媒体转述 | 只作方向信号；不写「AI 已能稳定读唇」 |
| N-05 | 装修、维修、高尔夫、工业设计等行业的 AI 付费、成本与续费数据 | 所有信源均未提供行业统计或客户样本 | 本包不给出任何 ROI 或成功率数字；模式与 Skill 统一标 L1 |

> **检索未得 ≠ 不存在**：N-02～N-04 只表示本轮未获得可核验出处，不表示相关产品、案例或论文不存在。
