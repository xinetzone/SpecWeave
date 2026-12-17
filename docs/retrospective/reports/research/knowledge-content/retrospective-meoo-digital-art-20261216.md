---
type: Report
id: "retro-20261216-meoo-digital-art-wiki"
title: "秒悟 Meoo 数字艺术动画教程的知识沉淀复盘：三档输入、七段契约与零 UI 禁令"
scenario: knowledge
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261216-miaowu-digital-art
scope: project
status: archived
topic: meoo-digital-art
date: "2026-12-16"
source: "事件：对微信公众号「秒悟Meoo」2026-12-03 公开教程文《小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）》执行「全面学习+洞察」任务；采集 1 篇厂商教程文 + 2 份 Meoo 官方文档 + p5.js 官网与 @types/p5 包登记 2 个外部印证 + 2 束同库相邻束对照，落盘为 OKF v0.2 知识包（44 条编号事实、18 项 P0 核验 14✅4⚠️0❌、5 条四元组洞察、12 条构造物、6 篇概念教程 + 3 篇 reference + 洞察/模式/日志），并萃取原生 Skill generative-art-prompt-design、沉淀模式「生成艺术提示词契约」。任务：以七概念方法论编排执行 R→I→E→V→C、导出本报告。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-meoo-digital-art-20261216.toml"
---

# 秒悟 Meoo 数字艺术动画教程的知识沉淀复盘：三档输入、七段契约与零 UI 禁令

## 执行摘要

任务范围：从用户给出的一篇微信公众号教程文（`https://mp.weixin.qq.com/s/Vl52qpP0asa1Sec6a5g6Mg`，标题《小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）》，2026-12-03 15:28，账号「秒悟Meoo」）出发，到 OKF v0.2 知识包 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/`（15 个文件）落盘，到萃取原生 Skill `generative-art-prompt-design` 并完成四处登记、沉淀模式「生成艺术提示词契约」、导出本报告的完整闭环。

本次产出 **44 条编号事实**（页面事实 14 / 源文主张 30）、**18 项 P0 核验（14 ✅ / 4 ⚠️ / 0 ❌）**、**5 条四元组洞察（I1–I5）**、**12 条构造物（T-001–T-012）**、**4 条脱平台迁移实践（M1–M4）**、**1 个可复用模式「生成艺术提示词契约」**、**1 个原生 Skill（v1.0.0，质量门 100/100）**。

> **核心结论**：这篇教程最容易被复述的是「用提示词就能做数字艺术动画」，最值得拿走的却是**提示词的规格化写法**——四段完整提示词共享同一条七段骨架（目标与运行 / 视觉与图层 / 系统与相变 / 时序与物理 / 元素与事件 / 交互与例外 / 工程与验收）；三种「方式」本质是按手头材料选**三档输入**（提示词 / 参考图 / 参考视频）；「可复现三件套」（固定步长 + 固定种子 + `?t=` 定位定格）与「零文字、零 UI」禁令让作品可验收、不被 AI 擅自加控件。反过来，全文**没有成片链接、源码、成功率或成本数据**（核验项 12、13），「极致模式」未获官方文档印证（核验项 6 ⚠️），「数字艺术动画 = p5.js 动画」是窄化定义（核验项 9 ⚠️），文末抽奖已于 12 月 10 日开奖（核验项 10）——所以本束 `status: draft`，并把「不把提示词要求当平台承诺、不把源文当实测」写成硬约束。

方法论链路：场景 4 知识沉淀（「全面学习+洞察」+「生成 OKF Wiki 教程」+「萃取可复用 Skill」+「导出报告」），链路 `R → I → E → V → C`，`depth=standard`。

> 本报告所有数字均为 **2026-12-16 现跑快照**。源文事实冻结在采集时点（`stale_after` 2027-06-03）；口径与具体平台解耦。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述。完整台账见知识包 [references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/references/source-ledger.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact` | 14 | F-001–F-014 | 标题、账号「秒悟Meoo」、时间 2026-12-03 15:28（`ct=1796282932`）、URL、体量（14,613 字符 / 224 段 / 8 图 / 1 内嵌视频）、五部分结构、无作者与无广告标注、4 段提示词统计（5,747/1,578/1,869/2,613 字符，合计 11,807）、模型建议行、零成本/成功率数据、活动条款、零作品链接、方式三无完整提示词 |
| `author_claim` | 30 | F-015–F-044 | 导语 4 + 方式一 10 + 方式二 10 + 方式三与文末 6 |
| **合计** | **44** | F-001–F-044 | 厂商教程口径；平台能力部分经 `S2`、`S3` 交叉印证 |

