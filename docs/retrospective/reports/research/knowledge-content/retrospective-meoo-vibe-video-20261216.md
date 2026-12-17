---
type: Report
id: "retro-20261216-meoo-vibe-video-wiki"
title: "秒悟 Meoo 知识短片（Vibe 视频）教程的知识沉淀复盘：三档输入、五段契约与成本单源"
scenario: knowledge
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261216-miaowu-vibe-video-guide
scope: project
status: archived
topic: meoo-vibe-video
source: "事件：对微信公众号「秒悟Meoo」2026-11-17 公开教程文《B站爆火的知识短片，用 Meoo 就能做！（附提示词）》执行「全面学习+洞察」任务；采集 1 篇厂商教程文 + 5 份 Meoo 官方文档 + 1 份同库上游事实源，落盘为 OKF v0.2 知识包（52 条编号事实、18 项 P0 核验 12✅5⚠️1❌、5 条四元组洞察、12 条构造物、6 篇概念教程 + 3 篇 reference + 洞察/模式/日志），并萃取原生 Skill vibe-video-prompt-design。任务：以七概念方法论编排执行 R→I→E→V→C、导出本报告。当前未提交、未推送，待用户授权。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-meoo-vibe-video-20261216.toml"
---

# 秒悟 Meoo 知识短片（Vibe 视频）教程的知识沉淀复盘：三档输入、五段契约与成本单源

## 执行摘要

任务范围：从用户给出的一篇微信公众号教程文（`https://mp.weixin.qq.com/s/xxIj5FZDGpOLGEoI5_V2Cg`，标题《B站爆火的知识短片，用 Meoo 就能做！（附提示词）》，2026-11-17 16:31，账号「秒悟Meoo」）出发，到 OKF v0.2 知识包 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/` 落盘（15 个文件），再到萃取原生 Skill `vibe-video-prompt-design` 并完成四处登记、导出本报告的完整闭环。

本次产出 **52 条编号事实**（页面事实 12 / 源文主张 40）、**18 项 P0 核验（12 ✅ / 5 ⚠️ / 1 ❌）**、**5 条四元组洞察（I1–I5）**、**12 条构造物（T-001–T-012）**、**4 条脱平台迁移实践（M1–M4）**、**1 个可复用模式「分镜契约提示词」**、**1 个原生 Skill（v1.0.0，质量门 100/100）**。

> **核心结论**：这篇教程最容易被复述的是「用一句话让 AI 做条知识短片」，最值得拿走的却是**提示词的结构**——源文 5 段示例提示词共享同一条骨架：角色与目标、规格与交付、视觉与镜头、分镜时间轴、工程与验收；三种「方式」本质是按手头材料准备度选**三档输入**（主题 / 参考 / 素材）；成品被当作「可编辑网页 + 成片」交付，改一帧不必重跑整条。反过来，全文唯一带货币单位的数字（1 分 36 秒 / 64080 积分 / 约 0.66 元/秒）恰是唯一无独立出处的项（核验项 10 ❌），且投稿活动截止 2026-11-30 已过期、示例提示词里还嵌了带 `auth_key` 的 BGM 链接——所以本束 `status: flagged`，并把「不把示例成本当基准、不把提示词要求当平台承诺」写成硬约束。

方法论链路：场景 4 知识沉淀（「全面学习+洞察」+「生成 OKF Wiki 教程」+「萃取可复用 Skill」+「导出报告」），链路 `R → I → E → V → C`，`depth=deep`。

> 本报告所有数字均为 **2026-12-16 现跑快照**。源文事实冻结在采集时点（`stale_after` 2027-05-17）；口径与具体平台解耦。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述。完整台账见知识包 [references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/references/source-ledger.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact` | 12 | F-001–F-012 | 标题、账号「秒悟Meoo」、时间 2026-11-17 16:31（`ct=1794904291`）、URL、体量（15,026 字符 / 54 段 / 9 图）、五部分结构、无作者与无广告标注、4 段提示词块、含 `auth_key` 的 BGM 链接、零成本明细、活动条款、零成片与实测 |
| `author_claim` | 40 | F-013–F-052 | 导语 3 + 入口与模型 2 + 方式一 8 + 方式二 8 + 方式三 6 + 片头片尾 5 + 成本 3 + 活动与事实性缺失 5 |
| **合计** | **52** | F-001–F-052 | 厂商教程口径；平台能力部分经 `S2`–`S6` 交叉印证 |

