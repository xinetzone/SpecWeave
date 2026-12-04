---
okf_version: "0.2"
type: Index
id: "ai-workspace-tools-wiki"
title: "四款 AI 工作工具选型与使用教程：Trae、豆包电脑版、飞书豆包工作、WorkBuddy（OKF 教程）"
category: "platform"
description: "2026-11 时点四款主流 AI 工作工具的横向调研与上手教程：Trae 占开发位，豆包电脑版/飞书豆包工作/腾讯 WorkBuddy 占办公位。含 47 条编号事实、六张图、五个上手流程、场景-生态双轴选型决策树与反模式清单。"
tags: [Trae, 豆包电脑版, 豆包工作, 飞书, WorkBuddy, 办公Agent, AI IDE, 工具选型, OKF]
status: "draft"
stale_after: "2027-05-28"
date: "2026-11-28"
security_level: "public"
knowledge_type: "conceptual+procedural"
maturity: "L1-draft"
author: "SpecWeave Agent（方法论编排 R→I→F→V→E，depth=standard；session sc-20261128-ai-workspace-tools）"
source: "多源公开网页采集，信源台账见 references/source-inventory.md"
sources: "S01,S02,S06,S09,S12,S14,S15,S16,S18,S20"
summary: "四个名字常被当成平行竞品，实际是『一个开发位 + 三个办公位』，且豆包电脑版与豆包工作是入口承载关系而非竞争关系。本包用 47 条事实、6 条四元组洞察和 1 个『场景-生态双轴选型法』，讲清四款工具各自的入口、能力、计费与上手方法，并把媒体口径与官方口径的冲突逐条标注。"
generated_by: "SpecWeave Agent / seven-concepts-cmd"
generated_at: "2026-11-28T12:10:00+08:00"
---

# 四款 AI 工作工具选型与使用教程

![四款 AI 工作工具协同全景示意图（AI 生成，非真实界面截图）](assets/cover-banner.jpg)

> **一句话**：这四款产品不是四选一的平行竞品——**Trae 是 AI 开发工具，另外三个是办公 Agent**；而豆包电脑版、飞书里的豆包、豆包工作客户端，本质是同一个豆包工作 Agent 的三个入口。先分清"开发位/办公位"和"产品/入口"两层关系，选型问题就解决了一半。

- **编排**：`/七概念` 知识沉淀 + 创新选型复合场景，链路 `R→I→F→V→E`，depth=standard
- **采集时点**：2026-11-28（Asia/Shanghai），功能与价格冻结在该时点
- **事实编号**：F-001～F-047；信源键 S01～S21，见 [信源台账](references/source-inventory.md)
- **证据边界**：官方文档/定价页/财报为 P0，官媒与应用商店为 P1，媒体报道为 P2；厂商运营数据多为 P2 转述，正文保留标记
- **配图约定**：本文图片为 AI 生成的**场景示意图**（非真实界面截图）；流程图与对比图采用 Mermaid 绘制，可离线查看

## 0. 先看结论：按你的处境选入口

| 你的处境 | 结论 | 去读 |
|---|---|---|
| 主要任务是写代码、改项目、做开发 | 开发位只有 Trae 一个候选项，IDE/SOLO 双模式按控制度切换 | [01 Trae 使用教程](concepts/01-trae-usage.md) |
| 个人日常写文档、做 PPT、生图生视频、轻量自动化 | 豆包电脑版（豆包工作个人入口），免费额度先跑通再谈订阅 | [02 豆包电脑版使用教程](concepts/02-doubao-desktop-usage.md) |
| 公司用飞书，要基于会议/群聊/云文档干活 | 飞书内豆包工作入口，组织知识与权限是其他入口给不了的 | [03 飞书豆包工作使用教程](concepts/03-lark-doubao-work-usage.md) |
| 公司用企业微信/腾讯文档，或要多 Agent 并行、Skills 生态 | 腾讯 WorkBuddy，Craft/Plan/Ask 三模式按任务确定性选择 | [04 WorkBuddy 使用教程](concepts/04-workbuddy-usage.md) |
| 四个都想要，不知道先装哪个 | 走场景-生态双轴决策树，个人轻量需求全部先用免费档 | [05 选型方案](concepts/05-selection-playbook.md) |
| 想避开踩坑、沉淀可复用方法 | 看「双轴选型法」模式卡与 8 条反模式 | [06 模式与反模式](concepts/06-patterns-antipatterns.md) |

