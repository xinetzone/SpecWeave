---
okf_version: "0.2"
type: Reference
id: "dan-koe-one-person-business-verification"
title: "核验记录：引语逐字核对、数字口径冲突与 single-source 标注"
category: "business"
description: "对 5 条英文引语与 5 组数字逐项核验：2 条逐字命中本人原文、3 条仅主题或转述命中、2 项数字与第三方明细不符；全部收入/粉丝数据均未获审计级来源。"
tags: [核验, 引文核对, 口径冲突, single-source, 未核验]
status: "draft"
stale_after: "2027-06-30"
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261215-dan-koe-one-person-business-wiki）"
sources: "S01,S02,S03,S04,S05,S06,S07,S08,S09"
summary: "引语 2/3 逐字命中本人原文；引语 1 仅首句命中同题文章；引语 4/5 未获逐字原文页；「每天 2-4 小时」是本人自述且与另一篇的 1-2 小时并存；「500 万关注者」「约 1000 万美元」「Substack 哲学类第一」均有口径问题或未获依据。零项达到 P0。"
---

# 核验记录

> 结论先行：**本包没有任何一项收入、粉丝或排名数字达到 P0**。引语可逐字核对的部分已核对；数字要么是本人自述、要么是第三方互相矛盾的转述、要么未找到依据。这不是检索不足，而是**信源性质**决定的——一篇二手金句摘编不构成对 Dan Koe 收入与影响力的审计。

## 1. 引文逐字核对表

| # | 引语 | 命中情况 | 判定 | 依据 |
|---|---|---|---|---|
| Q-01 | 引语 1：The most profitable niche is you. / Your purpose is your brand. / Your path is your product. / Your priorities are your content. | 首句命中本人文章标题《The Most Profitable Niche Is You》；后三句对仗未检索到逐字原文页 | ⚠️ 首句逐字可证，后三句**仅转引** | F-006、F-026、F-028 |
| Q-02 | 引语 2：The one-person business model is the best option for 95% of people, especially if you are just starting out. | 本人文章原文逐字命中 | ✅ 逐字可证（观点仍属作者主张） | F-007、F-023 |
| Q-03 | 引语 3：You don't gain experience without stepping into the arena. | 本人文章原文逐字命中 | ✅ 逐字可证 | F-008、F-024 |
| Q-04 | 引语 4：You can go out on the internet, and you can find your audience, and you can build a business, and create a product, and build wealth, and make people happy just uniquely expressing yourself through the internet. | 未检索到逐字原文页 | ⚠️ 仅 S01 转引，逐字未证 | F-009、F-028 |
| Q-05 | 引语 5：If you want a specific outcome in life, you must have the lifestyle that creates that outcome long before you reach it. | 未检索到 Dan Koe 英文原文页的逐字命中；多篇中文转述含同一语义 | ⚠️ 语义有旁证，逐字未证 | F-010、F-028 |

> **引用规则**：本包正文凡引用 Q-01 后三句、Q-04、Q-05，一律写「S01 引语」而不写「Dan Koe 原文」；Q-02、Q-03 方可写「Dan Koe 原文」。

## 2. 数字与头衔核验表

| # | S01 的表述 | 外部证据 | 裁定 | 标注 |
|---|---|---|---|---|
| P-01 | 每天只工作 2 到 4 小时 | S02 写「初期通常 2-4 小时，进入心流时更久」（F-025）；S03 写「90% 的日子少于 4 小时」「1-2 小时 max」（F-027） | 本人自述区间，随阶段变化；非独立测量 | `single-source`（作者自述） |
| P-02 | 500 万关注者 | S08 称全网超 500 万，但明细 75 万 X + 120 万 YouTube + 17 万邮件 = 212 万（F-034）；S09 称 X 170 万 + YouTube 116 万 = 286 万（F-035）；S05 称仅 Instagram 约 170 万（F-029） | 无统一口径；明细无法复算 500 万 | `single-source` / `unverified` |
| P-03 | 约 1000 万美元收入 | S06 称据本人披露「累计超 1000 万美元，单年峰值约 400 万美元」（F-032）；S07 称 2025 年营收超 500 万美元（F-033）；S09 称 Newsletter 年入 400 万 + 课程近 700 万（F-035） | S01 未标「累计」；与单年口径混用会产生 2.5 倍差 | 冲突项 C-01 |
| P-04 | Substack 哲学类订阅第一 | 未检索到平台或第三方排名（F-037） | 未获依据 | `unverified` |
| P-05 | 写过两本书、还有两本在写 | S06 提及其著有《The Art of Focus》（F-039）；S08 提《The Art of Focus》《Purpose & Profit》 | 「已出两本」有旁证；「两本在写」未证 | 「两本在写」`unverified` |

