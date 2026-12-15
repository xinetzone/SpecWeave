---
type: Reference
id: "urgency-order-arbitrage-wiki-source-manifest"
title: "信源登记：急单套利（S01～S11）"
category: "business"
tags: ["urgency-order", "arbitrage", "source-manifest", "okf"]
date: "2026-12-15"
last_verified: "2026-12-15"
status: "verified"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "本束全部事实的信源台账：1 个公众号原文 + 3 项稀缺理论原始文献 + 2 项时间压力定价文献 + 3 项政府政务代办公开答复 + 2 项网约车调价监管文件；逐项标注级别、访问方式与可复核路径。"
stale_after: "2027-06-10"
---

# 信源登记

> **采集声明**：S01 为微信公众号公开文章，**未登录**状态下取回，无邀请码、无验证码绕过、无付费墙；链接中的 `from=industrynews` 为平台来源跟踪参数，不构成访问控制。S02～S11 均为公开可检索的学术论文 PDF、机构新闻稿或政府门户公开文件。
> **采集时点**：2026-12-15（Asia/Shanghai），全部信源在同一会话内取回。
> **归属核验**：S01 页面自述账号「创业商机」与作者「项目哥」，文首商务合作微信号、文末推荐位与免责声明齐备，属该账号自营内容；本包不引用其账号资质，仅引用其文本。

## 信源总表

| 编号 | 信源 | 版本/时点 | 级别 | 可访问性 | 用途 |
|---|---|---|---|---|---|
| S01 | 公众号「创业商机」文章《不违法，24小时赚到10000块！》（作者：项目哥，ID:RMB173） | 页面 `ct=1796904000`（2026-12-10 20:00 +08:00）；抓取 2026-12-15 | B | 公开，无需登录；`#js_content` 抽取得正文 2,618 字符 | 主叙事与全部作者主张 |
| S02 | MIT OpenCourseWare《Psychology and Economics 14.13》Lecture 21 讲义（综述 Mullainathan & Shafir 2013《Scarcity》要点） | 课程 2020 春季；抓取 2026-12-15 | A | 公开 PDF | 稀缺占据认知带宽的理论定位 |
| S03 | Shah, Mullainathan & Shafir,《Some Consequences of Having Too Little》, *Science*（NBER 会议公开 PDF 版） | 2012；抓取 2026-12-15 | A | 公开 PDF | 稀缺改变注意力分配、忽略未来 |
| S04 | Shah, Mullainathan & Shafir,《Scarcity Frames Value》（作者站点公开 PDF） | 2015；抓取 2026-12-15 | A | 公开 PDF | 稀缺改变**估值线索**而非单纯压低估值 |
| S05 | Suri & Monroe,《The Effects of Time Constraints on Consumers' Judgments of Prices and Products》, *Journal of Consumer Research* | 2003；抓取 2026-12-15 | A | 公开 PDF | 时间压力下价格被当作质量线索、关系为曲线 |
| S06 | MIT News《If time is money, here's one way consumers value it》（报道 Tobias Salz 等的网约车竞价研究） | 2025-05-06；抓取 2026-12-15 | B | 公开 | 时间溢价的实测量级（+5.2%） |
| S07 | 厦门市同安区人民政府「政务服务大厅办理业务，是否可以委托他人代办？」政务问答 | 2026-08-24；抓取 2026-12-15 | A | 公开 | 代办允许范围、身份证件与授权委托书要求 |
| S08 | 岳西县数据资源管理局《政务服务「帮代办」工作》负责人解读 | 抓取 2026-12-15 | A | 公开 | 代办须自愿委托 + 书面委托手续 + 范围内代办 |
| S09 | 宜昌市《关于进一步规范办事流程、用好帮办导办资源、优化政务服务环境的温馨提示》 | 2026-12-04；抓取 2026-12-15 | A | 公开 | 建议选择证照齐全、收费透明的正规代办机构 |
| S10 | 南昌网约车行业自律公约（多家政府门户转载） | 2026-11 落地；抓取 2026-12-15 | A | 公开 | 动态调价须提前 7 天公示、须亮明上限 |
| S11 | 上海市市场监管局、交通委、发改委《上海市网约车平台消费价格明码标价合规指引》 | 2026-09；抓取 2026-12-15 | A | 公开 | 动态调价须明确触发条件、设定幅度上限并提前公示 |

## 级别定义

- **A**：同行评议文献、政府门户公开文件、机构公开解读。可逐条复核，是机制与规则依据。
- **B**：公开内容平台文章、权威机构新闻稿。属于第一方声明或对研究的转述，可引用为「谁怎么说」，但转述层可能省略适用条件。
- 本包**未使用 C/D 级信源**：没有第三方实测、没有本机取证，故不提供任何「实测结论」。

## 访问方式与可复现性

```powershell
# S01：公众号页面必须带桌面浏览器 UA，否则可能返回空壳
$ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
Invoke-WebRequest -Uri 'https://mp.weixin.qq.com/s/sH23ZwRdaIxRfBVwVPqNwg' -UserAgent $ua
```

```python
# 正文抽取：定位 id="js_content"，截到 id="js_pc_qr_code" 之前，去标签后按行清洗
# 本包实测结果：76 行 / 2,618 字符（含尾部脚本 22 行）
```

## 失败清单与未采集项

| 项 | 状态 | 信号 | 重试边界 | 后续允许动作 |
|---|---|---|---|---|
| 同账号其他文章 | `not-collected` | 本任务只核 1 篇，未遍历账号历史 | 需用户指定篇目 | 另行登记后写入新事实，不回头改 F 编号 |
| 二手平台/问答社区的私信报价规则 | `not-collected` | 未逐平台取证规则页 | 需登录态 | 取证后单列一节，不得凭印象写「平台允许」 |
| 作者的订单/收入证据 | `not-collected` | 页面无截图、无流水、无平台后台 | 无 | **永久标为不可核验**，不得改写为「作者实测」 |
| 参考文献原刊页码 | `unverified` | 仅取得公开 PDF，未核 DOI 与卷期页码 | 可补 | 补 DOI 后再升格引用格式 |

## 相关

- [事实台账](facts.md)
- [P0 核验报告](verification.md)
- [知识包首页](../index.md)