## 1. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/00-landscape
concepts/01-trae-usage
concepts/02-doubao-desktop-usage
concepts/03-lark-doubao-work-usage
concepts/04-workbuddy-usage
concepts/05-selection-playbook
concepts/06-patterns-antipatterns
references/facts
references/source-inventory
references/adversarial-review
log
```

| 文档 | 回答的问题 |
|---|---|
| [00 行业全景与名称辨误](concepts/00-landscape.md) | 2026 年办公 Agent 赛道发生了什么合并？Aily、TraeWork、QClaw 这些名字分别变成了什么？ |
| [01 Trae 使用教程](concepts/01-trae-usage.md) | 开发位怎么用：双形态双模式、三端联动、积分计费与上手六步 |
| [02 豆包电脑版使用教程](concepts/02-doubao-desktop-usage.md) | 个人办公怎么用：虚拟桌面、指哪改哪、Skills 与定时任务 |
| [03 飞书豆包工作使用教程](concepts/03-lark-doubao-work-usage.md) | 企业协作怎么用：三个入口的区别、飞书内工作流、额度体系 |
| [04 WorkBuddy 使用教程](concepts/04-workbuddy-usage.md) | 腾讯生态怎么用：Craft/Plan/Ask 三模式、多 Agent、Skills/MCP |
| [05 选型方案](concepts/05-selection-playbook.md) | 决策树、场景矩阵、价格对照、迁移成本与订阅建议 |
| [06 模式与反模式](concepts/06-patterns-antipatterns.md) | 「场景-生态双轴选型法」模式卡、8 条反模式、一页核对清单 |
| [事实台账](references/facts.md) | F-001～F-047 逐条来源与级别 |
| [信源台账](references/source-inventory.md) | S01～S21 的级别、URL 与可信度约定 |
| [V 对抗审查](references/adversarial-review.md) | 四视角 8 条攻击意见与采纳修正记录 |
| [log](log.md) | 生成日志、已知缺口与复跑方法 |

## 2. 四张定位图（先建立全局认知）

```mermaid
flowchart LR
    subgraph DEV["开发位（产物=代码/系统）"]
        TRAE["Trae AI 开发一体化平台 IDE + SOLO 双模式"]
    end
    subgraph OFFICE["办公位（产物=文档/PPT/表格/多媒体/业务交付）"]
        DPC["豆包电脑版 （豆包工作的桌面入口）"]
        LARK["飞书内豆包工作 （飞书入口，带组织上下文）"]
        WB["WorkBuddy 腾讯桌面 Agent 工作台"]
    end
    DPC -.同一 Agent 的不同入口.-> DW["豆包工作服务端 独立客户端/豆包 App/飞书三入口"]
    LARK -.-> DW
    USER["用户任务"] -->|"写代码/工程交付"| DEV
    USER -->|"办公与内容生产"| OFFICE
```

```mermaid
timeline
    title 2026 年品牌整合时间线（依据 F-020/F-021/F-033/F-047）
    2026-01 : WorkBuddy 腾讯内部体验
    2026-03 : WorkBuddy 3月9日全场景公测
    2026-05 : 豆包发布三档付费会员订阅
    2026-07 : 飞书与豆包产品团队整合并入豆包体系 : 腾讯 QClaw 团队划转 WorkBuddy 部门
    2026-08 : 飞书 Aily 更名豆包工作伙伴 : 字节收拢 TRAE 与扣子 : 豆包工作独立品牌与桌面端发布
    2026-09 : WorkBuddy 开放平台上线，首批超百家伙伴
    2026-11 : 豆包工作接入多家第三方模型、21 个行业工作台 : 三家团队版报价集中在 198 元/席/月水平线
