---
type: Pattern
id: "publication-chain-stage-verification"
title: "发布链四段核验"
source: "七概念知识沉淀(sc-20261215-session-retro)——本地提交推送 GitCode 后 GitHub Pages 仍 404、RTD 只有配置无项目（24 条事实/5 洞察/6 条 V 意见）"
source_report: "../../../reports/milestones/task-reports/retrospective-session-okf-stale-path-cache-20261215/index.md"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/patterns/methodology-patterns/governance-strategy/publication-chain-stage-verification.toml"
maturity: "L1-draft"
maturity_note: "单案例（GitCode 已推 21 提交、GitHub 上游落后 30 提交、Pages 停在 12-13、RTD 返回 Project not found，2026-12-15）。升级 L1.5 条件：第二个非同谱系发布链（如 npm 包、容器镜像、移动端分发）完整应用；升级 L2-validated 另需一次真实对外发布按其收口。"
date: "2026-12-15"
validation_count: 1
reuse_count: 0
documentation_level: "complete"
abstract_level: "domain-general"
tags: ["发布核验", "部署链", "多远端", "站点可达性", "上线判定"]
related_patterns:
  - "release-eligibility-invariant-gate"
  - "evidence-timing-gate"
  - "verification-scope-bounding"
  - "single-authority-declaration-alignment"
---

# 发布链四段核验（Publication-Chain Stage Verification）

## 模式概述

「已提交」「已推送」「已上线」是三件不同的事，但在日常语言里常被当成一件。一次对外发布实际经过四段：**本地提交 → 代码托管（可能不止一个远端）→ 构建平台 → 站点/分发面**。每段都有独立开关与独立失败方式，且失败大多不报错——只是内容没到。

案例证据（2026-12-15）：

- 本地 `origin`（GitCode）已快进推送到 `9ac010bd`，指针核对一致；但 GitHub 上游 `upstream/main` 仍停在 `63e34af5`，本地领先 30 个提交（F-20）；
- GitHub Pages 最近一次成功部署的 headSha 正是 `63e34af5`，新知识包 URL 返回 404（F-21）；
- `.readthedocs.yml` 在仓库里，但 `specweave.readthedocs.io` 返回 `404 Project not found`——配置存在不等于项目存在（F-22）。

本模式的核心转向是：**把「推成功了」降级为中间状态，把「目标 URL 返回 200 且出现新增内容」作为唯一完成判据**，并为四段各留一条可复核证据。

## 触发场景

**适用于**：

- 文档站、静态站点、包仓库、镜像仓库等有独立构建/分发平台的对外发布；
- 仓库配置了多个远端（镜像、上游、GitCode/GitHub 双写），或构建平台由其中一个远端触发；
- 需要在交付说明、复盘或验收里写「已上线」；
- 发布链中包含「只有配置文件、实际服务未开通」的集成（如 RTD、托管构建、CDN）。

**不适用于**：

- 纯本地交付物（无需对外可达），走常规产物校验即可；
- 版本号/标签/变更记录的**资格**判定——那是 [release-eligibility-invariant-gate](release-eligibility-invariant-gate.md) 的范围；
- 有时限的对外动作排期——那是 [evidence-timing-gate](evidence-timing-gate.md) 的范围。

## 核心做法（5 步）

### 步骤 1：画出四段与触发条件

写下：本地分支与 HEAD、代码托管的远端名与目标分支、构建平台（哪个远端/哪个 workflow 触发）、站点或分发面（域名/URL 形态）。同时标注每段的凭据与触发方式。

产出物：一张四段表。替代手段：无 CI 时，构建段替换为「手工构建命令 + 产物校验和」。

### 步骤 2：逐段取证，不跳段

| 段 | 证据 |
|---|---|
| 本地 | `git rev-parse HEAD` + 工作区干净（`git status --short` 为空） |
| 托管 | `git ls-remote <remote> refs/heads/<branch>` 与本地 HEAD 逐字节一致 |
| 构建 | 最近一次构建的 run id / headSha / 状态，headSha 必须等于本次提交 |
| 站点 | 目标 URL 返回 200，且页面内出现本次新增条目（不是只看首页） |

注意：远端有多个时，**每一端各查一次**；把「主远端已同步」当成「全部已同步」是本模式最常见的误判。

### 步骤 3：判定断裂段并只修那一段

四段中任一段证据缺失，就停在该段修复，不要跳到下一段猜结果。典型断裂：镜像远端未推、构建 workflow 的触发路径不含本次改动、构建平台项目从未创建、构建成功但部署步骤失败。

产出物：一句话断裂结论（哪段、什么证据、下一步动作）。

### 步骤 4：修复后重跑整链，不重跑单段

修复后从步骤 2 重新全查一遍。只复查修复段会漏掉「修 A 导致 B 失败」的连锁；构建平台尤其常见（触发后构建失败，站点仍显示旧版本）。

### 步骤 5：写发布台账

