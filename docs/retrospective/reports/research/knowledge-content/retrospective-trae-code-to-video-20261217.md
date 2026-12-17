---
type: Report
id: "retro-20261217-trae-code-to-video-wiki"
title: "TRAE《CodeToVideo：如何用 TRAE 生成视频》的知识沉淀复盘：代码渲染 vs 视频模型、时间分段提示词与三线交付"
scenario: knowledge
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261217-trae-code-to-video
scope: project
status: archived
topic: trae-code-to-video
date: "2026-12-17"
source: "事件：对微信公众号「TRAE.ai」2026-12-16 20:09 原创教程文《CodeToVideo：如何用 TRAE 生成视频》执行「全面学习+洞察」任务；采集 1 篇官方教程文 + 8 个技术与产品旁证页面 + 4 个案例媒体旁证 + 1 个社区帖标题级旁证，落盘为 OKF v0.2 知识包（59 条编号事实、25 项 P0 核验 17✅8⚠️0❌、5 条四元组洞察、12 条构造物、7 篇概念教程 + 3 篇 reference + 洞察/模式/日志），并萃取原生 Skill code-to-video-route-gate。任务：以七概念方法论编排执行 R→I→E→V→C、导出本报告。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-trae-code-to-video-20261217.toml"
---

# TRAE《CodeToVideo：如何用 TRAE 生成视频》的知识沉淀复盘：代码渲染 vs 视频模型、时间分段提示词与三线交付

## 执行摘要