## 3. 冲突项（并列保留，不替信源择一）

| # | 冲突 | 原文/口径并列 | 裁定 |
|---|---|---|---|
| C-01 | 收入口径 | S01「约 1000 万美元收入」（未注年度）；S06「累计超 1000 万美元，单年峰值约 400 万美元」；S07「2025 年营收超 500 万美元、利润率 98%」；S09「Newsletter 年入 400 万 + 课程近 700 万」 | 仅 S06 的「累计」与 S01 相容；若按年度读则与 S06/S07 冲突。**本包写「据本人披露累计超 1000 万美元（第三方转述）」，并显式标注不可当年收入引用** |
| C-02 | 粉丝口径 | S01「500 万关注者」（未注平台与去重）；S08「全网累计超 500 万」但所列三相合计 212 万；S09 所列 X+YouTube 合计 286 万；S05 称 Instagram 单平台 170 万 | 无口径可对立；**并列保留，不引用 500 万作为结论依据** |
| C-03 | 每日工时 | S01「每天 2 到 4 小时」；S02「初期 2-4 小时，心流时更久」；S03「90% 的日子 <4 小时」且「1-2 小时 max」 | 本人自述随阶段变化；**引用时附「本人自述」** |
| C-04 | 引文归属强度 | Q-02/Q-03 逐字命中；Q-01 仅首句、Q-05 语义旁证、Q-04 未获原文 | **按三档标注**（逐字 / 仅转引 / 未证），不混写「Dan Koe 说」 |
| C-05 | 收入性质 | S06 写「据其本人披露」；S05 报道 Kortex 项目烧掉约 300 万美元（F-031） | 收入是个人自述口径，未扣失败项目成本、未审计；**不构成利润率或商业成功证明** |
| C-06 | 产品漏斗 | S05 列其产品价格带 27 / 150 / 数千 / 49 美元（F-036），同行批评「规模化贩卖幻想」（F-038） | 作者兼具「方法论输出者」与「付费产品售卖者」双重身份；**引用方法时须披露利益相关** |

## 4. 被降级处理的表述

| 原文语气（意译） | 原文类型 | 降级为 | 理由 |
|---|---|---|---|
| 「对 95% 的人都是最好的选择」 | 全称量化断言 | 作者主张（F-016 / F-023） | 原文有逐字出处，但无样本、无口径、无时点，是修辞不是统计量 |
| 「最赚钱的赛道是你自己」 | 价值排序 + 收益承诺 | 作者主张（F-014） | 无收益数据支撑；可作定位启发，不可作收益预期 |
| 「睡觉时也在卖」 | 隐喻 / 收益暗示 | 作者主张（F-020） | 数字产品亦需持续获客与维护；信源未给成本侧数据 |
| 「不进场永远拿不到经验」 | 行动格言 | 作者主张（F-018） | 不可证伪的动机性陈述；可作行动启发，不构成因果证据 |

## 5. 未核验与缺失数据清单（决定成熟度）

- 无任何独立审计的年收入、利润率、学员规模与退款率。
- 无失败案例样本量，亦无「一人公司成功率」数据（N-04）。
- 无 Substack 排名原始口径（N-03 / F-037）。
- 无中文语境下的可行性证据（N-05）。

> 因此本包的模式与洞察统一标 **L1（单信源方法论推导，待验证）**；任何升级到 L2 的尝试，须先取得 ≥2 个独立实践者在 90 天验证窗口留下的可核验记录。
