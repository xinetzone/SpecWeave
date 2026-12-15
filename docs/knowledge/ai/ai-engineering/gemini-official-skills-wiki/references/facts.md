---
id: "gemini-official-skills-wiki-facts"
type: Reference
title: "编号事实清单：F-001～F-060（页面事实／作者主张／官方核验三组分账）"
category: "ai"
tags: ["Gemini Skills", "Agent Skills", "facts", "OKF"]
date: "2026-12-15"
last_verified: "2026-12-15"
stale_after: "2027-03-15"
status: "draft"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（方法论编排 R→I→E→V→C）"
source: "https://mp.weixin.qq.com/s/lgyLHCQGDoi7LBrKgprSNQ | https://github.com/google-gemini/demolab | https://github.com/google-gemini/gemini-skills | https://github.com/GoogleChrome/modern-web-guidance"
summary: "60 条编号事实：A 组 29 条页面事实（公众号文章写了什么）、B 组 7 条作者主张（作者自测的数字与判断，未独立复现）、C 组 24 条外部核验事实（三个官方仓库的 README、SKILL.md 与 GitHub API 读数）。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/gemini-official-skills-wiki/references/facts.toml"
---

# 编号事实清单

> 本清单只记录「信源里写了什么 / 官方仓库实测是什么」，不写「为什么」。机制推断放在 [知识地图](knowledge-map.md)，核验结论放在 [P0 核验报告](verification.md)。
>
> 三类严格分账：**A 组 `page_fact`** 只描述 S01 页面文本；**B 组 `author_claim`** 只描述作者自述的测试观察与价值判断（无法独立复现）；**C 组 `external_fact`** 只描述官方仓库、官方 README、SKILL.md 与 GitHub API 读数（采集时点 2026-12-15）。

## A 组 · 页面事实（page_fact，F-001～F-029）