**信源清单**：`S1` 源文；`S2` 官方文档《网页应用搭建》；`S3`《支持模型介绍》；`S4` p5.js 官网；`S5` `@types/p5` npm 页；`S6` 同库 `miaowu-vibe-video-guide`；`S7` 同库 `miaowu-product-guide`。注意：`S2`、`S3` 与 `S1` 同属平台方一手材料，不构成对效果与活动条款的独立核验。

关键事实抽样：

| 编号 | 事实 |
|---|---|
| F-016 | 源文定义：数字艺术动画 = 用电脑、平板等数字工具创作的 p5.js 动画（窄化定义 ⚠️） |
| F-020 | 第一次写先交代三件事：画面里有什么、它怎么动、碰一下会发生什么 |
| F-021–F-022 | 《捕梦网》：原生 P5JS 单页动画；点击/触摸/拖动无影响；无操作说明/评分/弹窗/播放按钮/音效/滚动/自动循环 |
| F-024–F-025 | 《捕梦网》：45×30=1,350 质点、2,625 条约束、第 100 帧释放 1,204 内点；60 步/秒、Verlet 惯性 0.988、风量 envelope 五段 |
| F-027 | 《捕梦网》验收：开场/盛风/收尾/输入与视口四组；检查 1440×900 与 390×844；DPR 1 与 2 几何一致 |
| F-031 | 《MoonFishing》：4:5 448×560；蜘蛛放线→月亮下落→蛛丝回弹→53 只蝴蝶聚拢；鼠标/触屏交互 |
| F-033 | 《Moonlight Garden》底图约束：保留原像素、不要程序化重绘、不要生成近似图替换、动效叠加对齐 |
| F-034 | 《Moonlight Garden》「最高优先级：零文字、零 UI」+ 逐项枚举禁止；React+TS+原生 Canvas 2D |
| F-035 | 《琴上星河》：9:16 1080×1920；18 秒；`mulberry32` 种子；固定步长 `dt=1/60` 每帧最多补 6 步；`?t=` 定位截图 |
| F-037–F-038 | 《琴上星河》6 条避坑清单（× → ✓）与 4 个验收时刻（t=2 / 3 / 8 / 17.9） |
| F-040–F-041 | 方式三：发参考视频 +「帮我复刻这个数字艺术作品」；在原对话框逐次改一个元素并写明保留项 |
| F-044 | 12 月 10 日抽 1 位送 Meoo 包包（取证日 2026-12-16 已过期） |

**官方文档交叉核验要点（2026-12-16 抓取）**：

| 口径 | 官方页面给出什么 | 与源文比对 |
|---|---|---|
| 网页应用入口 | `S2` 确认描述需求 → AI 编程开发 → 预览与测试 → 应用发布 | 印证 F-017 平台路径 |
| 上传参考素材 | `S2`：「（可选）支持上传附件（图片/视频/文件）」；`S3`：Qwen4-Max 支持文本、图片及视频输入 | 印证方式二/方式三输入路径（核验项 7 ✅） |
| 原对话框续改 | `S2`：调整需求、版本回滚、版本对比 | 印证 F-041（核验项 8 ✅） |
| 三个模型名 | `S3` 列出 Kimi K3.1 Pro、Qwen4-Max、Qwen3.8-Max | 印证 F-009/F-042 模型部分（核验项 5 ✅） |
| 「极致模式」 | `S2`、`S3` 检索**未命中** | 源文口径（核验项 6 ⚠️） |
| 提示词里的技术要求（原生 P5JS、固定步长、`?t=` 定位、三层工程） | 官方页面未见承诺 | 提示词要求，不是平台功能（核验项 6、15） |

