---
okf_version: "0.2"
type: Log
id: "ai-workspace-tools-log"
title: "生成日志与已知缺口"
category: "platform"
description: "本知识包的编排过程、CMD-LOG 摘要、已知缺口、复跑与更新方法。"
tags: [日志, CMD-LOG, 已知缺口, 复跑]
status: "draft"
stale_after: "2027-05-28"
date: "2026-11-28"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261128-ai-workspace-tools）"
source: "会话执行记录"
generated_at: "2026-11-28T12:55:00+08:00"
---

# 生成日志与已知缺口

## 1. 编排信息

| 项 | 值 |
|---|---|
| Session | sc-20261128-ai-workspace-tools |
| 技能 | seven-concepts-cmd（方法论编排） |
| 场景 | 场景 4 知识沉淀 + 场景 5 创新选型复合 |
| 链路 | R → I → F → V → E（C 阶段仅做索引登记，不提交代码） |
| depth | standard（V 强制，未裁剪） |
| 采集时点 | 2026-11-28（Asia/Shanghai） |

## 2. CMD-LOG 摘要

```text
S0  CMD_START        四款 AI 工作工具调研+对比+选型
S1  SCENARIO_DETECTED  knowledge + innovation 复合场景
S2  CHAIN_SELECTED    R→I→F→V→E→C
R0  CONCEPT_STARTED   四路网络调研（官方文档+定价页+财报+媒体）
R1  CONCEPT_COMPLETED 47 条编号事实、21 个信源 → G1 PASSED
I0  CONCEPT_COMPLETED 6 条四元组洞察 → G2 PASSED
F0  CONCEPT_COMPLETED 4 条公理+双轴决策树 → 交付 V 审查
V0  CONCEPT_STARTED   四视角对抗审查
V1  CONCEPT_COMPLETED 8 条攻击（采纳5/部分2/驳回1）→ V门 PASSED
E0  CONCEPT_COMPLETED 1 个模式卡+8 条反模式 → G3 PASSED
E1  交付              Wiki 原子包 11 个文件 + 洞察报告
S99 CHAIN_COMPLETED
```

## 3. 质量门记录

| 质量门 | 标准 | 结果 |
|---|---|---|
| G1 事实无因果词 | ≥20 条、可溯源、无推断词 | 47 条通过，因果性表述全部移入洞察/报告 |
| G2 洞察四元组 | ≥3 条，现象/根因/影响/建议完整 | 6 条通过 |
| G3 模式可迁移 | 触发+步骤+反模式（≥3）+检验+迁移 | 1 模式 8 反模式，L1 单领域标记 |
| V 门 | 四视角、≥5 条、采纳≥2 | 8 条、采纳 5 条，通过 |
| G4 行动项 | 单一职责、可验证 | 个人/企业两套建议均为可独立执行项；本次不执行 git commit |

## 4. 已知缺口（not-collected / unverified）

| 缺口 | 原因 | 后续允许动作 |
|---|---|---|
| 各产品真实界面截图 | 桌面客户端与登录态页面无法通过公开网页抓取取得；本包改用 AI 场景示意图+Mermaid，明确不冒充真实截图 | 人工安装客户端后按版本补截图，替换示意图 |
| 豆包工作 ¥198 与 ¥99 两口径的包含关系 | 官方页与媒体报道页面独立，无页面解释二者映射 | 企业采购时索取正式报价单与点数清单 |
| 厂商未公开的企业折扣实价 | 渠道销售口径称存在议价空间（S18），无公开数据 | 以企业实际询价单登记，不入公开知识包 |
| 千问办公完整能力 | 仅作行业对照引用，非本包教程对象 | 另立专题调研 |
| 模型实测成功率/任务质量横评 | 无公开可信的同口径评测，本包不做能力排名 | 用本包 05 篇单位任务成本法在自有任务上实测 |
| ~~RTD 外链图片可构建性~~（2026-11-29 已闭环） | 初版配图为远程 URL，预览显示空白；根因与修复见第 7 节 | 已全部本地化至 `assets/`，本项关闭 |