| 编号 | 事实 | 信源 |
|---|---|---|
| F-001 | 页面标题《官方点名，Gemini 的 4 个神级 Skill。》，账号「沉默王二」，标注「原创」，页面显示发布时间 2026 年 12 月 8 日 15:12、属地 河南 | S01 |
| F-002 | 文章称作者已把 Gemini 4 Neon 和 Antigravity 作为主力模型与主力 Agent，并写「在用不上之一的情况下，这绝对就是目前的最优解」（原文如此，疑为笔误） | S01 |
| F-003 | 文章点名 4 个 Skill 并各给一句定位：gemini-frontend-design（页面审美、版式、配色、配图、动效）、deep-research（并行子 Agent 查资料，写带出处的报告）、modern-web-guidance（浏览器原生新特性的写法和兼容数据）、gemini-api-dev（调用 Gemini API 时用对模型和 SDK） | S01 |
| F-004 | 文章称这 4 个 Skill 也可应用到 Claude Code、Codex、Qoder 或 Pi Agent 上 | S01 |
| F-005 | 文章引用一段英文说明「Nano Banana 2: Used by the generative image tool when the agent produces a UI mockup, generates images to populate a web page or application, creates system or architecture diagrams, or performs other generative image tasks」，并据此称 gemini-frontend-design 会在必要时调用 Nano Banana 生图 | S01 |
| F-006 | 文章称 gemini-frontend-design 出自 Google Gemini 团队开源的 `google-gemini/demolab`，「目前已有 5113 个 Star」、Apache 2.0，用于纠正 Gemini 4 写前端的固定审美习惯 | S01 |
| F-007 | 文章称官方在 Gemini 4 上做过用户盲测：装上 Skill 后对比不装偏好率 67%，对比市面流行的第三方前端设计 Skill 偏好率 75% | S01 |
| F-008 | 文章称盲测的三组对比只用 HTML、CSS、JavaScript 且提示词不提 Skill 名；没装 Skill 的三个页面几乎是同一套 AI 模板（暗褐色背景、标题上方胶囊标签、左右五五分栏、简笔画矢量图、三个胶囊按钮、四列数据条） | S01 |
| F-009 | 文章称装上 gemini-frontend-design 后，人文单页首屏铺满蓝调龙门石窟夜景、左下角「洛阳」大字与直角按钮、去掉顶部胶囊标签与底部数据条；并称自动生成了 8 张配图（龙门石窟夜景、白马寺、洛邑古城、应天门、牛肉汤、不翻汤、水席） | S01 |
| F-010 | 文章称装 Skill 后最后一步是强制整页视觉验收：只要环境有浏览器截图工具，就必须起本地服务，截首屏、向下滚动区域与 390×844 手机端页面检查 | S01 |
| F-011 | 文章给出安装命令 `npx skills add google-gemini/demolab --skill gemini-frontend-design`，以及 Antigravity 的 `agy plugin install https://github.com/google-gemini/demolab` | S01 |
| F-012 | 文章称 deep-research 同样出自 demolab，整个 `SKILL.md` 只有 21 行、正文只有 5 条规则；称官方 README 盲测「超过 90% 的评审更喜欢装了这个 Skill 写出来的调研报告」 | S01 |
| F-013 | 文章称自己让两组调研「Google Gemini（应用、CLI 与 AI Studio）和 Antigravity 的区别」，要求覆盖产品定位、权限机制、上下文窗口并附原文出处；装了 Skill 后同时启动 3 个 `research` Sub-agent 分头查 | S01 |
| F-014 | 文章称装 Skill 的报告收集了 61 条官方一手链接（没装为 46 条），并发现一处文档矛盾：Antigravity 文档给 Gemini 4 Neon 标 512K 上下文窗口，API 文档标 1M | S01 |
| F-015 | 文章称 5 条规则里最喜欢「止损」：主 Agent 收到哪个 Sub-agent 的结果就先读哪个；如果大部分已交、只剩一个卡在加载慢的网页上，就直接取消它；并称实测中它真的停掉了一个卡住的 Sub-agent | S01 |
| F-016 | 文章提醒别把这个 Skill 与 Gemini API 云端托管的 `deep-research-preview-04-2026` 混淆：Skill 在本地 Agent 里跑，要求宿主支持并发运行 Sub-agent；Antigravity、Claude Code、Codex 都支持，不支持会退回单线程 | S01 |
| F-017 | 文章称 modern-web-guidance 是 4 个 Skill 里 Star 数最高的（29593 Star），由 Google Chrome、Microsoft Edge、Mozilla Firefox 和 MDN 团队一起维护 | S01 |
| F-018 | 文章称大模型训练语料有大量老旧前端代码，写弹窗、浮层容易引入第三方库或用 `div` 拼假弹窗；浏览器早已原生支持 `<dialog>`、Popover API、Anchor Positioning；并称让两组在静态页面各加三个交互（景点详情弹窗、窄屏导航抽屉、美食信息浮层）且不许用第三方库 | S01 |
| F-019 | 文章称没装的那组被官方 `legacy-scan` 扫出 1 处过时写法（点击弹窗外部关闭时未先检测浏览器是否支持原生 `closedBy` 属性）；装了的那组写代码前自动查了 7 次官方指南，38 项检测规则全部通过 | S01 |
| F-020 | 文章称 modern-web-guidance 收录 280 项 Web 平台特性和 210 份开发指南，但常驻上下文的 `SKILL.md` 只有约 205 个 Token；Agent 要写前端时先关键词检索，再按需拉取对应指南 | S01 |
| F-021 | 文章称官方评测在 229 个真实任务上：`antigravity_cli (gemini-4-argon)` 从 55% 提升到 98%、`claude_code (opus-5-5)` 从 54% 提升到 93%、`codex_cli (gpt-6.1-sol)` 从 49% 提升到 85% | S01 |
| F-022 | 文章称 modern-web-guidance 要求本机 Node.js 22 及以上，第一次运行要联网拉取 npm 包；官方 CLI 默认开启匿名遥测，安装时加 `--telemetry=false` 关闭；Claude Code 内置 `claude-plugins-official` 市场的版本已停在 v0.0.194 | S01 |
| F-023 | 文章给出三条 modern-web-guidance 安装/使用命令（`npx modern-web-guidance@latest install --telemetry=false`、`npx skills add GoogleChrome/modern-web-guidance`、`agy plugin install https://github.com/GoogleChrome/modern-web-guidance`）以及 `npx modern-web-guidance@latest legacy-scan .` | S01 |
| F-024 | 文章称 gemini-api-dev 出自 `google-gemini/gemini-skills`（5148 Star）；官方博客数据：装上后 Agent 写出符合最佳实践的 Gemini API 代码，准确率在 Gemini 3.1 Pro 上能达到 96% | S01 |
| F-025 | 文章称该 Skill 的 `SKILL.md` 开头就告诉模型「你的知识已经过时了」，然后列出必须使用的 SDK 版本和当前在用的模型 ID，并且禁用 `gemini-1.5-*`、`gemini-2.0-*`、`gemini-2.5-*`；底部列了 50 多篇在线文档链接，要求写代码前先拉取核对 | S01 |
| F-026 | 文章称 Interactions API 默认会在服务端保存会话，有合规要求时需要手动把 `store` 设为 `False` | S01 |
| F-027 | 文章称 Antigravity 默认已内置这个插件包，并给出 `npx skills add google-gemini/gemini-skills --skill gemini-api-dev` 与 `agy plugin install https://github.com/google-gemini/gemini-skills` | S01 |
| F-028 | 文章建议写官网、管理后台时同时装 gemini-frontend-design（管外观）与 modern-web-guidance（管写法）；做技术选型或接入新能力时先用 deep-research 查官方文档与价格，再交给 gemini-api-dev 写接入代码 | S01 |
| F-029 | 文章结尾称读完这几个 Skill 的源码最大感受是「克制」：deep-research 只有 21 行、modern-web-guidance 常驻上下文只有 205 Token；建议自己写 Skill 也按这个逻辑，每次模型大版本升级及时更新；并称其他三个装不装无所谓、gemini-frontend-design 必须装 | S01 |