## 2. 洞察（I 阶段）：5 条四元组（I1–I5）

| 编号 | 洞察 | 现象依据 | 根因（推断） | 影响 | 行动 |
|---|---|---|---|---|---|
| I-1 | 长提示词不是许愿，是把画面写成可验收的规格书 | F-008、F-021–F-028、F-038、F-037 | 失败多来自「只写观感、不写可判定条件」 | 不写验收就无法判断做完没有 | 七段骨架 + 每条要求补验收断言 |
| I-2 | 三档输入 = 三种确定性来源；参考图有「氛围参考 / 底图约束」两种相反用法 | F-020、F-030、F-031、F-033、F-040 | 语言/图/视频分别锁规则/构图/动作 | 不分清两种用法会自相矛盾 | 先填三问选择表，参考图二选一 |
| I-3 | 可复现靠三件套：固定步长 + 固定种子 + 可定位时间点 | F-025、F-035、F-037、F-038 | 帧率可变→轨迹漂移；随机不可重放→无法对比；无时刻锚点→无法截图验收 | 验收退化为「等它跑到大概」 | 动效提示词一律加三句并写入避坑清单 |
| I-4 | 零 UI 与禁止清单是给「AI 爱加功能」打的补丁 | F-022、F-032、F-034 | 模型默认把产物当「应用」做 | 作品被贴心功能污染 | 「最高优先级」+ 逐项枚举 + 禁止以方便操作为理由新增 |
| I-5 | 提示词里的物理参数是创作者语汇，不是平台功能 | F-022–F-025、F-035–F-036；核验 5/6/7/8 | 教程文把平台能力与提示词要求写在同一口气里 | 误把要求当承诺，选型与引用失准 | 四层可信度分层 + 对外改写表 |

完整四元组（含「反常识」行）见知识包 [insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/insights.md)。

## 3. 萃取（E 阶段）

### 3.1 可复用模式「生成艺术提示词契约」

已以通用版入库方法论模式库：[generative-art-prompt-contract.md](../../../patterns/methodology-patterns/ai-collaboration/generative-art-prompt-contract.md)（伴生 TOML 与三处索引登记；`maturity: L1-draft`，`validation_count: 1`）。

六步做法：三问定输入 → 开篇三件事 → 七段骨架 → 锁可复现三件套与参数常量 → 立零 UI 禁令与 ×→✓ 避坑清单 → 写验收断言（按时刻 / 按阶段）。含 7 条反模式、13 项实施检查清单、6 条 V 意见。

### 3.2 原生 Skill `generative-art-prompt-design`

`.agents/skills/generative-art-prompt-design/SKILL.md`（v1.0.0，9 节，约 190 行）；质量门 `check-skill-quality.py --path .agents/skills/generative-art-prompt-design --score --threshold 100` → **100/100**；四处登记（README、02-skills、CHANGELOG v1.135、`.meta/toml/.../SKILL.toml`）已完成。`writes-state: false`，纯文档 SOP，无 scripts。

硬约束：不把源文当实测、不把「极致模式」当官方功能、不把「数字艺术动画 = p5.js 动画」当定义、不把提示词要求当平台承诺、不复制源文图片与未授权参考素材、不引用已过期活动、不把单件作品参数（45×30 点阵等）当通用配置。

### 3.3 12 条构造物（T-001–T-012）

输入选择表 / 开篇三件事模板 / 七段骨架 / 可复现三件套 / 参数化模板 / 验收检查点写法 / 参考图两种用法对照 / 复刻与单变量迭代法 / 术语门槛表 / 四层可信度分层 / 24 项自查清单 / 版权与安全红线（详见知识包 `concepts/` 与 `references/source-ledger.md` §4）。

## 4. 对抗审查（V 阶段）

四视角 9 条意见，全部采纳（详见 `.trae/specs/okf-wiki-ecosystem/miaowu-digital-art-guide-okf-wiki/review.md`）：

