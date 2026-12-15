---
okf_version: "0.2"
type: Log
id: "action-first-wiki-log"
title: "生成日志与已知缺口"
category: "business"
description: "本知识包的编排过程、CMD-LOG 摘要、质量门记录、已知缺口、复跑方法与门禁基线。"
tags: [日志, CMD-LOG, 已知缺口, 复跑, 门禁基线]
status: "draft"
stale_after: "2027-06-30"
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261215-action-first-wiki）"
source: "会话执行记录"
generated_at: "2026-12-15T16:30:00+08:00"
---

# 生成日志与已知缺口

## 1. 编排信息

| 项 | 值 |
|---|---|
| Session | `sc-20261215-action-first-wiki` |
| 技能 | `seven-concepts-cmd`（方法论编排） |
| 场景 | 场景 4 知识沉淀 |
| 链路 | `R → I → E → V → C`（E 在 V 后；C 为落盘交付 + 索引登记） |
| depth | standard（V 强制，未裁剪） |
| 内容敏感度 | 公开（无登录墙、无邀请码；公开文章与公开人物） |
| 采集时点 | 2026-12-15（GMT+8） |

## 2. 采集路径（图片型图文的特殊情况）

本文为 `item_show_type=8` 的图片型图文，网页文本层只有摘要，正文在 11 张图页里。实际采集路径：

1. `curl` 取页面 HTML（约 3 MB）；
2. 解析 `window.cgiDataNew` 取标题、账号、发布时间、`picture_page_info_list`；
3. 下载 23 个图页 URL（同页重复副本较多，逐页读取后确认有效内容页 11 张）；
4. 逐页读取并转录为结构化笔记（不保存图页到 `docs/`，缓存只在 `.temp/`）；
5. 用 S02–S11 对四段引语与数字做外部核验。

> **可复用判据**：微信公众号页面若无 `#js_content` 且 `item_show_type=8`，正文只能在 `picture_page_info_list` 的图页里，需按图读取；`content_noencode`/`desc` 只是摘要，不能当正文。

## 3. CMD-LOG 摘要

```text
S0  CMD_START          全面学习+洞察一篇公众号图片型图文，生成OKF wiki教程、萃取可复用Skill、导出报告
S1  SCENARIO_DETECTED  场景4 知识沉淀（"全面学习+洞察"+"生成教程"；非复盘、非故障、非重构）
S2  CHAIN_SELECTED     R→I→E→V→C
R0  CONCEPT_STARTED    公开性判定 → 抓取 S01 → 解析图页清单 → 下载 23 图页 → 逐页转录
R1  CONCEPT_COMPLETED  46 条编号事实（20 page_fact + 14 author_claim + 12 external_fact）→ G1 PASSED
I0  CONCEPT_COMPLETED  4 条四元组洞察（想得深≠想得多/可逆性分诊/单点复利/金句经济）→ G2 PASSED
V0  CONCEPT_STARTED    四视角对抗审查（魔鬼代言人/新人/老板/未来）
V1  CONCEPT_COMPLETED  11 条攻击（采纳8/部分2/驳回1）→ V门 PASSED
E0  CONCEPT_COMPLETED  模式卡「可逆优先四步」四步五反模式，L1 → G3 PASSED
C0  CONCEPT_COMPLETED  17 个文件（14 内容 + 3 目录 README）+ 上层索引双登记 + 2 个 Skill 四处登记 → G4 PASSED
S99 CHAIN_COMPLETED
```

## 4. 质量门记录

| 质量门 | 标准 | 结果 |
|---|---|---|
| G1 事实无因果词 | ≥20 条、可溯源、无推断词 | 46 条通过；含因果意味的原文改写为「写/称/主张」 |
| G2 洞察四元组 | ≥3 条，陈述/证据/反常识/行动完整 | 4 条通过，维度互不重叠 |
| G3 模式可迁移 | 触发+边界+步骤+反模式（≥3）+检验+迁移+成熟度 | 1 模式 4 步 5 反模式，L1 附升级条件 |
| V 门 | 四视角、≥5 条、采纳≥2、回归确认 | 11 条、采纳 8、部分 2、驳回 1，通过 |
| G4 原子文件 | 单一职责、可独立验证、索引登记 | 17 个文件（14 内容 + 3 目录 README）；概念页均在原子化篇幅门内 |