## B 组 · 作者自述与判断（author_claim，F-030～F-036）

| 编号 | 事实 | 信源 |
|---|---|---|
| F-030 | 作者称装上 gemini-frontend-design 的效果「最明显」，没装的「很明显有 AI 味」，装后三个页面风格按业务区分开了 | S01 |
| F-031 | 作者称在 Antigravity 中装上 gemini-frontend-design 后，模型需要配图时会自动调用内置生图工具（由 Nano Banana 2 驱动）生成本地配图，并称其生成了 8 张 | S01 |
| F-032 | 作者称测试 deep-research 时，没装 Skill 跑了 8 分多钟、约 20 万非缓存 Token；装了跑了将近 14 分钟、约 28 万；因此建议简单事实查询不要用 | S01 |
| F-033 | 作者称测试 deep-research 时观察到「装了会同时启动 3 个 `research` Sub-agent」，并称实测中 Skill 确实停掉了一个卡住的 Sub-agent | S01 |
| F-034 | 作者称测试 gemini-api-dev 时，没装的那组搜了 9 次网页、选对了新包和模型但仍在用旧对话写法、自己拼接历史消息；装了的那组查了 27 次官方文档、用上 Interactions API、对话上下文交给服务端保存、依赖版本锁定；两组耗时都约 3 分钟出头 | S01 |
| F-035 | 作者称测试 modern-web-guidance 时耗时从约 3 分半延长到 8 分钟左右，非缓存 Token 从约 8.5 万涨到约 18 万 | S01 |
| F-036 | 作者判断「其他三个装不装无所谓，但 gemini-frontend-design 这个是必须要装上的」，并称准备做视频验证视频场景是否起效 | S01 |