任务范围：从用户给出的一篇微信公众号公开教程文（`https://mp.weixin.qq.com/s/LUE5TQIuFsCcK47OzEPd8g`，标题《CodeToVideo：如何用 TRAE 生成视频》，微信公众号「TRAE.ai」，2026-12-16 20:09，`ct=1797422940`）出发，到 OKF v0.2 知识包 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/`（16 个文件）落盘，到萃取原生 Skill `code-to-video-route-gate` 并完成四处登记，再到导出本报告的完整闭环。

本次产出 **59 条编号事实**（页面事实 14 / 作者主张 45）、**25 项 P0 核验（17 ✅ / 8 ⚠️ / 0 ❌）**、**5 条四元组洞察（I1–I5）**、**12 条构造物（T-001–T-012）**、**4 条脱平台迁移实践（M1–M4）**、**1 个可复用模式「代码渲染视频路线」（L1-draft）**、**1 个原生 Skill（v1.0.0，质量门 100/100）**。

> **核心结论**：这篇 TRAE 官方教程最值得带走的不是「又一个 AI 视频工具」，而是三件被放在细节里的方法——① **代码渲染 vs 视频模型的分界是「改哪个对象、哪个参数说得清」**：雨夜火车进站晚一秒，视频模型可改但细节保留取决于工具能力（F-025），代码方案只需把列车运动曲线后移 1 秒并重渲染受影响片段，倒影随列车延后，不必重新定义雨势/站台/机位（F-026–F-027）；视频模型强在快速探索，代码渲染强在精确控制与复用（F-024）。② **可验收的提示词是「时间分段 + 分层控制 + 禁止项 + 交付规格」**：30 秒拆 0–4 / 4–9 / 9–14 / 14–23 / 23–27 / 27–30 六段，光标/镜头/高亮/片外字幕分别控制，写明不提前高亮答案、不加语音打分/自由对话/发音评测，交付 1920×1080 30 fps MP4 + 可编辑源工程，竖屏按内容重新取景不许裁切（F-037–F-039；T-005–T-007）。③ **一素材多平台按目标拆版本，插件路线用授权与积分换门槛**：同一份口播剪成小红书 30 秒体验 / 抖音 15 秒答题 / 视频号 40 秒讲解，各自命名与独立轨道（F-043–F-047）；漫剧插件首次平台授权、生成前告知积分、超阈值先确认（F-050–F-051）。反过来，**剪映/漫剧插件的上架与功能清单仅有源文 + 社区帖标题级旁证（核验项 18–20 ⚠️），示例页面抓取超时、成片无公开链接、27 张图未 OCR（核验项 21 ⚠️），热度数字单源（核验项 23 ⚠️）**——所以本束 `status: draft`。

> **为什么必须区分「技术概念/案例有旁证」与「插件功能/示例成片是单源」？** Manim 与 3Blue1Brown（S2/S3）、Remotion（S4/S5）、HyperFrames（S6）、Seedance 2.5（S7）、Simon Willison 鹈鹕测试（S8）、TRAE 插件市场机制（S9）与 4 个案例作品（S11–S14）均有第三方或上游页面可回查（核验项 4–17 ✅）；但源文是 TRAE 官方公众号发布并引导报名第五期官方训练营（F-002、F-014、F-059），存在厂商推广的利益相关性，「剪映」「漫剧创作工具」两个插件的能力、授权与积分规则只有源文单方叙述（核验项 18–20 ⚠️），文中提示词产出的成片也没有可独立访问的证据（核验项 21 ⚠️）。混为一谈就会把官方教程口径当实机验证、把示例节奏当行业标准。

方法论链路：场景 4 知识沉淀（「全面学习+洞察」+「生成 OKF Wiki 教程」+「萃取可复用 Skill」+「导出报告」），链路 `R → I → E → V → C`，`depth=standard`。

> 本报告所有数字均为 **2026-12-17 现跑快照**。源文事实冻结在采集时点（`stale_after` 2027-03-16）；旁证与页面仅代表当日快照。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述。完整台账见知识包 [references/article-source.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/references/article-source.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact` | 14 | F-001–F-014 | 标题《CodeToVideo：如何用 TRAE 生成视频》；公众号「TRAE.ai」（`js_name` 与 JS `nickname`；`user_name=gh_f5ae7e78ca23`、`biz=MzkxMTY4NTAyNQ==`），`meta author=TRAE`，正文署名「小菠，TRAE 用户运营」；发布时间 2026-12-16 20:09（`ct=1797422940`）；`copyright_stat=1` 原创；`msg_source_url` 为空；URL；体量 7,187 字符 / 130 非空段落 / 27 张内容区图 / 3 张表格；结构（导语 → 是什么 → 对比 → 六类 → TRAE 三种方式 → 五条技巧 → 训练营）；4 个案例；工具名词；示例链接 `https://37px2w0bnh6pi1ewp5k.traesite.bytedance.net/`；4 段提示词；鹈鹕测试题；技巧小节；训练营小节与结语 |
| `author_claim` | 45 | F-015–F-059 | 定义与对比（F-015–F-027，13 条）+ 六类视频（F-028–F-033，6 条）+ 方式一（F-034–F-041，8 条）+ 方式二剪映插件（F-042–F-048，7 条）+ 方式三漫剧插件（F-049–F-052，4 条）+ 五条技巧（F-053–F-057，5 条）+ 第五期训练营（F-058–F-059，2 条） |
| **合计** | **59** | F-001–F-059 | 源文为唯一主源；技术概念与 4 个案例作品获 S2–S8、S11–S15 旁证；插件功能清单与示例成片仍为源文单源/未采集 |