**信源清单**：`S1` 源文；`S2` 官方文档《网页应用搭建》；`S3`《支持模型介绍》；`S4`《订阅套餐&积分说明》；`S5`《Meoo 素材中心》；`S6`《秒悟更新日志》；`S7` 同库上游 `miaowu-product-guide`。注意：`S2`–`S6` 与 `S1` 同属平台方一手材料，不构成对成本数字与活动条款的独立核验。

关键事实抽样：

| 编号 | 事实 |
|---|---|
| F-014 | 「知识类 Vibe 视频」= 用自然语言驱动 AI 写代码，再把代码动画变成视频 |
| F-016–F-017 | 入口为「网页应用」；模型参考 `Qwen4-max` 或 `Kimi K3.1 Pro`，并称开启「极致模式」 |
| F-022–F-024 | 火箭一级示例：45 秒 / 1920×1080 / 60fps / 6 段分镜 / Three.js 程序化建模 / 画面标注「朱雀三号｜原理示意」 |
| F-028–F-031 | 方式二：参考图 + 文档 + 11 段分镜（38 秒 / 30fps / 1140 帧）；`{{字段名}}` 同名绑定，缺失先问、不显示占位符 |
| F-036–F-038 | 方式三：彩铅风格（暖白纸底 `#F8F4EA` / 约 12 帧每秒手绘节奏）；可先用生图/生视频补图案；也可从素材中心选入素材 |
| F-042–F-043 | 音乐节片头：30 秒 / 目标 60fps / 128 BPM / 8 段分镜；网页内播放/暂停/重播/录制并下载 `meoo-live-30s.webm`（`Canvas.captureStream` + `MediaRecorder`） |
| F-047 | 成本示例：1 分 36 秒短片消耗 64080 积分，约合 0.66 元/秒（全文唯一定量成本） |
| F-048–F-049 | 投稿两步法；截止 2026-11-30 前；有效投稿留言中点赞最高者获定制水杯一个（取证日 2026-12-16 已过期） |
| F-050–F-052 | 活动细则缺失、效果证据缺失、引用素材授权未声明 |

**官方文档交叉核验要点（2026-12-16 抓取）**：

| 口径 | 官方页面给出什么 | 与源文比对 |
|---|---|---|
| 网页应用 | `S2` 确认入口、自然语言生成代码、预览测试、附件上传 | 印证 F-016 |
| 模型 | `S3` 列出 `Qwen4-Max`、`Kimi K3.1 Pro`；`S4` 给出每 1k tokens 扣减（10/30/0.5、13/68/1.3） | 印证 F-017 模型部分；官方写法 `Qwen4-Max`（源文 `Qwen4-max`） |
| 「极致模式」 | `S2`–`S5` 与 `S6` 更新日志检索**未命中** | 源文口径（核验项 7 ⚠️） |
| 「录制成 webm」 | 官方页面未见平台内置录制说明；源文该要求写在提示词里 | 提示词要求（核验项 8 ⚠️） |
| 素材制作 / 素材中心 | `S5` 确认素材制作 Tab、图片/视频/音频生成、素材库引用 | 印证 F-038 |
| 定价与积分 | `S4`：Free/Lite ¥29/Pro ¥59/Max ¥179 月费；月赠积分 2 万/5 万/20 万；积分包单价未公开；媒体按张/秒/字符扣减 | 无法复算 0.66 元/秒（核验项 10 ❌） |

## 2. 洞察（I 阶段）：5 条四元组（I1–I5）