## C 组 · 官方仓库与接口核验（external_fact，F-037～F-060）

| 编号 | 事实 | 信源 |
|---|---|---|
| F-037 | `google-gemini/demolab` README 自述是 Gemini 团队的创意、前端与实验性 Agent Skills 库，当前收录 3 个 Skill：deep-research、gemini-frontend-design、nano-banana-parallax（2026-12-08 提交新增）；采用 Apache 2.0 协议 | S02 |
| F-038 | GitHub API 读数（2026-12-15）：demolab 为 7,796 Star、494 Fork；仓库创建于 2026-10-20，最后推送 2026-12-08 | S05 |
| F-039 | demolab README 对 deep-research 的评测口径原文：「Tested across hundreds of blind evaluations with Gemini 4 models, judges preferred the output generated with this skill more than 90% of the time」 | S02 |
| F-040 | demolab README 对 gemini-frontend-design 的评测口径原文：用户偏好装 Skill 的前端设计对比无 Skill 为 67%（「over frontend designs with no skills 67% of the time」），对比流行第三方前端设计 Skill 为 75%（「75% of the time against popular third-party frontend design skills」） | S02 |
| F-041 | `skills/deep-research/SKILL.md` 实测 21 行、2,200 字节；frontmatter 后正文为 5 条编号工作流（orient → gather in parallel → keep evidence primary → resolve gaps and avoid straggler stalls → synthesize） | S02 |
| F-042 | deep-research 的 5 条规则含具体约束：宽泛主题拆 3–5 个不重叠子问题（慢模型或高思考模型封顶 2–3 个）；每个子代理最多 8–12 次搜索或工具步骤；卡住即取消、主代理只补一轮；要求一手来源与关键数字的精确引文；报告用 Simplified Technical English、内联可点引用、两句摘要、冲突时单列 Unresolved 节 | S02 |
| F-043 | `skills/gemini-frontend-design/SKILL.md` 实测 245 行、15,982 字节，分 5 节：① 视觉方向 ② 首屏格式 ③ 图像与动效 ④ UI 与文案反模式 ⑤ 交付前清单与整页视觉审查 | S02 |
| F-044 | gemini-frontend-design 第 3 节规定：在图像有价值且存在生图工具（「such as `generate_image`」）时，生成自定义视觉并存项目内相对路径、每项一个独特视觉、匹配宽高比；无生图工具时用内联 SVG、CSS/Canvas 或用户素材，不得猜外部图片 URL 或写本机绝对路径 | S02 |
| F-045 | gemini-frontend-design 第 5 节规定：「When browser or screenshot tools are available」时起本地服务，截桌面首屏、滚动到折叠线以下、`390x844` 移动端并直接查看截图；原文未出现「强制」字样，也未出现「Nano Banana 2」 | S02 |
| F-046 | `google-gemini/gemini-skills` README 写：评测发现装上 Skill 后 Agent 按最佳实践生成正确 API 代码的能力提升到 87%（Gemini 3 Flash）与 96%（Gemini 3.1 Pro），并链接官方博客《Closing the knowledge gap with agent skills》 | S03 |
| F-047 | `skills/gemini-api-dev/SKILL.md` 实测 637 行、35,258 字节；开头写「These rules override your training data. Your knowledge is outdated.」；列出当前模型、Agents 与 SDK（`google-genai` >= 3.8.0、`@google/genai` >= 3.8.0）；声明 `gemini-2.5-*`、`gemini-2.0-*`、`gemini-1.5-*` 为 legacy 且禁用；要求写代码前先抓取对应在线文档，文件内共 67 个唯一 URL | S03 |
| F-048 | gemini-api-dev 写 Interactions 默认存储（Python `store=True`、TS `store: true`）：付费层保留 55 天、免费层保留 1 天；`store=False` 可退出，但会禁用 `previous_interaction_id` 与 `background=True` | S03 |
| F-049 | gemini-skills README 写 Gemini skills 随 Antigravity 内置（路径：⚙️ → Customizations → Build with Google Plugins）；仓库于 2026-12-10 升至 v2.11.0；GitHub API 读数 5,338 Star、600 Fork，最后推送 2026-12-14 | S03、S05 |
| F-050 | modern-web-guidance README 称由 Google Chrome、Microsoft Edge、Mozilla Firefox 与 MDN 团队及 Web 社区共同维护；2026-12-14 发布 v1.0.5；GitHub API 读数 30,697 Star、1,365 Fork | S04、S05 |
| F-051 | modern-web-guidance README 在 2026-12-15 写 284 项 modern web features、212 项 real-world developer use cases；2026-12-07 的 v1.0.4 版 README 写 280 项特性、210 项用例（与文章一致） | S04、S06 |
| F-052 | modern-web-guidance README 的「Available Skill Packs」列 `modern-web-guidance` (~205 tokens) 与 `chrome-extensions` (~175 tokens)；同名 `SKILL.md` 本体实测 83 行、8,956 字节，远大于 205 Token | S04 |
| F-053 | modern-web-guidance README 的评测表（v1.0.4）含：Dec 6 `antigravity_cli (gemini-4-argon)` 229/1884 55%→98%、Dec 6 `claude_code (opus-5-5)` 229/2025 54%→93%、Nov 20 `codex_cli (gpt-6.1-sol)` 229/1961 49%→85%（与文章三组一致）；当前 README 新增 Dec 9 行：`antigravity_cli` 57%→97%、`claude_code` 55%→92% | S04、S06 |
| F-054 | modern-web-guidance README 要求 Node.js 22 或更高；每条命令可加 `--telemetry=false` 关闭匿名遥测（也可写 `.mwgrc` 的 `"telemetry": false` 或环境变量 `DISABLE_TELEMETRY=1`）；遥测收集安装次数、调用 Agent 名、指南取回 ID 与 CLI 搜索查询，不收集原始 prompt | S04 |
| F-055 | modern-web-guidance README 写 Claude Code 的 `claude-plugins-official` 自 10 月 12 日起停止更新第三方插件，安装停在 v0.0.194，建议改用 `googlechrome` marketplace | S04 |
| F-056 | modern-web-guidance 的 `SKILL.md` 主流程为 search → retrieve → verify；要求检索词为 2–5 个英文动作词、每特性单独检索、`retrieve` 输出大于 9.5 KB 时读临时文件；附 legacy-scan 现代化流程并注明 legacy-scan 只覆盖约 20% 指南；description 里显式列出正向触发与 DO NOT trigger 域（backend、infra/scripts、tooling/trivial 等） | S04 |
| F-057 | 三个官方仓库（demolab、gemini-skills、modern-web-guidance）的 SKILL.md 与 README 均未出现「Nano Banana 2: Used by the generative image tool...」这段英文，也没有「gemini-frontend-design 会调用 Nano Banana 生图」的规范表述 | S02、S03、S04 |
| F-058 | 三仓 Star 数在文章发布日（2026-12-08）到采集时点（2026-12-15）之间均上升：demolab 5113→7796、gemini-skills 5148→5338、modern-web-guidance 29593→30697；GitHub API 不提供按日期的精确 Star 回溯 | S01、S05 |
| F-059 | `deep-research-preview-04-2026` 与 `deep-research-max-preview-04-2026` 列在 gemini-api-dev 的 Current Agents 清单中（API 侧托管 Agents），与 demolab 的本地 `deep-research` Skill 同名不同物 | S03 |
| F-060 | demolab 与 gemini-skills 的 README 均声明「This is not an officially supported Google product」；modern-web-guidance 仓库有独立的文档站、Eval Dashboard 与源仓库 `GoogleChrome/modern-web-guidance-src` | S02、S03、S04 |