**信源清单**：`S1` 源文（微信公众号「TRAE.ai」，2026-12-16 20:09，HTTP 200 抓取完整）；`S2` 3Blue1Brown FAQ（自述几乎所有动画用自研开源 Python 库 Manim）；`S3` Manim About 文档；`S4` Remotion: The fundamentals；`S5` Remotion: Agent Skills；`S6` HyperFrames Wiki（对照 `github.com/heygen-com/hyperframes`，Apache-2.0）；`S7` Seedance 2.5 字节官方页（30 秒、可两次延长、参考控制与编辑）；`S8` Simon Willison `pelican-riding-a-bicycle` 标签页（164 篇相关文章）；`S9` TRAE 插件市场文档；`S10` TRAE 更新日志（本次快照未见剪映/漫剧条目）；`S11` 腾讯新闻《从 Vibe Coding 到 Vibe 知识》（电子智人《信息论·惊奇之学》；抖音科技创作者）；`S12` 腾讯新闻等多家报道（数字生命卡兹克圆明园：24 小时、300+ 份资料、约 30 亿 Token、92.5 秒 / 2220 帧 / 4K、代码搭三维世界）；`S13` 网易等多家报道（冯骥《差一点》：GPT-6.3 Astra Ultra 档位 53 分钟、未调用外部文生视频 API、AI 写代码操控 Blender、合成原创音乐、无对白旁白）；`S14` open-design.ai 等收录（twoclipping 14 秒单形状 UI 变形，120 BPM、7 小节）；`S15` Three.js ShaderMaterial 文档；`S16` TRAE 官方中文社区热门帖（标题提及新上架两个插件，标题级弱旁证）。**独立性声明**：`S1`/`S9`/`S10`/`S16` 同属 TRAE 官方/社区口径；`S2`–`S8`、`S11`–`S15` 为第三方或上游项目页面，只用于核验单项技术事实与案例存在性，`S11`–`S13` 为媒体报道、未对作品原片逐帧复核。**不设 `examples/`**：源文只有自然语言提示词与测试题，无可运行代码/命令/配置，且执行需 TRAE 账号与剪映/漫剧插件授权（判定见 [references/knowledge-map.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/references/knowledge-map.md) §4）。

**P0 核验**（完整表见 [references/verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/references/verification.md)）：**17 ✅ / 8 ⚠️ / 0 ❌ = 25 项**
- ✅（1–17）：页面元数据三要素一致、账号与署名一致、发布时间与原创标记、3Blue1Brown 用 Manim、Manim 定位、Remotion 框架、HyperFrames 开源 HTML 视频框架、Seedance 2.5、Simon Willison 鹈鹕测试、Remotion Agent Skills、Three.js ShaderMaterial、TRAE 插件市场机制、电子智人作品、twoclipping 作品、圆明园复原作品、冯骥《差一点》、训练营日期星期自洽；
- ⚠️（18–25）：TRAE 插件市场「剪映」「漫剧创作工具」上架（官方文档未见条目、仅社区帖标题）、剪映插件功能清单、漫剧插件四场景与授权积分、示例页面可达与示例成片可核验（页面抓取超时 WinError 10060；正文无成片链接；27 图未 OCR）、圆明园「Blender 搭建」细节（媒体报道为代码搭三维世界，未提 Blender）、「抖音点赞百万」等热度数字、训练营报名路径/平台/课程内容、Three.js Shaders 名称唯一性（社区多套近名技能）。

**未采集 / 失败项（not-collected）**：示例页面 `https://37px2w0bnh6pi1ewp5k.traesite.bytedance.net/` 连接超时（WinError 10060）；27 张内容区图片未 OCR；示例提示词成片与可编辑工程未获取；训练营报名问卷与公众号菜单未访问；剪映/漫剧插件实际客户端与授权/积分流程未实机走查。

> **成效与成本数字检查**：源文**没有**提效倍数、成本、工时或转化数据；文中数字集中在示例规格（30 秒 / 1920×1080 / 30 fps / 停 1.5–3 秒 / 8 款预设）与训练营时间（12.23/12.24），不构成成效营销污染。

---

## 2. 洞察（I 阶段）：5 条四元组（I1–I5）

> 理论根因在知识包 [insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/insights.md)，这里给压缩版（现象 → 机制 → 影响 → 建议）。