```

> 另有两张图（选型决策树、计费构成拆解）见 [05 选型方案](concepts/05-selection-playbook.md)。

## 3. 五条核心结论

1. **四款工具是"1+3"格局，不是"4 选 1"**。Trae 独占开发位（F-001～F-005）；豆包电脑版、飞书豆包工作、WorkBuddy 同属办公位。开发任务与办公任务的产物形态不同，工具类不可互换。
2. **豆包系三个名字是"一个 Agent、三个入口"**。飞书中的豆包是豆包工作的入口而非新产品（F-022）；豆包电脑版下载页已直接承载豆包工作能力（F-013）；独立客户端、豆包 App、飞书入口核心能力相通，差别在组织上下文与治理能力（F-023、F-024）。
3. **办公 Agent 行业已高度趋同**：桌面端入口、多模型货架、个人订阅+企业席位、积分分层计费成为共同选择（F-043），团队版报价集中在 ¥198/席/月水平线（F-044）。差异化回到生态绑定——飞书、企业微信、钉钉。
4. **积分/点数口径不可直接比价**。Trae 的 2000 积分、WorkBuddy 的 4000 积分、豆包工作的 1000 点背后任务消耗倍率各自定义；可比口径只有"完成同一个验收任务的实付金额÷成功率"。
5. **个人用户的占优策略是先用免费档**。三家都提供每日/每月免费额度与限时免费模型（F-008、F-040、F-046），轻量需求可被覆盖；付费订阅只有在重复高频任务出现后才成立。企业采购的真正门槛是 ERP/CRM 集成与一年 20 万+ 的基础支出（F-045）。

## 4. 六条洞察（四元组速览）

| # | 现象 | 根因 | 影响 | 建议 |
|---|---|---|---|---|
| I-01 | 用户把四款当平行竞品反复横评 | 开发位与办公位的产物形态差异被品牌声量掩盖 | 用错工具类，开发任务交给办公 Agent 或反之 | 先判产物是代码还是办公交付，再选工具位 |
| I-02 | 豆包系三个名字造成入口困惑 | 2026-07/08 团队整合与品牌收拢（F-020、F-021），新品牌尚未完成用户认知迁移 | 重复安装、在错误入口找企业能力 | 按"是否需要飞书组织上下文"决定用飞书入口还是独立入口 |
| I-03 | 三家办公 Agent 功能与报价越长越像 | 模型供给同质化，自研模型不再构成壁垒（F-043） | 功能对比表失去选型区分度 | 把选型权重从"模型/功能"移到"数据所在生态" |
| I-04 | 积分数字越大显得越划算 | 各平台积分单价与任务倍率独立定义，量纲不统一 | 按积分量比价会系统性误判真实成本 | 用同一验收任务做实测，记实付金额与成功率 |
| I-05 | 免费额度足够日常使用却仍焦虑订阅 | 免费渠道分散（签到/任务/月发/活动）且规则变动频繁 | 为心理安全感付费，订阅后利用率不足 | 先记账一个月免费额度消耗，再决定档位 |
| I-06 | 品牌边界半年内多次重画 | 大厂把 AI 生产力产品向独立 Agent 品牌收拢 | 今天的选型结论存在迁移风险 | 优先选择支持 Skills/MCP/自定义 API Key 的平台，把技能资产建在可迁移层 |

> 完整四元组展开、证据引用与反常识分析见 [洞察报告](../../../../retrospective/reports/research/competitive-analysis/research-ai-workspace-tools-20261128/index.md)。

## 5. 证据与范围边界

| 标记 | 含义 |
|---|---|
| **[官方]** | P0 信源（官方文档、定价页、财报），可直接引用 |
| **[官媒/商店]** | P1 信源（新华网、App Store 描述） |
| **[媒体]** | P2 信源（网易/新浪/36 氪/第三方 Wiki），表述为"媒体报道/披露" |
| **[推断]** | 本包基于事实的机制解释，明确标注为判断而非事实 |

**不在本包范围内**：各模型本身的能力评测、私有化部署技术细节、千问办公/钉钉体系的完整教程（仅作行业对照提及）、未公开的企业折扣实价。本包不替任何厂商背书，所有价格请以下单页实时展示为准。