| 编号 | 洞察 | 现象依据 | 根因（推断） | 影响 | 行动 |
|---|---|---|---|---|---|
| I-1 | 提示词是「验收契约」，不是许愿 | F-022–F-024、F-030–F-031、F-042–F-043 | 代码动画的中间态是可运行网页，时长/帧率/字幕/音效/导出均可逐项核对（T-002、T-008） | 一句话许愿不可验收、只能凭感觉返工 | 五段骨架写初稿，凭八项验收单核对；缺哪项补哪项 |
| I-2 | 三种方式 = 三档输入，按材料准备度选档 | F-018–F-039 | 三档对应「脑海画面的清晰度」：探索 / 对齐 / 补素材（T-001） | 主题未定就堆规格返工最贵；只给主题难统一品牌风格 | 先定档（主题/参考/素材），未达预期再升档（M2） |
| I-3 | 交付物从「一条视频」变成「可编辑工程 + 成片」 | F-031、F-043、F-020、F-036 | 视频只是网页的录制结果；工程同交付，改帧不必重跑整条（T-005、T-009） | 只交成片则小改也要重生成并重付积分 | 交付契约固定：成片 + 可编辑网页 + 工程包；验收查「成片无 UI」 |
| I-4 | 成本只能当「示例量级」，不能当基准 | F-010、F-047、F-051；`S4` | 官方只公开套餐月费与积分扣减，未公开积分包单价；按 Pro 套餐反推 ≈ ¥0.79/秒（口径不同） | 当基准会漏算重试、素材扣减与套餐差异 | 用 T-006 写清「时长×每秒积分×单价来源」，最小样片实测 |
| I-5 | 官方能力与源文口径要分层 | F-009、F-016、F-017、F-038、F-049；核验项 7、8、12 | 厂商教程混写平台能力、提示词要求与限时活动三类信息（T-010、T-011） | 混读会把提示词技法当产品功能，或把过期活动当现行福利 | 引用前按 T-010 查三档；活动与外链按 T-011、T-012 检查时效与授权 |

> 现象均回指 F 编号；根因与行动为编者推断（T 编号见台账 §4）。与知识包 [insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/insights.md) 同源。

## 3. 萃取（E 阶段）：12 条构造物、1 个模式、1 个 Skill

### 3.1 构造物（T-001–T-012）

| 编号 | 构造物 | 一句话用法 |
|---|---|---|
| T-001 | 三档输入决策表 | 按手头材料准备度选主题 / 参考 / 素材档 |
| T-002 | 五段式提示词骨架 | 角色与目标 / 规格与交付 / 视觉与镜头 / 分镜时间轴 / 工程与验收 |
| T-003 | 时间轴分镜表 | 时间区间 → 单一动作 → 字幕/标注 → 声音 |
| T-004 | 模板变量绑定规则表 | `{{字段}}` 同名取值 / 缺失先问 / 禁止泄露占位符 / 只换内容不改规格 |
| T-005 | 可编辑网页交付契约 | 网页 + 时间轴 + 逐帧 + 镜头列表 + 编辑面板 + JSON 导入导出 + 成片/工程包 |
| T-006 | 成本估算模板 | 语言 tokens + 图片张数 + 语音字符 + 媒体秒数 + 重试冗余，标单价来源 |
| T-007 | 片头/片尾改造表 | 目标 / 时长规格 / 节奏 BPM / 分镜段数 / 视觉技术 / 交互录制 6 项替换 |
| T-008 | 成片验收清单（八项） | 时长、帧率分辨率、字幕无占位符、静音可懂、音频不截断、CTA 稳定、无裁切乱码黑帧、成片无 UI |
| T-009 | 三档迭代策略 | 先粗剪再细化；局部改不重写；素材补风格 |
| T-010 | 证据分层表 | 官方印证 / 源文单源 / 不可复核 / 编者构造 |
| T-011 | 活动时效检查 | 截止 2026-11-30 已过，不得当现行活动引用 |
| T-012 | 安全与版权红线 | 带 `auth_key` 链接不复用；Logo/BGM/参考视频授权自查 |

### 3.2 可复用模式：「分镜契约提示词」（G3）