| # | 现象 | 机制根因（假设） | 影响 | 建议 |
|:--:|---|---|---|---|
| I1 | 雨夜火车晚 1 秒：视频模型改后细节保留取决于工具能力（F-025）；代码方案只移列车运动曲线 1 秒、倒影随列车延后、不必重定义雨势/站台/机位（F-026–F-027） | 代码把画面拆成可命名对象 + 可编辑参数（时间曲线/图层/规则），修改是局部变量变更；视频模型把提示词映射到整体画面，缺稳定对象级编辑接口（F-023–F-025） | 反复迭代/换数据/多版的返工成本由局部修改能力决定；一次定稿的探索型无需承担代码工程成本 | 按「改动频率 × 复刻度 × 确定性」选路线：精确复用 → 代码渲染；快速探索/真实质感 → 视频模型（T-004） |
| I2 | 30 秒拆 6 段、四层分别控制、禁止项与交付规格写全（F-037–F-039）；二次修改只改第二题并给停 3 秒再点（F-040） | 生成视频的验收难点是「第几秒看到什么、不许出现什么」难用感觉词表达；时间分段 + 分层 + 禁止项把主观描述转成可逐条检查的契约（T-005、T-006） | 提示词可验收与否决定改一轮还是改五轮，也决定能否直连交付规格（T-007） | 写提示词先填六件套；二次修改只动一个对象并给秒数（T-006） |
| I3 | 提示词要求访问真实页面采集真实界面、不用视频模型重画 UI（F-037）；给三张截图+录屏并写眼睛该看哪、停多久（F-055）；Shader 只作用于插画（F-056） | 产品演示的核心信息是「界面长什么样 + 操作后怎么回应」（F-030）；重画 UI 破坏可信度，阅读节奏不足则信息传不到 | 假 UI 降低信任；停留不足让观众跟不上；特效铺满抢走可读性 | 素材优先真实；写「看哪里 + 停多久」；特效局部化（T-006、T-011） |
| I4 | 同一口播+录屏拆三版：小红书 30 秒体验 / 抖音 15 秒答题 / 视频号 40 秒讲解，各自命名与独立轨道（F-043–F-047） | 平台观众行为与时长容忍不同，一条片裁短会同时丢钩子与完整讲解；可编辑草稿与独立轨道让改一版不牵动其他版（F-045） | 一条片到处裁往往哪边都不合适；保留可编辑资产降低改字幕/改配音/换平台版本成本 | 先定每版「平台目标」，再写版本对照表与交付轨道清单（T-008、T-009） |
| I5 | 剪映首次引导安装应用（F-046）；漫剧首次平台授权、生成前告知积分、超阈值先确认（F-050–F-051）；两插件功能本次未获独立验证（核验项 18–20 ⚠️） | 插件把能力封装在宿主与外部应用/平台间——降门槛靠安装+授权+客户端衔接，代价是授权、积分、平台账号 | 不确认授权/积分可能在生成中途被拦截或超预算；把单源功能当现状引用会在版本变化时失真 | 先确认安装/授权、积分阈值与预估消耗、可编辑草稿；功能标「源文单源，以客户端为准」（T-009、T-010） |

---

## 3. 萃取（E 阶段）

### 3.1 知识包构造物（T-001–T-012）

| 编号 | 构造物 | 落点 |
|---|---|---|
| T-001 | 五段结构速查表（是什么→对比→六类→三种方式→技巧） | concepts/00-overview |
| T-002 | 代码生成视频 vs 视频模型对照表 | concepts/01-what-is-code-to-video |
| T-004 | 四种路线决策卡（代码渲染/视频模型/剪映插件/漫剧插件） | concepts/01-what-is-code-to-video |
| T-003 | 六类视频类型 × 用途 × 案例 × 复用要点表 | concepts/02-six-video-types |
| T-005 | 30 秒产品介绍视频六段时间轴模板 | concepts/03-prompt-code-video |
| T-006 | 提示词六件套骨架（目标一句话/真实素材/品牌保真/分层控制/时间轴/禁止项+交付规格） | concepts/03-prompt-code-video |
| T-007 | 交付规格与可编辑性检查表 | concepts/03-prompt-code-video |
| T-008 | 三平台竖屏口播版本对照表（小红书 30 秒 / 抖音 15 秒 / 视频号 40 秒） | concepts/04-plugins-jianying-and-comic-drama |
| T-009 | 剪映插件能力与交付轨道清单 | concepts/04-plugins-jianying-and-comic-drama |
| T-010 | 漫剧创作工具四场景与授权/积分卡 | concepts/04-plugins-jianying-and-comic-drama |
| T-011 | 模型初筛两件套（公开样片三看点 + 鹈鹕骑车 SVG 测试题） | concepts/05-five-tips-and-skill-stack |
| T-012 | 五条提效技巧 + 三 Skill 选配表（Remotion Best Practices / HyperFrames / Three.js Shaders） | concepts/05-five-tips-and-skill-stack |

