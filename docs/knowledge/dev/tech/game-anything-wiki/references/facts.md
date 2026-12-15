---
okf_version: "0.2"
id: "game-anything-facts"
type: Reference
title: "事实台账（F-001～F-050）"
description: "Game-Anything 知识包的编号事实表：项目与版本、定位与机制、验收门、人机共用环境、分发与治理、源文口径偏差六组；每条标注类型（page_fact/author_claim/external_check）、信源键与定位点。"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "github-repo-meta"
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
tags: [事实台账, F编号, 核验, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "50 条编号事实，分 A 项目与版本、B 定位与机制、C 验收门、D 人机共用环境、E 分发与治理、F 源文口径偏差六组；type 区分页面事实、作者主张与外部核验事实。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/references/facts.toml"
---

# 事实台账（F-001～F-050）

> 规则：只写可观察陈述，不写「因为/所以/导致」。`type` 三值——`page_fact`（页面/接口直读）、`author_claim`（源文作者的主张或解释）、`external_check`（本包为核验而取得的外部事实）。**本包推断一律不入此表**，推断见 [knowledge-map](knowledge-map.md)。

## A 组 · 项目与版本（F-001～F-010）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-001 | 仓库 `HKUDS/Game-Anything` 公开，MIT 许可，仓库主语言标为 JavaScript，创建于 2026-12-06T05:12:35Z | page_fact | github-repo-meta | `created_at` / `license` / `language` | 已核 |
| F-002 | 截至 2026-12-15T06:33Z 仓库为 7,510 stars、708 forks、24 个 open issues，体积 363,219 KB，未归档，默认分支 `main` | page_fact | github-repo-meta | `stargazers_count` 等字段 | 已核 |
| F-003 | 仓库最新推送时间为 2026-12-14T13:39:17Z；主页地址为 `https://agx.cool` | page_fact | github-repo-meta | `pushed_at` / `homepage` | 已核 |
| F-004 | 仓库 topics 为 agentic-ai、ai-agents、browser-games、edtech、game-based-learning、game-development、game-generation、llm、reinforcement-learning、rl-environment 共 10 个 | page_fact | github-repo-meta | `topics` | 已核 |
| F-005 | npm 包 `game-anything` 的 `latest` 为 0.1.3；registry 中只存在 `0.0.0-stage` 与 `0.1.3` 两个版本号 | page_fact | npm-registry | `dist-tags.latest` / `versions` | 已核 |
| F-006 | `package.json` 声明 `engines.node >= 20.10.0`，并同时暴露两个 bin：`ga` 与 `game-anything` | page_fact | github-readme | `package.json`（README 徽章链接目标） | 已核 |
| F-007 | README 徽章声明 Python 3.10+；Quick Start 段落写「Setup downloads … Python 3.12 if needed」 | page_fact | github-readme | 徽章区 + `#[quick-start]` | 已核 |
| F-008 | 源文《短短 48 小时 2900 人 Star，港大又开源了。》由公众号「开源日记」发布，发布时间戳 1796715105 → 2026-12-08 15:31:45（+08:00） | page_fact | wechat-runtime-meta | `ct` / `nickname` / `msg_title` | 已核 |
| F-009 | 源文正文 3,358 字（HTML→纯文本后），含 15 个图片指针，无表格、无代码块以外的结构化小节；唯一分节标题为「写在最后」 | page_fact | wechat-article | 正文抽取结果 | 已核 |
| F-010 | 源文称该项目「刚开源两天，已经有 2900 多人 Star」 | author_claim | wechat-article | 第 3 段 | 时点快照（见 V-01） |

## B 组 · 定位与机制（F-011～F-020）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-011 | README 标语为「Game-Anything: Play Games. Learn Anything」，副标为「Turn anything you want to learn into an interactive game—with AI」 | page_fact | github-readme | 首屏 | 已核 |
| F-012 | README 把产品描述为 `AGX: Agent-native Gaming Platform for Learning`，并把 GameHub 定义为玩家自己玩的目录页 | page_fact | github-readme | `#agx-online-agent-native-gaming-for-learning` | 已核 |
| F-013 | 学习循环被写成 5 步：Learn（选主题）→ Build（让 agent 做成浏览器游戏）→ Play（做决策看结果）→ Reflect（回看哪步有效）→ Improve（重玩或改游戏） | page_fact | github-readme | `#how-game-anything-works` | 已核 |
| F-014 | README 明确列出「No passive quizzes: The knowledge is embedded in the rules of the game」 | page_fact | github-readme | `#learn-by-playing` | 已核 |
| F-015 | 存在两种创建模式：Native（agent 从空白项目自定规则/引擎/操作/视觉/音效）与 Guided（先审设计、画风与首个可玩场景，可用模板与画风包） | page_fact | github-readme | `#choose-a-creation-mode` | 已核 |
| F-016 | Guided 流程被写成 9 步：澄清 → 确认画风 → 从模板起步 → 玩前两分钟（greybox）→ 完成可玩切片 → 带人玩并修订 → verify → pack → publish | page_fact | github-readme | `#a-guided-walkthrough`（折叠表） | 已核 |
| F-017 | 澄清步骤的产物落在 `requirements.json`（玩家做什么/设定/模板/画风/设备/语言）与 `design/knowledge.json`（决定结果的规则及其来源） | page_fact | github-readme | 九步表第 1 行 | 已核 |
| F-018 | 2026-12-11 更新记录写「每个题材模板都是素材：玩法、画风、教什么三者独立选择；每个 2D 模板带三种画风」 | page_fact | github-readme | News 2026-12-11 | 已核 |
| F-019 | 2026-12-10 更新记录写「先设计后模板」：一句需求先产出设计，独立评审按八部分 rubric 打分，并否决「带玩家走一遍流程」或「在屏幕上标出下一步」的设计 | page_fact | github-readme | News 2026-12-10 | 已核 |
| F-020 | 仓库 `games/` 下有 21 个游戏目录；README 称 2026-12-14 新增 5 款后「collection to 21」，并称原始 16 款首发游戏保持不变 | page_fact | github-tree | `games/*`（21 项）+ README News | 已核 |

## C 组 · 验收门（F-021～F-030）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-021 | `ga verify` 被描述为「一条流程、六类检查」，报告写到 `qa/verification.json` | page_fact | github-readme | CLI 表 + `#### The Six Checks` | 已核 |
| F-022 | 六检分别为：Opens and plays（启动/渲染/输入/重开/核心循环/语言/手感）、A newcomer knows what to do（引导/文案/盲玩/布局/无文字线索）、Looks good in the chosen style（素材/动效/画面占位/生命感）、Fun and fair（结果分布/难度/盲玩/支配性捷径/覆盖度）、The domain's rules decide outcomes（规则来源 + 抽掉某条决定规则后结果是否改变）、Replays reliably and agents can train（固定种子重放/环境 API/相对冻结基线在留出任务上的提升） | page_fact | github-readme | `#### The Six Checks` 表 | 已核 |
| F-023 | `claims.knowledge` 与 `claims.agents` 默认开启，可在 `ga.json` 设为 false 关闭对应检查；`ga verify <dir> --details` 输出逐项结果，`--profile portfolio` 追加 production 记录、目录比较与美术证据 | page_fact | github-readme | 六检表后段落 | 已核 |
| F-024 | README 写「catalogue requires both claims and both English and Simplified Chinese」——进入目录页需两项声明均开启且同时具备英文与简体中文 | page_fact | github-readme | 同上 | 已核 |
| F-025 | 2026-12-11 更新记录写 `ga verify` 会沿真实试玩听声音、分别用键盘与触摸玩、并检查「每一关是否改变了玩家要做的决定」 | page_fact | github-readme | News 2026-12-11 | 已核 |
| F-026 | 2026-12-12 更新记录写 `ga verify` 不再把模板自带的读数算作覆盖，也不再在回放录制运行时推进游戏时钟 | page_fact | github-readme | News 2026-12-12（PR #35） | 已核 |
| F-027 | 2026-12-10 更新记录写「每个题材模板在创建时即通过 `ga verify`」 | page_fact | github-readme | News 2026-12-10 | 已核 |
| F-028 | `ga checkpoint <dir> style\|greybox` 分别产出画风评审页与「前两分钟」评审页；`ga build-id <dir>` 用于标识玩家实际玩过的那次构建 | page_fact | github-readme | CLI 表 + 九步表第 6 行 | 已核 |
| F-029 | `ga export` 被描述为「把游戏变成一个文件，老师可以发给学生，交付前会先在离线状态跑通一次」 | page_fact | github-readme | News 2026-12-11 | 已核 |
| F-030 | README 的「The Six Checks」表中，第六项把「人训练的 agent 能否进步」直接写进游戏验收契约，而不是放在单独的评测章节 | page_fact | github-readme | 同上 | 已核 |

## D 组 · 人机共用环境（F-031～F-038）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-031 | README 写「The same simulation runs for browser play and headless training」——浏览器游玩与无头训练跑同一套模拟 | page_fact | github-readme | `#agent-training` | 已核 |
| F-032 | 游戏在 `ga.json` 中声明 observations、actions、difficulty 与 seed splits；`reset` 开始一个带种子的任务，`step` 提交一个合法动作并返回 observation、reward 与是否结束/被截断 | page_fact | github-readme | `#agent-training` | 已核 |
| F-033 | 声明了 splits 的任务使用「基于规则的终止校验器」（rules-based terminal verifier） | page_fact | github-readme | 同上 | 已核 |
| F-034 | 16 款首发游戏每款都带一个无头环境；README 用「held-out tasks now differ from the training ones, so a policy that only memorizes the opening no longer passes」描述留出任务与训练任务的差异 | page_fact | github-readme | `#agent-training` + News 2026-12-11 | 已核 |
| F-035 | 提供 JavaScript 客户端与 Python 客户端；Python 侧为 `GymEnv`，支持 `reset(seed=…, options={"split": "train"})`、`action_space.sample(mask=info["action_mask"])` 与 `step(action)` | page_fact | github-readme | 折叠块 `Run one step from Python` | 已核 |
| F-036 | baseline 策略包含 random、greedy、Q-learning 与 PPO 四档 | page_fact | github-readme | `#whats-inside`（Agent API 行） | 已核 |
| F-037 | README 给出一张学习曲线：某个「市场」训练示例游戏（非 16 款首发之一）上，表格型 Q-learning 在 3 局练习后对 64 个未见关卡胜率 0%，1536 局后 89%；随机策略保持 3%；每个点训练 5 次，阴影为 5 次的最低到最高 | page_fact | github-readme | `#ai-practice` 图注 | 已核（项目方口径） |
| F-038 | 环境侧 CLI 有四个：`ga env`（JSON Lines 会话或 `--http <port>` 环回 HTTP）、`ga arena`（固定与留出任务上的策略结果）、`ga window`（策略胜率落在 20–80% 的难度带）、`ga runcard`（能力/任务/基准的运行卡） | page_fact | github-readme | `#agent-training` 表 | 已核 |

## E 组 · 分发与治理（F-039～F-045）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-039 | 支持 10 个编码宿主：Codex、Claude Code、WorkBuddy、Gemini CLI、Antigravity CLI、Cursor、OpenCode、DeepSeek Harness、GitHub Copilot、nanobot；其中 5 个标「Automated review ✓」、4 个标「Model host ✓」 | page_fact | github-readme | `<!-- hosts:readme -->` 表 | 已核 |
| F-040 | 一键安装为 `npx --yes game-anything@latest init`：下载 CLI 依赖、无头 Chromium、按需 Python 3.12、音频工具、Gymnasium 与 FFmpeg，优先复用已有 `uv`，并保留工作区既有说明文件 | page_fact | github-readme | `#set-up-a-workspace-in-one-command` | 已核 |
| F-041 | 另有从源码安装路径：`git clone` → `npm install` → `node harness/cli/ga.mjs --help`；仓库内以 `node harness/cli/ga.mjs` 替身 `ga` | page_fact | github-readme | `#install-from-source` | 已核 |
| F-042 | `bash scripts/install.sh <workspace>` 把 `ga` 与 skills 装进指定工作区；`GA_SKIP_BROWSER=1` 可跳过浏览器安装；Windows 需从 Git Bash 或 WSL 运行 | page_fact | github-readme | `#install-into-your-coding-workspace` + News 2026-12-09 | 已核 |
| F-043 | `modes/guided/templates/` 下有 31 个题材模板目录（另有 `_shared`）；模板名包含 room-management、policy-turns、truss-bridge、courtroom-reaction、production-chain 等 | page_fact | github-tree | `modes/guided/templates/*` | 已核 |
| F-044 | `ga-mod` skill 声明支持 6 款「玩家已拥有」的游戏与各自主题：Minecraft Java 1.21.1（real-ore-deposits）、Civilization VI（river-silt）、Cities: Skylines（heat-island）、GTA V / FiveM（real-grip）、Stardew Valley 1.6（real-soil）、Terraria（tides） | page_fact | ga-mod-skill | 首表 | 已核 |
| F-045 | `ga mod build` 产出 `builds/<sha256>/player.zip`；ZIP 在宿主验证通过前保持 `untested`，撤下时需 `ga mod release` 并重建静态部署树 | page_fact | ga-mod-skill | `#build-and-verify` | 已核 |

## F 组 · 组织与源文口径偏差（F-046～F-050）

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-046 | HKUDS 组织显示名为「✨Data Intelligence Lab@HKU✨」，公开仓库 94 个 | external_check | hkuds-org | `name` / `public_repos` | 已核 |
| F-047 | HKUDS 下 `LightRAG` 为 41,179 stars（描述含 EMNLP2025），`RAG-Anything` 为 25,676 stars | external_check | hkuds-siblings | 两仓 `stargazers_count` | 已核 |
| F-048 | 源文把 HKUDS 描述为「香港大学专注于 AI 与数据科学研究的实验室」 | author_claim | wechat-article | 第 4 段 | 口径偏移（见 V-03） |
| F-049 | 源文称「首发的 16 款游戏就涉及 10 个不同学科」；README 的学科表为 10 行、游戏表为 21 款 | author_claim | wechat-article | 第 17 段 + README 表 | 已核（16 为发布时点） |
| F-050 | 源文称 AGX 首页「目前开放了 7 场比赛」，并称「信我，桥能过」已有「六百多人玩过」；仓库与 README 中无对应的场次计数或玩家计数 | author_claim | wechat-article | 第 24、11 段 | 单源（见 V-06、V-07） |

**G1 事实质量门**：✅ 通过。50 条均为可观察陈述；`page_fact` / `author_claim` / `external_check` 三型分离；数量均带采集时点；项目方口径的基准数字（F-037）已注明「项目方口径」，未升格为普遍结论。
