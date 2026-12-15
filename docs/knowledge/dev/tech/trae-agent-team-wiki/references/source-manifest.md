---
type: Reference
id: "trae-agent-team-wiki-source-manifest"
title: "信源登记：TRAE Agent Team（S01～S15）"
category: "tech"
tags: ["trae", "agent-team", "source-manifest", "okf"]
date: "2026-12-14"
last_verified: "2026-12-15"
status: "verified"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "本束全部事实的信源台账：官方公众号/微博/视频号/论坛公告、TRAE 官方文档六个相关页面、官方更新日志与文档索引、第三方深度实测、本机客户端取证；逐项标注级别与访问时点。"
stale_after: "2027-03-13"
---

# 信源登记

> **采集声明**：账号归属为 TRAE 官方渠道（公众号 `TRAE`、微博 `TRAE_CN`、视频号 `TRAE.ai`、官方社区 `forum.trae.cn`、官方文档 `docs.trae.cn`）。全部页面均在**未登录**状态下取回，无邀请码、无验证码绕过、无付费墙。
> **采集时点**：2026-12-14（首次采集，S01～S14），2026-12-15（增补 S15 官方视频号）。功能处于「逐步放量」期，页面与行为会继续变化，本束结论以对应信源的采集时点为准。

## 信源总表

| 编号 | 信源 | 版本/时点 | 级别 | 可访问性 | 用途 |
|---|---|---|---|---|---|
| S01 | 公众号文章《TRAE 上线「Agent Team」：组建你的超级开发团队！》（账号：TRAE） | 页面 `ct=1797217860`（2026-12-13）；抓取 2026-12-14 | B | 公开，无需登录；`#js_content` 抽取得正文 4,088 字符 | 学习线索与主叙事 |
| S02 | 官方微博 `TRAE_CN` 发布「TRAE Agent Team 正式上线！」 | 抓取 2026-12-14 | B | 公开，移动端页面可读 | 发布事实、放量状态、限免日期 |
| S03 | 官方社区活动帖《【有奖测评送 Ultra】TRAE「Agent Team」上线｜晒出你的超级开发团队》（topic 612674，作者 TRAE-小阳，官方运营） | 发布 2026-12-14；抓取同日 | B | 公开 | 入口步骤、两种组队方式、运行协作三步、活动时间 |
| S04 | 官方文档《智能体概述》`docs.trae.cn/ide/agent-overview` | 抓取 2026-12-14 | A | 公开 | 智能体能力与工作流、内置智能体清单 |
| S05 | 官方文档《内置智能体：Agent》`docs.trae.cn/ide/built-in-agent` | 抓取 2026-12-14 | A | 公开 | 主智能体职责、子智能体调用、方案先确认 |
| S06 | 官方文档《子智能体（Subagent）》`docs.trae.cn/ide/subagents` | 抓取 2026-12-14 | A | 公开 | 独立上下文、按 `description` 调度、frontmatter 字段、目录与覆盖规则 |
| S07 | 官方文档《创建并管理自定义智能体》`docs.trae.cn/ide/agent` | 抓取 2026-12-14 | A | 公开 | 角色可配置项：提示词、MCP Server、内置工具、可被调用开关 |
| S08 | 官方文档《技能（Skill）》`docs.trae.cn/ide/skills` | 抓取 2026-12-14 | A | 公开 | Skill 的 `SKILL.md` 定义与按需加载机制 |
| S09 | 官方文档《内置工作流：Plan、Spec 与 Goal》`docs.trae.cn/ide/built-in-workflows` | 抓取 2026-12-14 | A | 公开 | 方案/规格/目标三种「先确认后执行」工作流 |
| S10 | 官方文档《重磅升级：TraeCode 与 TraeWork 已融合为全新的 TRAE》`docs.trae.cn/ide/traework-to-traecode-data-migration` | 抓取 2026-12-14 | A | 公开 | Agent 模式与 IDE 模式、多 Agent 并行、自动化任务 |
| S11 | 官方更新日志 `docs.trae.cn/ide_changelog` | 抓取 2026-12-14；首条为 2026-11-17（v3.4.21） | A | 公开 | 证明「更新日志尚未收录 Agent Team」 |
| S12 | 官方文档索引 `docs.trae.cn/llms.txt` | 抓取 2026-12-14 | A | 公开 | 证明「文档站尚无 Agent Team / Agent Flow 专页」 |
| S13 | 量子位《刚刚，TRAE上线Agent Team：打工人的三省六部》（新浪财经转载） | 发布 2026-12-14 13:14；抓取同日 | C | 公开 | 第三方实操过程、交互细节与个人实践结论 |
| S14 | 本机客户端取证 `D:\Trae CN`（`resources/app/product.json`、`out/vs/workbench/workbench.desktop.main.js`、`out/nls*.json`） | 构建日期 2026-12-11，commit `2d68ff1ff5df59da6527f31cf7b2248eb4558cb7` | D | 本机可复核 | 证明「本机该构建不含 Agent Team 文案，未做 UI 实测」 |
| S15 | 官方视频号 `TRAE.ai`（蓝 V）发布《TRAE Agent Team 正式上线！》（`weixin.qq.com/sph/AkquiZFRVk`，跳转 `channels.weixin.qq.com/finder-preview/pages/sph?id=AkquiZFRVk`） | 发布 2026-12-14；抓取 2026-12-15 | B | 公开分享页；**文案/封面/互动数据可见，视频本体被「可扫码前往微信观看此内容」拦截，未播放** | 同日官方口径的第三渠道；用于交叉核对发布文案，不提供新机制信息 |