### 3.2 模式：「代码渲染视频路线」（L1-draft）

成熟度 L1-draft（单案例待验证）：`validation_count: 1`；源文提供六步方法、五条技巧与多平台交付（核验项 18–21 ⚠️），但插件功能单源、示例提示词未实跑、无成效数据，尚未在第二个独立团队/产品上验证。

六步做法：① 三问定路线（精确/复用？有口播+录屏？要故事短剧？）→ ② 选渲染栈（Remotion / HTML-CSS-JS / HyperFrames / Manim / Blender）并备真实页面、三张截图（入口→操作→反馈）与录屏 → ③ 填提示词六件套（目标一句话/真实素材/品牌保真/分层控制/时间轴/禁止项+交付规格）→ ④ 模型初筛（公开样片三件事 + 鹈鹕骑车 SVG 5 秒循环测试三问）→ ⑤ 生成与单点迭代（一次只改一幕/区域、给秒数、写禁止项；界面动效 HTML/CSS/SVG 优先、Shader 只做局部）→ ⑥ 多平台按目标拆版本（独立命名/独立轨道/竖屏重新取景）+ 插件路线先确认授权与积分阈值。

- 五条反模式：没判路线就开做 / 提示词只写形容词 / 让模型重画真实 UI / 特效铺满全片 / 一条片到处裁；
- 八条陷阱：把官方教程当效果证明、把插件功能清单当现状事实、忽略授权与积分、竖屏直接裁切、光标/字幕/镜头打架、点击前暗示答案、鹈鹕测试过了就放心、把 30 秒/1.5 秒当标准。

完整模式见知识包 [patterns.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/patterns.md)。

### 3.3 原生 Skill：`code-to-video-route-gate`（v1.0.0，质量门 100/100）

- 落点：[SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/code-to-video-route-gate/SKILL.md)；六步流程 + 决策树 + 7 条检验标准 + 5 反模式 + 8 条 Gotchas + 8 类错误处理 + 15 项安全检查 + 信号分级（T0/T1/T2）；
- 四处登记：`.agents/skills/README.md` 完整Skill 114→115、`.agents/contract/capability-registry/02-skills.md` 完整Skill 114→115、`.agents/skills/CHANGELOG.md` v1.143、`.meta/toml/.agents/skills/code-to-video-route-gate/SKILL.toml`；
- 验收：`check-skill-quality.py --path .agents/skills/code-to-video-route-gate --score --threshold 100` → **100/100**；`check-skill-registration.py --json` → exit 0（零漂移）；
- 纯文档 SOP（无 scripts/），`writes-state: false`，未建用户级目录联接（本轮只交付主权区 Skill）。
- 去重判定：与 `procedural-explainer-video` / `procedural-video-delivery-gate`（生产与交付门禁）、`vibe-video-prompt-design`（知识短片分镜）、`remix-video-prompt-design`（IP 二创参考绑定）、`hyperframes`（HTML 视频框架执行）边界分明——本技能只管「做视频前的路线判定与时间分段提示词契约」。

---

## 4. 对抗审查（V 阶段）