记录：时间、提交哈希、远端指针、构建 ID、站点 URL 与内容证据、未完成项。台账是下一次发布判断「是否真的变了」的基线。

## 反模式

1. **以 push 成功代替上线**：推送只证明托管段完成，构建与站点可能从未触发。
2. **只看首页 200**：首页可缓存且长期可用，必须检查本次新增内容是否出现。
3. **配置存在即项目存在**：仓库里的 `.readthedocs.yml`、部署描述文件不构成服务存在性证据。
4. **多远端只推一个**：镜像/上游漏推时，绑定在该远端上的构建平台永远拿不到新提交。
5. **修完只复查一段**：部署链的失败常在上游段修复后转移到下游段。
6. **用「未验证」含糊收口**：要么给出「未完成 + 卡在哪段 + 需要什么」，要么给出四段证据；不要写「应该已经上线」。

## 检验标准

1. **四段证据齐**：本地 HEAD、远端指针、构建 headSha、站点内容四项可复核且互相一致。
2. **站点内容判据**：目标 URL 200 且页面正文包含本次新增的条目标题或标识。
3. **断裂段说清楚**：若未完成，必须写明哪一段、失败信号、下一步由谁执行。
4. **发布台账可追溯**：时间/提交/构建 ID/URL 四要素落盘，可被下次发布直接比对。
5. **结论与证据同级**：结论强度不超过证据覆盖的段数（只做了两段就不得写「已上线」）。

## 迁移示例

- **npm 包发布**：本地 tag → registry 远端 → CI 构建产物 → `npm view` 版本与 `dist.tarball` 可达；四段分别取证。
- **容器镜像**：本地 commit → 镜像仓库 push 成功（digest 一致）→ 集群拉取新 digest → 服务健康检查出现新版本标识。
- **移动端分发**：构建产物 → 分发平台上传 → 商店审核状态 → 用户侧可下载版本号。
- **已知边界（不可外推）**：不覆盖「发布资格」（版本坐标是否自洽）与「回滚」；回滚链需要单独的四段核验。

## 与现有模式的关系

| 相关模式 | 关系 | 说明 |
|---|---|---|
| [release-eligibility-invariant-gate](release-eligibility-invariant-gate.md) | 相邻易混 | 对方判定「这次发布有没有资格」（坐标/关卡/人工旁路）；本模式判定「发布的内容有没有真的到达终端」 |
| [evidence-timing-gate](evidence-timing-gate.md) | 层级互补 | 对方管对外动作的时间窗与退路；本模式管动作执行后的传播可达性 |
| [verification-scope-bounding](verification-scope-bounding.md) | 验证支撑 | 对方要求结论写明「谁查、查哪份、截至何时、不覆盖什么」；本模式给出四段式口径，可直接作为其发布场景的具体化 |
| [single-authority-declaration-alignment](../governance-strategy/single-authority-declaration-alignment.md) | 相邻 | 对方管多载体声明定源；本模式管多发布面各自的实际可达状态，二者可组合成「声明—实际」对账 |

## 沉淀与校验记录

- **上游会话**：`sc-20261215-session-retro`（R→I→E，24 条事实 / 5 条洞察），上游报告 [会话全链路复盘](../../../reports/milestones/task-reports/retrospective-session-okf-stale-path-cache-20261215/index.md)；
- **沉淀会话**：`sc-20261215-session-retro-pattern`（2026-12-15，入库判定 R→I→E→V）；
- **去重判定**：比对 4 个候选——`release-eligibility-invariant-gate`（发布资格）、`evidence-timing-gate`（时序）、`verification-scope-bounding`（结论限定）、`single-authority-declaration-alignment`（声明定源）；按作用对象（传播链路段）、核心动作（逐段取证与断裂定位）、层级（发布后验证层）裁定不重复；`release-eligibility-invariant-gate` 的行文里出现过「RTD 关卡」，但对象是版本坐标与关卡可达性，不是内容是否到达读者；
- **成熟度校验**：对照总索引等级表定为 L1-draft（单案例），升级条件见 `maturity_note`；
- **抽象化纪律**：正文只保留四段骨架与判据；本仓的 GitCode/GitHub 双远端、Pages workflow 名、RTD 探测命令等具体信息保留在上游报告，未复制入库；
- **沉淀 V 门（4 视角）**：① 魔鬼代言人——「四段」是否过拟合本站点？裁定：四段是「提交→托管→构建→分发」的最小完备划分，npm/镜像/移动端可同构映射，故保留但要求迁移示例至少给三个域；② 新人视角——无 CI 项目如何取证？已补「手工构建 + 产物校验和」替代手段；③ 老板视角——逐段取证的成本是否过度？裁定：每段一条命令，总成本低于一次误报「已上线」的返工；④ 未来视角——当发布链引入统一可观测平台（一条 API 报到站点）时，本模式退化为「查一条记录」，复查触发器是「构建平台提供内容级部署 API」。
