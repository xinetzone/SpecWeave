---
type: Reference
id: "six-hour-loop-wiki-source-manifest"
title: "信源登记：一篇微信图片消息 + 两处纳瓦尔原始页面（S01～S05）"
category: "business"
tags: ["source-manifest", "wechat", "naval", "six-hour-loop", "okf"]
date: "2026-12-15"
last_verified: "2026-12-15"
status: "verified"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C，session `sc-20261215-six-hour-loop-wiki`）"
summary: "本束全部事实的信源台账：一篇无需登录即可读的微信图片消息（含主图）、纳瓦尔本人访谈站两页逐字原文、以及页面元数据与检索未得记录；逐项标注级别、访问时点与可复现方式。"
stale_after: "2027-06-30"
---

# 信源登记

> **采集声明**：S01 为微信公众号公开页面，未登录即可读，无邀请码、无验证码绕过、无付费墙；S02/S03 为纳瓦尔本人访谈站公开页面；S04 为同一页面的 HTML 元数据；S05 为检索未得记录（不是信源，是**反证记录**）。
> **采集时点**：2026-12-15（Asia/Shanghai）。
> **不保存原文全文**：本束只登记元数据、结构与引用所需的短语；卡片图仅记录其文案与版式要素，不转载图片。

## 信源总表

| 编号 | 信源 | 版本 / 时点 | 级别 | 可访问性 | 用途 |
|---|---|---|---|---|---|
| S01 | 微信公众号文章《想赚100万，你只需要每天重复6小时！》（账号：创业商机） | 页面 `ct=1796972400`（2026-12-11 15:00 +08:00）；抓取 2026-12-15 | B | 公开，未登录可读；需桌面浏览器 UA，否则返回空壳 | 页面事实、作者主张、六步原文 |
| S02 | nav.al《Play Long-term Games With Long-term People》（Naval 与 Nivi 访谈逐字稿） | 页面标注 2019-03-19；抓取 2026-12-15 | A | 公开 | 复利相关引语逐字核验 |
| S03 | nav.al《Seek Wealth, Not Money or Status》（同一访谈系列） | 页面标注 2019-02-28；抓取 2026-12-15 | A | 公开 | 纳瓦尔对「财富」的定义口径 |
| S04 | S01 页面的 HTML 元数据（`og:title`、`og:image`、`description`、`content_noencode`、`window.ct`、`window.appmsg_type`、`nick_name`、`user_name`） | 抓取 2026-12-15 | D | 本机可复核 | 账号、发布时间、页面形态、图与文是否一致 |
| S05 | 检索未得记录：以「每天 6 小时」「赚 100 万」「六小时搞钱闭环」等关键词检索公开网页（2026-12-15） | 2026-12-15 | N | — | 证明「页面未给出数据，外部亦无同口径统计」 |

## 级别定义

- **A**：当事人本人的一手页面（纳瓦尔访谈逐字稿）。可逐句复核，是引语核验的最稳依据。
- **B**：公开自媒体发布物。属于作者声明，可引用为「页面这样写」，但不是可执行规格，也不是统计。
- **D**：页面元数据与本机取证。只证明「这个页面在这台机器上抓下来是什么样」，不代表平台全部行为。
- **N**：检索未得（negative evidence）。只证明「在声明的检索范围内没有找到」，不能被改写成「不存在」。

## 访问方式与可复现性

```powershell
# S01：必须带桌面浏览器 UA；正文文字在 description / content_noencode 字段，不在 div#js_content
$ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
$html = (Invoke-WebRequest -Uri 'https://mp.weixin.qq.com/s/JH3nzmC3ICkalmu-EyzubA' -UserAgent $ua).Content
$html.Length
[regex]::Match($html, 'window\.ct = ''(\d+)''').Groups[1].Value
[regex]::Match($html, 'window\.appmsg_type = ''(\d+)''').Groups[1].Value
```

- S01 的文字抽取方式为「页面 `description`/`content_noencode` 字段 → 反转义 → 去标签」，不保存原文全文，仅保留引用所需短语。
- S01 的主图（`og:image`）单独下载后人工判读，只记录文案与版式要素。
- S02/S03 为静态公开页面，直接 `WebFetch` 即可读到全文。
- 时间戳换算：`1796972400` → `2026-12-11 15:00:00 +08:00`（Asia/Shanghai）。

## 失败清单（未采集 / 未核验）

| 项 | 状态 | 原因 | 后续允许动作 |
|---|---|---|---|
| 页面登录后评论区 | `not-collected` | 页面无需登录即可读正文，但评论区需在微信客户端内查看；不绕过 | 如需研究「评论区找需求」这一步，由用户提供截图或人工登记要点 |
| 该账号的历史文章与账号资质 | `not-collected` | 本包只核验单篇；未做账号级画像 | 需要时可另立账号级信源台账，不与本包混算 |
| 「每天 6 小时 → 100 万」的任何统计口径 | `unverified` | 页面无数据；公开检索未得同口径统计（F-034、F-035） | 不得把本包内容用作收益预期；如需实证另立可复跑实验 |
| 卡片图中人物照片的授权状态 | `unverified` | 公开图片 CDN 可读，未取得授权信息 | 本包不转载该图，只记「页面使用了纳瓦尔公开照片」 |
| `appmsg_type=9` 的官方字段语义 | `unverified` | 微信未公开该字段文档；本包按「图片消息」形态描述，未升格为规范 | 引用时保留「页面元数据推断」限定（F-039） |