- 成熟度 **L1-draft（单案例待验证）**；写入知识包 `patterns.md`。
- 五步：选档（T-001）→ 写五段骨架（T-002）→ 排分镜时间轴（T-003）→ 绑定模板变量（T-004）→ 验收与局部返工（T-008、T-009）。
- 检验标准 6 条；反模式 5 条（一句话许愿、主题未定先堆素材、无时间轴长段落、模板无绑定规则、把提示词要求当平台承诺）；陷阱 6 条（成本单源、规格三件互锁、素材凭证链接、活动过期、成片录进 UI、忽略静音可懂）。
- 迁移：换平台只改「工程与验收」段的工具与导出要求；PPT/视频生成类工具可保留规格、分镜、验收三表；产品营销片用模板绑定；片头用 T-007。

### 3.3 原生 Skill：`vibe-video-prompt-design`（v1.0.0，L1）

- 位置：`.agents/skills/vibe-video-prompt-design/SKILL.md`；TOML 镜像 `.meta/toml/.agents/skills/vibe-video-prompt-design/SKILL.toml`；`writes-state: false`（纯文档 SOP，无 scripts）。
- 六步流程：S1 定形态与规格 → S2 选输入档位 → S3 组装五段分镜契约提示词 → S4 绑定模板变量 → S5 局部迭代 → S6 验收与成本/授权收口。
- 含决策树、检验标准 6 条、反模式 5 条、Gotchas 10 条、错误处理 7 类、安全检查清单 14 项、变更记录。
- 四处登记：`README.md` 完整 Skill 101→102 + 新增一行；`02-skills.md` 101→102 + 新增一行；`CHANGELOG.md` 新增 v1.130；新建 TOML 镜像。
- 去重判定：与 `procedural-explainer-video`（HTML + Edge TTS + ffmpeg 生产链）边界为「提示词契约写法 vs 生产执行流程」；不用于纯实拍剪辑、平台功能评测、上线合规。

## 4. 对抗审查（V 阶段）：18 项 P0 核验与修正

结果：**12 ✅ / 5 ⚠️ / 1 ❌**（完整表见知识包 [references/verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/references/verification.md)）。

### 4.1 分布

| 结论 | 项号 | 要点 |
|---|---|---|
| ✅ 12 项 | 1、2、3、4、5、6、9、12、14、16、17、18 | 可访问（200，15,026 字符/54 段/9 图）；三要素一致；结构与 F 忠实；网页应用入口；模型 `Qwen4-Max`/`Kimi K3.1 Pro`；素材中心；活动条款页面明确（且已过期）；模板绑定规则自洽；厂商自述属性；实测证据缺失；同库边界清晰 |
| ⚠️ 5 项 | 7、8、11、13、15 | 「极致模式」未命中官方文档；「录制成 WebM」未命中官方文档；「B 站爆火」无热度佐证；示例链接含 `auth_key` 且授权未声明；「可编辑网页+工程包」为提示词要求非平台承诺 |
| ❌ 1 项 | 10 | 「64080 积分 / 约 0.66 元/秒」无独立出处，官方定价页未公开积分包单价，无法复算 → `status: flagged` |

### 4.2 审查发现与采纳修正