## 5. 配图与图表约定

- 5 张配图均为文本生图 API 生成的**场景示意图而非产品截图**，2026-11-29 起全部本地化存放于 `assets/`（JPG，1:1 方形，均带平台"AI 生成"水印），Markdown 以相对路径引用，支持离线阅读与 Sphinx 构建。
- 配图与主题对应：`cover-banner.jpg`（AI 总览）、`trae-ide-scene.jpg`（开发者工作区）、`doubao-desktop-scene.jpg`（桌面办公）、`lark-doubao-work-scene.jpg`（团队协作）、`workbuddy-scene.jpg`（数据看板）。
- 11 张 Mermaid 图覆盖：产品关系、品牌时间线、行业趋同/分歧、Trae 工作流与计费、三模式决策、全局选型决策树。
- 如 Mermaid 渲染环境不可用，所有结论在相邻表格与正文中均有等价文字表述，不依赖单张图传递关键信息。

## 6. 复跑与更新方法

1. 按 [信源台账](references/source-inventory.md) 的 21 个 URL 重新抓取，优先 P0 官方页面。
2. 对照 [事实台账](references/facts.md) 逐条核验，失效条目标 `deprecated` 而非删除，保留变更轨迹。
3. 重点复查三个高频变动面：定价页、品牌/入口名称、套餐积分量。
4. 更新 `date` 与 `stale_after`（默认 +6 个月），在本日志追加更新记录。
5. 重跑链接检查：`python .agents/scripts/docs-metadata/check-links.py --path docs/knowledge/platform/ai-workspace-tools-wiki`。

## 7. 缺陷修复记录：配图空白（2026-11-29 闭环）

**现象**：用户反馈 `concepts/01-trae-usage.md` 等 5 篇文档的配图显示空白。

**取证过程（R）**：

1. 直接请求远程 URL，接口存活且返回 `Content-Type: image/jpeg`，初判 URL 有效。
2. 下载 5 张图后发现 sha256 完全相同（均为 176626 字节、哈希前缀 `e330cd023298a812`），而 5 条 URL 的 prompt 互不相同。
3. 打开该图确认内容为文字占位图：**"The image is generating... Please refresh page to preview."**
4. 对照实验（共 6 轮、30+ 次请求）确认接口行为：
   - 该文本生图接口对未命中可服务缓存的 prompt 统一返回固定占位图，**重试与等待不会触发补生成**（同一 prompt 6 次重试均为占位图）；
   - 尺寸参数中仅 `square` 能稳定返回真图，`square_hd`、`landscape_4_3`、`landscape_16_9`、`portrait_4_3` 实测均回退占位图；
   - 短而具体的 prompt 命中率高，初版使用的长复合句 prompt（含逗号多从句）全部未命中。
5. 叠加因素：远程主机 `trae-api-cn.mchost.guru` 属内网域名，Markdown 预览与 Sphinx 构建环境对远程图的加载本身也不可靠，违反知识站点离线可用约束。

**修复动作（C）**：

1. 探测并选定 5 个确认返回真图的短 prompt（`artificial intelligence`/`developer workspace`/`office desk with laptop`/`team collaboration meeting`/`data analysis`），统一用 `image_size=square` 重新获取。
2. 5 张真图（哈希互不相同）下载至 `assets/`，5 篇 Markdown 的远程 URL 全部改写为本地相对路径（根目录文档用 `assets/`，concepts/ 下用 `../assets/`）。
3. 链接检查与 Mermaid 校验复跑通过。

**预防措施**：

- 本知识库后续配图一律"先下载到本地 `assets/` 再相对引用"，禁止直接内嵌远程生图 URL。
- 调用该生图接口时只用 `square` 尺寸与简短具体 prompt；拿到响应后必须校验 sha256 ≠ 占位图哈希 `e330cd023298a812`（或人工目检非 "image is generating" 占位图）再入库。
- 配图为 1:1 方形且部分含 AI 文字伪影，均保留"AI 生成/非真实截图"标注；需要精确界面图时走人工客户端截图路径。