1. **提示词字符数口径**（魔鬼代言人 P1）：初稿 5,638 少算了交付说明段 → 改用完整提示词块重新量 5,747 / 合计 11,807，同步回改 6 处文案与 `facts.md`；
2. **窄化定义**（魔鬼代言人 P1）：p5.js 动画定义需标注「源文窄化定义」；
3. **《琴上星河》参考图角色**（魔鬼代言人 P1）：改称「定形参考（未要求像素还原）」；
4. **6 条返工教训逐条可核**（魔鬼代言人 P2）：表格逐条列 × 与 ✓；
5. **八成占比复核**（魔鬼代言人 P2）：11,807/14,613 ≈ 80.8%，保留「约八成」；
6. **术语门槛**（新人 P1）：新增 T-009 术语表；
7. **从哪步开始**（新人 P2）：选档三问 + 五步路线 + 24 项清单；
8. **投入产出与效果证据**（老板 P1）：04 §4 空白清单（成本/成功率/作品链接/授权/知识产权）；
9. **时效**（未来 P2）：`stale_after` 与复核触发条件。

## 5. 质量门

| 门 | 判据 | 结果 |
|---|---|---|
| G1 | 事实无因果词、可追溯、≥20 条 | 44 条（F-001–F-044），逐条挂信源 |
| G2 | 洞察≥3 条且四元组完整 | 5 条 |
| G3 | 模式含触发/步骤/≥3 反模式/检验/迁移 | 1 个（L1-draft）；模式质量门 100/100 |
| G4 | 行动项/变更单一职责、可独立验证 | 知识包 / Skill / 模式 / 报告 / 计数同步 分层落盘 |
| V | 四视角≥5 条意见，采纳≥2 条 | 9 条意见，全部采纳；18 项 P0 核验 14✅4⚠️0❌ |
| 门禁 | bundles index / toctree / utf8 / asset-baseline / 链接门 / 技能质量门 / 登记面 | 见知识包 [log.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/log.md) 门禁表 |

## 6. 未闭合项与边界

| 项 | 状态 | 说明 |
|---|---|---|
| 成片与成功率 | 源文未提供 | 不能回答效果、成本、耗时 |
| 「极致模式」 | ⚠️ 未获官方印证 | 只按源文口径引用 |
| 参考图/视频授权 | ⚠️ 未声明 | 本束不复制图片；提示读者自备授权素材 |
| 第二案例验证 | 待办 | 模式维持 L1-draft，需在第二工具或非艺术类动效任务复测升 L1.5 |
| 并行会话在途改动 | 未纳入 | 仅提交本任务文件，他方在途产物（vibe-video、digital-book、happywan、remix-video 等）保持原样 |

## 7. 产出清单

| 产出 | 路径 |
|---|---|
| OKF 知识包（15 文件） | `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-art-guide/` |
| 原生 Skill | `.agents/skills/generative-art-prompt-design/SKILL.md` + `.meta/toml/.../SKILL.toml` |
| 模式 | `docs/retrospective/patterns/methodology-patterns/ai-collaboration/generative-art-prompt-contract.md` + 伴生 TOML + 三处索引 |
| 复盘报告 | 本文件 + 伴生 TOML + README/index 登记 |
| Spec 三件套 + facts | `.trae/specs/okf-wiki-ecosystem/miaowu-digital-art-guide-okf-wiki/` |
| 计数同步（子模块） | `doc/bundles/index.md`、`jishu/index.md`、`jishu/ai/index.md`、`jishu/ai/ecosystems/index.md`、`miaowu/index.md`、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt` |

## 8. 复核触发条件

- 源文被删改、补充成片链接/源码/成功率（重跑 F-001–F-014、核验 1–4、13、14）；
- Meoo 官方文档新增「极致模式」说明或更新模型清单 / 上传附件能力（核验 5–7）；
- 上游抽奖活动出现新公告（核验 10）；
- 到 `stale_after: 2027-06-03` 前安排一次复核，优先项 1、5、6、10。

## 9. 口径声明

- 源文为**平台方官方公众号发布的教程文**，存在利益相关性；全部 F 编号出自该篇，无第三方独立评测。
- 「极致模式」「小红书刷屏」只作源文口径；「数字艺术动画 = p5.js 动画」按源文窄化定义引用。
- 本报告所有数字为 2026-12-16 现跑快照；未提前复制他方在途产物。