## 5. 已知缺口（not-collected / unverified）

| 缺口 | 原因 | 后续允许动作 |
|---|---|---|
| 「凡是不赚钱的人，脑子都非常复杂」的一手出处 | 中文转述遍布多个平台，无英文原文、股东信或访谈实录（N-01） | 只按「页面转述、归属存疑」引用；找到一手后回填 Q-01 |
| 纳瓦尔两段引语的一手出处 | 检索无结果（N-02） | 不引用该两句作论据 |
| 「世界没有不可能…」的马斯克原文 | 检索未获（N-03） | 只引用有实录的第一性原理表述（S07） |
| Dan Koe「造物主极简进攻模式」命名出处 | 未检索到该名称（N-04） | 按「页面概括」引用 |
| 30w 粉丝 / 小 100w / 90% 的原始记录 | 全部单方叙述（N-05） | 只作叙事材料，不作收益预期 |
| 文章所用 AI 工具与提示词 | 正文未给（N-06） | 只描述分工原则，不给工具推荐 |
| 失败样本与成功率 | 全文无（A-01） | 不给出任何成功概率；如需实证另立 90 天专题 |

## 6. 复跑与更新方法

1. 按[信源台账](references/source-manifest.md)的 S01 URL 重新抓取，确认页面仍可读、`picture_page_info_list` 仍可取；
2. 对照[事实台账](references/facts.md)逐条核验，失效条目标 `deprecated` 而非删除；
3. 优先复查三个高频变动面：**图页内容是否被替换**、**四段引语是否出现一手出处**、**Dan Koe 是否发布新的工时自述**；
4. 更新 `date` 与 `stale_after`（默认 +6 个月），在本日志追加更新记录；
5. 重跑校验见下一节。

## 7. 门禁执行命令

```bash
# docs 三件套（frontmatter / toctree / UTF-8）
uv run --no-project --python 3.14 --with pyyaml python scripts/docs/check-frontmatter.py docs/knowledge/business/action-first-wiki
uv run --no-project --python 3.14 --with pyyaml python scripts/docs/check-toctrees.py docs/knowledge/business/action-first-wiki
uv run --no-project --python 3.14 --with pyyaml python scripts/docs/check-utf8.py docs/knowledge/business/action-first-wiki

# 链接门（含 frontmatter 路径字段）
python3.14 .agents/scripts/docs-metadata/check-links.py --paths docs/knowledge/business/action-first-wiki docs/knowledge/index.md docs/knowledge/business/index.md --check-frontmatter-paths

# 技能质量门与注册门
python3.14 .agents/scripts/retro-methodology/check-skill-quality.py --path .agents/skills/action-first-triage --score --threshold 100
python3.14 .agents/scripts/retro-methodology/check-skill-quality.py --path .agents/skills/single-leverage-task --score --threshold 100
python3.14 .agents/scripts/retro-methodology/check-skill-registration.py --json
```

## 8. 写作过程中的可复用判据

| 判据 | 来历 |
|---|---|
| 图片型图文先判 `item_show_type`，正文按图页读取，摘要字段不能当正文 | 本次采集路径（§2） |
| 同一句引语出现两种归属时，**并列保留、不择一**，正文只用「页面转述」 | C-01 |
| 「每天 X 小时」类处方先查本人自述口径，再决定是否引用 | P-04、C-02 |
| 成功案例必须拆「可迁移判据 / 不可迁移条件」两栏后再引用 | 03 篇、A-03 |
| 量化承诺（90%、半年、翻身）默认 `unverified`，不进入模式检验指标 | P-03、P-05 |
| 涉及「去做某行业」的建议，先查作者是否从该行业获益 | A-02、读法三问 |
