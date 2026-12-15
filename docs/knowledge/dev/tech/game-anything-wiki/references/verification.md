---
okf_version: "0.2"
id: "game-anything-verification"
type: Reference
title: "P0 核验报告（V-01～V-19）"
description: "对源文 19 项可核验声明逐条回官方仓库/注册表/组织接口比对：11 项成立、6 项口径偏移、2 项单源未核、0 项不成立；含不可裁决项声明与复核方法。"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: github-repo-meta
    - id: github-readme
    - id: github-tree
    - id: ga-mod-skill
    - id: npm-registry
    - id: hkuds-org
    - id: hkuds-siblings
category: "tech"
tags: [核验, P0, 事实核查, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "19 项声明逐条核验：✅11 成立 / ⚠️6 口径偏移或简化 / ❓2 单源未核 / ❌0 不成立；核心偏移是 Star 时点、实验室名称、Mod 主题错位与竞技场场次不可核。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/references/verification.toml"
---

# P0 核验报告（V-01～V-19）

> 口径约定：**✅ 成立** = 官方可复核数据与源文一致；**⚠️ 口径偏移** = 方向不错但数量/名称/范围有出入，或把流程简化到失真；**❓ 单源** = 只有源文一处陈述，仓库与接口都不能证实或证伪；**❌ 不成立** = 与官方数据冲突。
> 原则：**不把源文作者的解释升格为研究事实**，也不因为「无法证伪」就当作成立。

## 1. 逐条核验

| V | 源文声明（摘） | 核验依据 | 结论 | 说明 |
|---|---|---|---|---|
| V-01 | 「刚开源两天，已经有 2900 多人 Star」 | S02 `created_at`=2026-12-06T05:12Z；S09 发布=2026-12-08 15:31+08 | ⚠️ 时点快照 | 「两天」成立（2.09 天）；「2900」是发布时点值；采集时点为第 9 天、7,510 stars。数字不假，但**必须带时点**，否则读者会以为是现值 |
| V-02 | 「是港大实验室 HKUDS 做的」 | S07 组织 `HKUDS`，显示名含 `@HKU` | ✅ 成立 | — |
| V-03 | 「HKUDS 是香港大学专注于 AI 与数据科学研究的实验室」 | S07 显示名「✨Data Intelligence Lab@HKU✨」 | ⚠️ 口径偏移 | 官方自述为「Data Intelligence Lab」，源文写成「AI 与数据科学」；方向不错但**不是官方名称**，引用时应还原为 Data Intelligence Lab |
| V-04 | 「开源了 LightRAG、RAG-Anything 等热门项目」 | S08：LightRAG 41,179 stars、RAG-Anything 25,676 stars | ✅ 成立 | 两者均属 HKUDS，量级可复核 |
| V-05 | 「能让 AI 把想学的东西，变成网页上可以玩的游戏」 | S03 首屏标语 + `#how-game-anything-works` | ✅ 成立 | — |
| V-06 | 「AGX 游戏工坊…不用注册就能玩」 | S03 README 指向 `https://agx.cool/#/gamehub`；本次仅取到 SPA 外壳 1,493 字节 | ⚠️ 未实测 | 静态目录页无需登录**符合描述**，但本次未走完整注册/游玩流程，**不作为已验证项** |
| V-07 | 「人气最高的是『信我，桥能过』，已有六百多人玩过」 | 仅 S01；仓库/README 无玩家计数 | ❓ 单源 | 平台侧计数不可复核；游戏实体可核（`games/bridge` 存在，对应 Truss Me!） |
| V-08 | 「桥塌不塌全看受力计算，结构力学里的拉力和屈曲」 | S03 游戏表：Truss Me! 教「method of joints, cables in tension only, Euler buckling」 | ✅ 成立 | 术语对得上 |
| V-09 | 「『大O仓库』…每次称重都会耗电…体会 n log n」 | S03 游戏表 + README 首屏：`comparison counts, best and worst cases, the n log n lower bound`；`games/sorter` 存在 | ✅ 成立 | 「称重耗电」是游戏内资源约束，属实现细节，README 未逐字描述但不冲突 |
| V-10 | 「首发的 16 款游戏就涉及 10 个不同学科」 | S03：学科表 10 行；News 2026-12-14 称新增 5 款后为 21 款；S04 `games/` 21 个目录 | ✅ 成立（发布时点） | 「16」对应首发；现为 21 款。学科数 10 与 README 一致 |
| V-11 | 「『央行十二月』…十二次会议，调节利率稳定通货膨胀」 | S03 游戏表：`Set rates over twelve meetings and steady prices without a recession` | ✅ 成立 | — |
| V-12 | 「『点亮小镇』学电路保险丝；『陈阿姨的药』算药代动力学；『街头乐队』选和弦踩重拍」 | S03 游戏表：Light the Town `fuse sizing`；Auntie Chen's Pills `pharmacokinetics`；Street Band `land chords on the beat` | ✅ 成立 | 三款游戏与教学点逐一对上 |
| V-13 | 「规划了一批大作 Mod 挑战：我的世界搭红石门、城市天际线疏通港口、星露谷用西班牙语订单学语言」 | S05：官方 6 款宿主与其 Mod 主题为 real-ore-deposits / river-silt / heat-island / real-grip / real-soil / tides | ⚠️ 口径偏移 | 宿主游戏对得上（Minecraft / Cities: Skylines / Stardew Valley 均在支持列表），但**主题不是官方已发布的那 6 个**；源文写的是「规划」，读者容易误读为已上线 |
| V-14 | 「AI 智能体竞技场，目前开放了 7 场比赛」 | S03 只提到 Live Arenas 与 `ga arena`，无场次计数；S04 无竞技场清单文件 | ❓ 单源 | 场次属平台侧状态，随运营变动；本包只记录「存在竞技场」这一层 |
| V-15 | 「开发者可以用 JS 或 Python 编写智能体参赛，系统会自动匹配对手并生成比赛回放」 | S03：JS/Python 客户端 + `ga arena`（策略结果）；未见「自动匹配对手」「比赛回放」描述 | ⚠️ 部分成立 | 语言与参赛成立；匹配与回放**未取得官方文档佐证**，按未核处理 |
| V-16 | 「可以直接在网页上玩，也可以把游戏下载成离线版本，没网也能玩」 | S03 News 2026-12-11：`ga export` 把游戏变成一个文件，交付前先离线跑通一次 | ✅ 成立 | 离线单文件是官方能力 |
| V-17 | 「完整的游戏制作流程：先确定玩法和画风，再套用模板生成游戏、试玩，最后用 ga verify 检查」 | S03 九步流程 + 六检表 | ⚠️ 简化 | 方向正确，但省略了澄清（`requirements.json`/`knowledge.json`）、`ga spec-check --lint`、画风确认（`ga checkpoint style`）、前两分钟（greybox）、pack/publish，以及六检**具体检什么**——照源文操作会漏掉一半关卡 |
| V-18 | 「装 Node.js 20.10 → clone → npm install → `node harness/cli/ga.mjs serve games/sorter` → 地址后加 `?lang=zh-CN`」 | S06 `engines.node >= 20.10.0`；S03 源码安装段与 `run node harness/cli/ga.mjs serve games/sorter` 逐字一致 | ✅ 成立 | 命令可直接照抄（需在仓库根执行） |
| V-19 | 「`bash scripts/install.sh ./my-ws` → `npx --no-install ga init demo --id demo --title "Demo" --template room-management` → `npx --no-install ga serve demo` → 打开 Codex 用 `ga-start` 做游戏」 | S03 三段命令形式一致（官方示例目录名 `first-game`）；`ga-start` 为官方 skill；Codex 在 10 宿主表内 | ✅ 成立 | 目录名与标题可自定；`install.sh` 已不再接受 host 参数（2026-12-07 起） |

## 2. 统计与偏差归类

| 结论 | 数量 | 条目 |
|---|:---:|---|
| ✅ 成立 | 11 | V-02、V-04、V-05、V-08、V-09、V-10、V-11、V-12、V-16、V-18、V-19 |
| ⚠️ 口径偏移 / 简化 / 未实测 | 6 | V-01、V-03、V-06、V-13、V-15、V-17 |
| ❓ 单源未核 | 2 | V-07、V-14 |
| ❌ 不成立 | 0 | — |

**偏差四类**（可作为同类文章的通用检查表）：

1. **时点快照当现值**：Star 数与「两天」都成立，但会随天数变化（V-01）。
2. **机构/项目正式名称被意译**：「Data Intelligence Lab」→「AI 与数据科学实验室」（V-03）。
3. **宿主对、主题错**：Mod 的宿主游戏正确，主题与官方清单不同，且源文用了「规划」这种模糊时态（V-13）。
4. **流程被压缩到失真**：把九步压成四段，丢掉全部可执行关卡（V-17）。

## 3. 不可裁决项（显式声明）

| 项 | 为什么不裁决 |
|---|---|
| 「人气最高」「六百多人玩过」「7 场比赛」 | 属平台运营数据，无公开结构化接口；本次不通过浏览器抓取前端业务接口来「补证」 |
| 「不用注册」 | 涉及平台当前登录策略，随版本变动；只记录「README 指向的 GameHub 为静态目录页」 |
| 「比赛回放」 | 官方 README 未描述该功能，本包不据源文补写其实现 |

## 4. 复核方法（可复跑）

```text
1) 源文:  Invoke-WebRequest -UserAgent <desktop-chrome> https://mp.weixin.qq.com/s/jlVTMIUIWgIARFRjVXRi_w
          → 正则取 var msg_title / nickname / author / ct
2) 仓库:  GET https://api.github.com/repos/HKUDS/Game-Anything
3) README: GET https://api.github.com/repos/HKUDS/Game-Anything/contents/README.md  (Accept: application/vnd.github.raw)
4) 结构:  GET https://api.github.com/repos/HKUDS/Game-Anything/git/trees/main?recursive=1  → 统计 games/* 与 templates/*
5) 注册表: GET https://registry.npmjs.org/game-anything  → dist-tags.latest
6) 组织:  GET https://api.github.com/orgs/HKUDS  +  /repos/HKUDS/{LightRAG,RAG-Anything}
```

> 复核时点不同，Star/Issue/PR 数会变；只有「命令、目录、字段、能力声明」这类结构性事实可跨时点复用。命中差异时应更新 F 编号的时点，而不是改写历史结论。