| # | 视角 | 攻击（质疑） | 裁决与落盘动作 |
|:--:|---|---|---|
| 1 | 魔鬼代言人 | 「TRAE 官方公众号教程、文末引导报名训练营，会不会把示例效果当实证？」 | **采纳**：`status: draft`；核验项 21 ⚠️；index/report/Skill 声明厂商推广利益相关性；不引用「生成效果」作背书 |
| 2 | 新人 | 「六步流程没实跑，检验标准能验收吗？」 | **采纳**：7 条检验标准均写成可判定句；Skill 增补「不适用与转交」表与错误处理表；要求先用自己产品试一个镜头（F-054） |
| 3 | 老板 | 「能不能对外说代码生成必然更省时省钱？」 | **采纳**：明确源文无提效/成本/工时数字；Skill 硬约束与 Gotcha #8 禁止承诺「必然更省时」；示例规格不写成行业标准 |
| 4 | 未来 | 「插件列表与训练营一周就过期，会不会误导？」 | **采纳**：`stale_after: 2027-03-16`；log 约定 F-060/T-013 续号；复核优先项 18–21、24；训练营活动后转历史信息 |
| 5 | 魔鬼代言人 | 「官方文章说剪映/漫剧插件已上线，标 ⚠️ 会不会过度保守？」 | **部分采纳**：维持 ⚠️（官方文档快照未见条目、更新日志未见、仅社区帖标题旁证 S16）；Skill 写「以客户端插件市场与详情页为准」 |
| 6 | 新人 | 「鹈鹕测试题与源文提示词能直接照抄当标准吗？」 | **采纳**：原题照录注明示例；Gotcha #8 与检查清单要求按内容/平台重定秒数、初筛后用真实产品页加试 |

**采纳 5 条 + 部分采纳 1 条**；修订落在 `references/verification.md`、`references/article-source.md`、`concepts/06-evidence-and-boundaries.md`、`patterns.md`、`SKILL.md` 硬约束与 Gotchas。

---

## 5. 质量门

| 门 | 命令 / 检查 | 结果 |
|---|---|---|
| G1 事实无因果词 | F-001–F-059（14 页面事实 + 45 作者主张）、T-001–T-012 编号连续 | ✅ 通过 |
| G2 洞察四元组完整 | I1–I5 每条含现象/根因/影响/建议 | ✅ 通过 |
| G3 模式可迁移 | 六步 + 7 条检验标准 + 5 反模式 + 8 陷阱 + 迁移验证 | ✅ 通过 |
| G4 行动项原子化 | 知识包 / Skill / 报告按层落盘，独立可验证 | ✅ 通过 |
| 束索引对账 | `scripts/check-bundles-index.py` | ✅ 9 域 / 65 组 / **792 束**，五面一致 |
| toctree 可达 | `scripts/check-toctrees.py doc/bundles/jishu/ai/ecosystems/trae` | ✅ 21 束 / 274 个 md，无警告 |
| UTF-8 | `scripts/check-utf8.py doc/bundles/jishu/ai/ecosystems/trae` | ✅ 274 个文件有效 UTF-8 |
| 规模基线 | `scripts/check-asset-baseline.py` | 提交子模块后复跑（见 §7 注） |
| Skill 质量门 | `check-skill-quality.py --path .agents/skills/code-to-video-route-gate --score --threshold 100` | ✅ **100/100** |
| Skill 登记面 | `check-skill-registration.py --json` | ✅ exit 0（零漂移；最新 v1.143） |
| 链接门 | `check-links.py --path .agents/skills/code-to-video-route-gate` + 子模块内 `check-links.py --path doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video --check-frontmatter-paths` + 报告校验 | ✅ 0 断链（子模块 16 文件 / 本地 97 引用 / frontmatter 16 文件均通过；Skill 1 文件通过） |

---

## 6. 未闭合项与边界

1. **厂商官方教程单源**（F-002、F-014、F-059）：`S1` 为 TRAE 官方公众号发布并引导报名第五期训练营；「剪映」「漫剧创作工具」插件上架仅 `S16` 社区帖标题级旁证、官方文档/更新日志未见条目（核验项 18 ⚠️）。
2. **插件功能清单单源**（核验项 19–20 ⚠️）：剪映插件多轨道/口播智能粗剪/8 款预设/对话式同屏修改/原生草稿衔接/Seedance 2.5；漫剧插件四场景、平台授权、积分确认——均未实机走查。
3. **示例未实跑**（核验项 21 ⚠️）：示例页面抓取超时（WinError 10060）；正文未提供成片链接/工程；27 张图未 OCR。
4. **细节与热度**（核验项 22–23 ⚠️）：圆明园「用 Blender 搭建」细节媒体未提；「抖音点赞百万」等热度数字源文单源、无截点。
5. **活动与命名时效**（核验项 24–25 ⚠️）：训练营报名路径/平台/课程内容单源；Three.js Shaders 社区多套近名技能，非唯一官方命名。
6. **模式为 L1-draft**：无第二个独立团队/产品验证；`stale_after: 2027-03-16`。
7. **并行会话在途改动**：工作区若存在其他会话改动，保持原样、不纳入本次提交。

