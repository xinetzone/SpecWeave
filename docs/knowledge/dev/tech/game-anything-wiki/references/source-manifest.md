---
okf_version: "0.2"
id: "game-anything-source-manifest"
type: Reference
title: "信源台账（S01～S09）"
description: "本知识包全部信源：公众号源文、GitHub 仓库元数据/README/文件树/内置 skill、npm 注册表、HKUDS 组织与关联仓库；含级别、访问时间、用途与公开性判定结论。"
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
    - id: wechat-runtime-meta
category: "tech"
tags: [信源, 溯源, 公开性, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "S01 源文；S02 GitHub 仓库元数据；S03 README；S04 仓库文件树；S05 ga-mod 内置 skill；S06 npm registry；S07 HKUDS 组织；S08 HKUDS 关联仓库；S09 微信页面运行时元信息。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/references/source-manifest.toml"
---

# 信源台账（S01～S09）

> 采集时点：2026-12-15 14:05–14:40（Asia/Shanghai）。分级：**P0** 平台结构化数据/官方仓库结构化接口，可独立复核；**P1** 项目方自述文档（README / 内置 SKILL.md）；**P2** 媒体转述。P1 只能证明「项目方这样声明」，不能证明「在任意场景都成立」。

## 1. 公开性判定（Public-Only Gate）

| 检查项 | 结论 | 证据 |
|---|---|---|
| 账号归属 | 公众号「开源日记」，作者署名同为「开源日记」（页面 `nickname` / `author` 字段一致） | S09 |
| 访问是否需要登录 | 不需要。未携带 Cookie、未登录态直接 HTTP 200 取回 3.94 MB HTML | 抓取实测 |
| URL 访问控制参数 | 无 `code` / `token` / `invite` / `pwd`；仅有 `from=industrynews` 与 `color_scheme=light` 两个非鉴权参数 | URL 字面 |
| 是否绕过验证码/限流 | 未绕过。单次 GET，无重试风暴 | 抓取记录 |
| 全文是否入库 | **否**。仅保留结构化事实、短引用与图片 URL 指针；正文原文留在 `.temp/`（不入库、按期清理） | 落盘策略 |
| 结论 | **公开内容（Public）** → 标准工作流，产出入根 `docs/` | — |

## 2. 信源清单

| 键 | 级别 | 信源 | URL/位置 | 采集时间 | 用途与备注 |
|---|---|---|---|---|---|
| S01 | P2 | 公众号「开源日记」文章《短短 48 小时 2900 人 Star，港大又开源了。》 | https://mp.weixin.qq.com/s/jlVTMIUIWgIARFRjVXRi_w | 2026-12-15 14:05 | 发布 2026-12-08 15:31:45（+08:00）；作为线索与叙事样本，不作为事实权威；19 项声明逐条核验见 [verification](verification.md) |
| S02 | P0 | GitHub REST API：仓库元数据 | https://api.github.com/repos/HKUDS/Game-Anything | 2026-12-15 14:10 | 创建 2026-12-06T05:12:35Z；pushed 2026-12-14T13:39:17Z；stars 7,510；forks 708；open issues 24；MIT；主语言 JavaScript；size 363,219 KB；homepage `https://agx.cool` |
| S03 | P1 | 仓库 README（main 分支） | https://github.com/HKUDS/Game-Anything | 2026-12-15 14:12 | 定位、学习循环、新闻时间线、九步流程、六检、CLI 表、AI Practice、Agent Training、21 款游戏表、Roadmap |
| S04 | P0 | 仓库文件树（Git Trees API，recursive） | https://api.github.com/repos/HKUDS/Game-Anything/git/trees/main?recursive=1 | 2026-12-15 14:18 | 4,933 条 blob/tree；`games/` 21 个目录；`modes/guided/templates/` 31 个题材模板 + `_shared` |
| S05 | P1 | 仓库内置 skill `ga-mod` | https://github.com/HKUDS/Game-Anything/blob/main/modes/guided/skills/ga-mod/SKILL.md | 2026-12-15 14:20 | 6 款「已拥有游戏」的 Mod 主题与安装方式；`build/verify/release` 与 `untested` 徽章规则 |
| S06 | P0 | npm registry | https://registry.npmjs.org/game-anything | 2026-12-15 14:20 | `latest` = 0.1.3；版本序列仅 `0.0.0-stage`、`0.1.3`（版本号被重置过） |
| S07 | P0 | HKUDS 组织元数据 | https://api.github.com/orgs/HKUDS | 2026-12-15 14:35 | 显示名「✨Data Intelligence Lab@HKU✨」；public_repos 94 |
| S08 | P0 | HKUDS 关联仓库元数据 | https://api.github.com/repos/HKUDS/LightRAG · https://api.github.com/repos/HKUDS/RAG-Anything | 2026-12-15 14:35 | LightRAG 41,179 stars（EMNLP2025）；RAG-Anything 25,676 stars |
| S09 | P2 | 微信页面运行时元信息（HTML 内嵌变量） | 同 S01 | 2026-12-15 14:05 | `msg_title`、`nickname`=开源日记、`author`=开源日记、`ct`=1796715105 → 2026-12-08 15:31:45 +08:00 |

## 3. 采集手段与偏差声明

| 项 | 事实 |
|---|---|
| 抓取路径 | `Invoke-WebRequest` + 桌面 Chrome UA 直取 HTML（`WebFetch` 对公众号返回空，属工具侧已知限制） |
| 正文抽取 | 正则定位 `id="js_content"` 容器，按 `<p>/<section>/<img data-src>` 结构化转为纯文本，得到 3,358 字、15 个图片指针、0 个表格、0 段代码块 |
| 未做的事 | 未登录、未破解、未截图 OCR；未保存正文全文到 `docs/`；未访问 AGX 前端 SPA 的业务数据接口 |
| 已知盲区 | AGX 平台的场次/玩家数（文章里「7 场比赛」「六百多人玩过」）不在仓库与 README 中，本次未取得可复核结构化数据，一律降级为 `single-source` |
| 复核成本 | 全部 P0 信源为公开只读接口，任何人可在同一 URL 复跑；数值会随时间变化，引用时必须带采集时点 |

## 4. 使用约定

1. **S02/S04/S06/S07/S08** 为独立可复核数据，用于校正源文的时点、数量与归属。
2. **S03/S05** 为项目方自述：可证明「项目声称实现了什么」，不能证明「在任意项目上有效」；本包所有机制描述默认属于这一级。
3. **S01** 仅作线索：其「2900 Star / 7 场比赛 / 六百多人玩过」均需回到平台或注册表复核，复核结论见 [verification](verification.md)。
4. 所有数量均标注采集时点；本包**未在本机安装或运行 Game-Anything**，无端到端实测数据。