1. **成本单源必标**：将「0.66 元/秒」从正文断言降级为「源文示例口径，不可当基准」，index 顶部置顶提示，`status: flagged`；
2. **术语分层**：把「极致模式」「录制成 WebM」「可编辑网页 + ZIP 工程包」统一标为源文口径/提示词要求，不写成平台官方功能；
3. **凭证红线**：不复制示例提示词里带 `auth_key` 的完整 BGM 链接，只记录事实位置并写成 T-012 红线；
4. **时效提示**：活动截止 2026-11-30，取证日 2026-12-16，正文与 README/索引均标注「已过期」；
5. **不设 examples/**：源文只有自然语言提示词、无安装/代码/实测，两问可复现性判定均为否，不把示例提示词包装成「实测示例」；
6. **凭证与事实区分**：所有编者归纳（五段骨架、三档表、验收单、改造表）显式标 T 编号与「编者改写，非源文原句」。

## 5. 闭环与交付物（C 阶段）

### 5.1 交付物清单

| 产物 | 路径 | 规模 |
|---|---|---|
| OKF 知识包 | `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/` | 15 文件（index / log / insights / patterns + concepts 7 + references 4），不设 examples |
| 子模块索引同步 | `doc/bundles/index.md`、`jishu/index.md`、`jishu/ai/index.md`、`jishu/ai/ecosystems/index.md`、`miaowu/index.md`、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt` | 与并行会话合并后总数 780 束（jishu 578 / ai 329 / ecosystems 122 / miaowu 16） |
| 原生 Skill | `.agents/skills/vibe-video-prompt-design/SKILL.md` | 9 节，v1.0.0，L1，质量门 100/100 |
| Skill 登记面 | `.agents/skills/README.md`、`.agents/contract/capability-registry/02-skills.md`、`.agents/skills/CHANGELOG.md`（v1.130）、`.meta/toml/.agents/skills/vibe-video-prompt-design/SKILL.toml` | 完整 Skill 101→102 |
| 复盘报告 | `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-vibe-video-20261216.md` + TOML 镜像 + 目录索引/README | 本文件 |

> **提交状态**：用户未要求提交，本轮**未暂存、未提交、未推送**。同组仓库存在并行会话未提交改动（`miaowu-anxun-zhiyan-case/log.md`、`patterns.md`、`jishu/ai/practice/index.md`、`enterprise-ai-efficiency-workshop/` 及主仓报告草稿），未修改、未回退、未纳入本束改动。

### 5.2 门禁复跑

| 门 | 结果 |
|---|---|
| `check-bundles-index.py` | ✅ 9 域 / 65 组 / 780 束，五面一致 |
| `check-toctrees.py` | ✅ 全部 index.md 引用有效，内容文档可达（补齐 `log.md` 与 concepts/references 索引 toctree 后复跑） |
| `check-utf8.py` | ✅ 14080 个文件有效 UTF-8 |
| `check-asset-baseline.py` | ✅ total_bundles=780，规模数字无矛盾，行尾归一自证成立（未提交新增 md 31 个正确排除在 E-05 之外） |
| `check-skill-quality.py --path .agents/skills/vibe-video-prompt-design --score --threshold 100` | ✅ 100/100，退出码 0 |
| `check-skill-registration.py` | ✅ 本技能四面齐平（102=102，TOML/CHANGELOG 在位，count_drift=0、toml_drift=0、changelog_missing=0）；报告 `unregistered_native=1`（`ai-workflow-first-run`）为并行会话产物，不属本束，未改动 |
| `check-links.py`（知识包，子模块 cwd） | ✅ 15 个 md、81 条内联链接（本地引用 75 / 外部 6 未检）、frontmatter 路径全部有效、0 断链 |
| `check-links.py`（主仓本束+技能+报告路径） | ✅ 7 个 md、471 条本地引用全部存在、frontmatter 路径全部有效、0 断链（跳过 1 条散文化 source） |

## 6. 行动项

1. **想动手**：按 A-1 用 T-001 选档 → T-002 五段骨架 → T-003 分镜表，先主题档出一版 30–45 秒粗样，再迭代验收。
2. **要批量复用**：按 T-004 把产品字段写成 `{{字段}}`，换产品只换字段文档，不改规格与分镜。
3. **要预算**：按 T-006 用最小样片实测每秒积分，不用 0.66 元/秒直接乘时长。
4. **要对外引用**：按 T-010 标清「官方印证 / 源文单源 / 示例口径」，并标注活动已过期的 2026-11-30。
5. **要二次核验**：等 Meoo 官方公开积分包单价或新增「极致模式 / 录制」说明，按 verification 触发条件复跑项 7、8、10。
6. **要沉淀**：模式「分镜契约提示词」现有 `validation_count: 1`；在第二个场景实跑成功后再考虑升 L2 或入方法论模式库。

## 7. 产物索引

- 知识包总索引：[miaowu-vibe-video-guide/index.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/index.md)
- 事实台账：[references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/references/source-ledger.md)
- 核验记录：[references/verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/references/verification.md)
- 知识地图：[references/knowledge-map.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/references/knowledge-map.md)
- 洞察与模式：[insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/insights.md) · [patterns.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-guide/patterns.md)
- 原生 Skill：[vibe-video-prompt-design/SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/vibe-video-prompt-design/SKILL.md)