---

## 7. 产出清单

| 类型 | 路径 | 说明 |
|---|---|---|
| OKF 知识包 | [trae-code-to-video/index.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/trae/trae-code-to-video/index.md) | 16 文件：index、log、insights、patterns、concepts×8（含 index）、references×4（含 index）；`status: draft` |
| 束索引更新 | `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/trae/index.md` + `ecosystems/index.md` + `jishu/ai/index.md` + `jishu/index.md` + `doc/bundles/index.md` + `README.md` + `doc/index.md` + `doc/bundles-knowledge-system.md` + `doc/_search/okf-userdict.txt` | 791→792 束；jishu 589→590；ai 340→341；ecosystems 132→133；trae 20→21（知识包 19→20、内容文档 182→192、md 258→274）；词典新增「CodeToVideo / 代码生成视频 / 鹈鹕骑车 / 剪映插件 / 漫剧创作工具 / 时间分段契约」等 12 词 |
| 原生 Skill | [SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/code-to-video-route-gate/SKILL.md) | 四处登记 + TOML 镜像；质量门 100/100 |
| 复盘报告 | 本文件 + [TOML 镜像](https://github.com/xinetzone/SpecWeave/blob/main/.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-trae-code-to-video-20261217.toml) + `docs/retrospective/reports/research/knowledge-content/` 的 README/index 登记 | — |
| Spec | `.trae/specs/okf-wiki-ecosystem/trae-code-to-video-okf-wiki/` | spec.md / facts.md / tasks.md / review.md |

> 注：`check-asset-baseline.py` 以 HEAD 为基线；子模块提交后复跑并记录于 spec 与 log。

---

## 8. 复核触发条件

- TRAE 官方插件市场/文档新增或下架「剪映」「漫剧创作工具」→ 重评核验项 18–20、24；
- 示例页面可访问、成片/工程公开或插件实机走查完成 → 重评核验项 21；
- 出现圆明园案例 Blender 细节独立来源 → 重评核验项 22；
- 出现案例热度/播放量的可核验截点 → 重评核验项 23；
- Remotion / HyperFrames / Three.js 的 Skill 名称或安装方式变更 → 重评核验项 10、25；
- 时间门槛：`stale_after: 2027-03-16`；训练营两讲（2026-12-23/24）结束后相关字段转历史活动信息。

---

## 9. 口径声明

- 源文为**公开微信公众号教程文章**（`mp.weixin.qq.com` 公开页，无访问控制参数；`copyright_stat=1` 原创；文末引导报名官方训练营）；本报告不复制全文，只做摘要、编号事实与自己的表述。
- `S1` 为 TRAE 官方公众号发布，存在厂商推广利益相关性；`S2`–`S8`、`S11`–`S15` 为第三方/上游项目页面或媒体报道，仅用于核验技术概念与案例存在性；`S9`/`S10` 为 TRAE 官方文档，`S16` 为社区标题级弱旁证——**均不构成对插件功能与示例成片效果的独立验证**。
- 引用「剪映插件 / 漫剧插件」功能时，须同时注明「源文单源，以客户端插件市场为准」；引用「抖音点赞百万」等热度表述时须注明「源文单源、未独立核验」；禁止把示例规格（30 秒、停 1.5/2/3 秒、8 款预设）写成行业标准或平台硬性要求。
- 本报告不构成采购/合规/投资建议；所有数字与门禁结果为 **2026-12-17 现跑快照**。