## 级别定义

- **A**：官方产品文档与官方索引。可逐页复核，是最稳的机制依据；但文档滞后于发布，缺失本身也是证据。
- **B**：官方发布物（公众号、微博、社区公告）。属于第一方声明，可引用为「官方怎么说」，但不是可执行规格。
- **C**：第三方媒体实测。只作过程线索与体验描述，不升格为产品事实。
- **D**：本机取证与平台元数据。只证明「这台机器上是什么样」，不代表全量。

## 访问方式与可复现性

```powershell
# 公众号页面：必须带桌面浏览器 UA，否则可能返回空壳
$ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
Invoke-WebRequest -Uri 'https://mp.weixin.qq.com/s/LnNf23IC2hsRdkNpbMWzkg' -UserAgent $ua

# 本机取证：构建日期与文案命中
(Get-Content 'D:\Trae CN\resources\app\product.json' -Raw | ConvertFrom-Json) | Select-Object version, date, commit
Select-String -Path 'D:\Trae CN\resources\app\out\vs\workbench\workbench.desktop.main.js' `
  -Pattern 'Agent Team','agentTeam','团队助理','Agent Flow'
```

- 公众号正文抽取方式为页面内 `div#js_content` 去标签后的纯文本，不保存原文全文，仅保留引用所需的短语。
- 官方文档均可在 `docs.trae.cn/llms.txt` 索引中定位；引用时去掉 `.md` 后缀。
- 本机 `D:\Trae CN` 为 TraeCode 侧安装（`product.json.version=1.107.1`，`traeVersionCode=20250325`，`date=2026-12-11`）；`1.107.1` 是随包 VS Code 内核版本，不等于 TRAE 产品版本号。

## 失败清单（未采集 / 未核验）

| 项 | 状态 | 原因 | 后续允许动作 |
|---|---|---|---|
| 客户端 Agent Team 界面与真实运行 | `not-collected` | 本机构建日期早于发布日，且功能逐步放量；无 UI 可复现路径 | 升级客户端后按 S03 三步补实测，回填本表 |
| 微博附带视频内容 | `not-collected` | 只取回博文文本与视频链接，未下载视频 | 需要时人工观看并登记要点 |
| 视频号视频本体（画面 / 口播 / 时长） | `not-collected` | 预览页覆盖二维码并提示「可扫码前往微信观看此内容」，未登录浏览器内只有封面与文案；不绕过扫码墙 | 在微信内观看后人工登记要点，或由用户提供逐字稿/录屏再补事实 |
| 社区用户反馈与踩坑帖 | `not-collected` | 检索可见标题（如「AgentTeam 对话框不能上传附件」），但未逐帖打开取证 | 打开原帖并登记后才可写入事实 |
| Agent Flow 的触发规则语法、确认节点类型 | `unverified` | 官方文档索引无对应专页 | 等官方文档补齐或实测录屏 |
| 会员额度消耗与计费方式 | `unverified` | 官方未在本次发布物中给出计费口径 | 查订阅页与账单后再补 |
| 企业版/组织级权限与治理细节 | `unverified` | 仅见「跨角色组织治理」的演进方向表述 | 查企业版文档或采购咨询 |

## 相关文档

- [编号事实清单](facts.md)
- [P0 核验报告](verification.md)
- [知识地图（I 阶段）](knowledge-map.md)
- [对抗审查记录](adversarial-review.md)
