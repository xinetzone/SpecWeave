---
title: "AI 漫剧 11 个开源项目横向对比：按「二次开发卖 SaaS」画像的选型结论"
date: 2026-12-09
updated: 2026-12-10
source: "11 个项目 README 原文（raw.githubusercontent.com）+ GitHub REST API（repos / commits / releases / git/trees / contributors）+ docs/BILLING.md 原文核验，采集时点 2026-12-09；未采用任何自媒体榜单数字"
method: "七概念方法论编排（场景4变体）R→F→I→V→C，session=sc-20261209-manju-compare-11；R 阶段 11 份 README 能力维度采集 + 6 项自我证伪；F 阶段第一性原理推导对比维度（推翻「11 项目同表对比」默认假设）；I 阶段 3 条四元组洞察过 G2；V 门选型者视角 19 条意见采纳 6 处修正 + 自我证伪 6 项；C 阶段按零入库改判「落盘交付」"
tags: [ai-manju, 漫剧, 短剧, github, 开源选型, saas, 二次开发, license-compliance, 七概念, 竞品分析]
---

# AI 漫剧 11 个开源项目横向对比

> **方法论**：七概念编排 **R（事实）→ F（第一性原理）→ I（洞察）→ V（对抗审查）→ C（落盘）**。
>
> **为什么本报告不给你一张 11 列大表**：F 阶段推导发现，"11 个项目同表对比"是伪命题——它们的**前置条件互斥**，放同一张表比的是噪声。真正决定选型的是 6 个从"会踩什么坑"倒推的维度，而非 README 宣传的能力数。
>
> **用户画像（已确认）**：二次开发卖 SaaS / 会写代码 / 每月 100 元内。本报告的**推荐结论仅对该画像成立**；其他画像见 §6。
>
> **事实/判断分离**：Stars、贡献者数、Commits、Issue 数、日期、许可证、文件数、README 原文引述为**事实**；形态划分、锁定程度评级、推荐结论为**判断**。
>
> **⚠️ 已知方法局限（必须先读）**：
> ① **未实测出片质量**——本报告全部能力判断来自 README 原文与代码结构，**没有任何一条"同一段剧本跑出来长什么样"的实测**。画面好坏是漫剧成败的关键，此项缺失使本报告不能作为最终选型依据。
> ② **单点快照**（2026-12-09），不反映趋势。
> ③ **成本为 README 赞助商自述报价**，非原始价目表，差异达 15 倍且未核实是否含促销/限流/商用授权差异。

---

## 〇、一句话结论（针对你的画像）

**首选 `printfilm`——它是 11 个里唯一自带「用户注册 + 订单 + 易支付（支付宝/微信）+ Stripe + 团队钱包 + 行锁扣款」商业化底座的项目**，MIT 许可可闭源二开、可 SaaS 化。

但有**两个必须先解决的硬问题**，它们不是缺点而是待改工程量：

1. **`OPENAI_BASE_URL` 硬编码 TokenFree**（`https://www.tokenfree.com/v1`），README 全文只教这一条接入路径。要换上游需改配置并自行验证（OpenAI 兼容协议理论可换，但未实测）。
2. **`docs/BILLING.md` 写明「用户支付价 = TokenFree 官方成本，不再加价」**——它的计费是为**团队分摊成本**设计的，不是为 SaaS 加价卖钱。**你要做 SaaS 必须改这套定价逻辑。**

**备选 `ai-fusion-video`**（MIT，Java 21 + Next.js 16）：不锁模型（OpenAI 兼容 / Anthropic / Gemini / DashScope / Ollama 五种协议）、有项目成员与角色权限体系、无计费模块。适合你更看重"不被上游绑架"、愿意自己写计费的情况。

---

## 一、F 阶段：对比维度是怎么推导出来的

### 1.1 为什么不能直接列表

默认做法是"把 README 里的能力全列出来排序"。F 阶段推翻了它：

| 维度 | 是噪声还是信号 | 为什么 |
|---|---|---|
| Stars | **噪声** | Toonflow 24,065 star 但仅 98 人订阅（0.41%）；printfilm 7,072 star 却有 400 人订阅（5.66%）——差 14 倍 |
| 模型数量 | **噪声** | printfilm 支持 10+ 模型但**全在 TokenFree 一家** |
| 界面语言数 / 技能数 / 规则库数 | **噪声** | Toonflow「22 种语言」、manju-laoli「53 份规则库」是数量指标，不等于好用 |
| 许可 | **硬信号** | 错了直接归零 |
| 锁定程度 | **硬信号** | 决定你会不会被上游涨价绑架 |
| 角色一致性机制 | **硬信号** | 能不能做连载的门槛 |
| 部署门槛 | **硬信号** | 决定你的开发环境能否跑起来 |
| 维护状态 | **硬信号** | 上游断更后你要不要自己接 |
| 多租户 / 计费 | **硬信号**（SaaS 画像） | 决定你从零写多少代码 |

### 1.2 六个真正决定成败的维度

1. **许可**（硬否决）
2. **锁定程度**（换上游是改配置还是改代码）
3. **角色一致性机制**（能否做连载）
4. **部署门槛**（能否跑起来）
5. **真实维护状态**（bus factor）
6. **多租户 / 计费能力**（SaaS 画像专属）

---

## 二、R 阶段：11 个项目的事实清单

### 2.1 总览（按 stars 降序）

| 项目 | 许可 | Stars | 贡献者 | Commits | 已关闭Issue | 最近提交 | Releases | 部署方式 |
|---|---|---|---|---|---|---|---|---|
| Toonflow-app | **MIT（现）** ⚠️见 §2.2 | 24,065 | 7 | 135 | 270 | 2026-12-08 | 33 | Dockerfile + compose + 桌面安装包 |
| ViMax | MIT | 13,389 | 15 | 400 | 11 | 2026-12-06 | 1 | `uv tool install vimax`（PyPI） |
| Jellyfish | Apache-2.0 | 7,617 | **2** | **2,598** | 23 | 2026-12-09 | 9 | docker compose（FastAPI） |
| shuohao-skills | Apache-2.0 | 7,605 | 8 | 123 | 8 | 2026-12-09 | **0** | `scripts/install.sh` 软链 |
| printfilm | MIT | 7,072 | 3 | 319 | 0 | 2026-12-07 | 2 | docker-compose（需 PG + Redis） |
| drama-skills | MIT | 5,556 | **2** | 445 | 26 | 2026-12-09 | 32 | `npx skills add` |
| manju-laoli-skill | MIT | 3,756 | **2** | 69 | 0 | 2026-12-09 | 1 | `openclaw skills install` |
| LocalMiniDrama | MIT | 2,639 | **14** | 293 | 19 | 2026-12-07 | 23 | exe / Electron + SQLite |
| aid-studio | MIT | 1,996 | 4 | 240 | 31 | 2026-12-09 | 32 | 安装脚本（Java + MySQL + Redis） |
| ai-fusion-video | MIT | 1,857 | 11 | 274 | 22 | 2026-12-01 | 25 | docker-compose（Java 21 + Next 16） |
| lumenx | MIT | 1,542 | 3 | 499 | 7 | 2026-12-07 | **0** | `npm run dev`（Python + Next） |

**许可分布（事实）**：MIT 9 / Apache-2.0 2。**11 个全部为宽松许可——均允许商用、闭源二开、SaaS 化**（Toonflow 有历史变更，见下）。

> **⚠️ 这 11 个是上一轮 21 个头部项目中"许可能过线"的子集**。被排除的包括：huobao-drama（CC BY-NC-SA 4.0 禁商用）、waoowaoo（Elastic-2.0 禁托管竞争）、BigBanana（明文 non-commercial）、ArcReel / inkos / moyin-creator（AGPL-3.0 传染）、dramaclaw / ai_story / LingGuo-Drama（无许可文件）、reveric（禁闭源改 + 禁托管）。

### 2.2 ⚠️ Toonflow 许可变更史（SaaS 画像必读）

README 第 562 行「不追溯条款」原文：

> v1.0.8 发布前基于 AGPL-3.0 使用的用户，继续按 AGPL-3.0 执行，v1.0.8 ~ v1.1.8 继续按 Apache-2.0 与附加协议执行，不受本协议变更约束。

发布时间线（GitHub Releases 实测）：

| 版本 | 发布日期 | 许可状态 |
|---|---|---|
| ≤ v1.0.7 | ≤ 2026-03-16 | **AGPL-3.0（传染，SaaS 化会触发源码开源义务）** |
| v1.0.8 ~ v1.1.8 | 2026-04-03 ~ 2026-06-08 | Apache-2.0 + 附加协议 |
| v2.0.0 ~ v2.0.12 | 2026-09-24 ~ 2026-11-27 | **MIT** |

**对你的含义**：如果你 fork 的是 **v1.0.7 或更早的代码，那份代码仍是 AGPL-3.0**——用它做 SaaS 会触发源码传染义务。**必须从 v2.0.x 起步**，且注意协议未来还可能变（已有两次变更史）。

### 2.3 上游锁定程度（事实：配置方式原文）

| 项目 | 锁定 | 事实依据（README 原文） |
|---|---|---|
| **printfilm** | **重** | `OPENAI_BASE_URL=https://www.tokenfree.com/v1`；README 全文仅教 TokenFree 一种接入；「开源版文字/图/视频统一走 TokenFree New API」 |
| **manju-laoli-skill** | **重** | README 明写「**包内唯一模型线**」Seedance 2.5/2.0；五道锁中 A 锁强制二选一 |
| **lumenx** | **中** | `DASHSCOPE_API_KEY`（**必填**）；Kling/Vidu 基础模式走 DashScope 代理，可选原厂直连（配 Key 不改代码） |
| **aid-studio** | 中 | 有「官方模型中转站」`api.aidstudio.com.cn`，同时支持自配供应商 |
| Toonflow-app | 轻 | 「在线供应商、第三方 API、本地大模型、ComfyUI」四路接入 |
| LocalMiniDrama | 轻 | 9 家服务商独立配置（通义/火山/可灵/Gemini/Vidu/Ollama 等） |
| ai-fusion-video | 轻 | OpenAI 兼容 / Anthropic / Gemini / DashScope / Ollama 五种协议 |
| ViMax | 轻 | LLM / Image / Video 三类 Key 独立配置 |
| drama-skills | 轻 | 「平台密钥留在项目外，文档与前置技能不绑定特定平台」 |
| shuohao-skills | 轻 | 「No API key needed」用当前会话额度；图像模型四选一 |
| Jellyfish | 未声明 | README 未说明模型接入方式 |

### 2.4 SaaS 化关键能力（决定你从零写多少代码）

| 项目 | 用户注册 | 订单/计费 | 支付 | 权限体系 | 备注（README 原文） |
|---|---|---|---|---|---|
| **printfilm** | ✅ | ✅ | ✅ | ✅ | `/auth` 邮箱注册；管理后台含「用户、订单、模板、任务中心和模型路由」；充值走**易支付**（支付宝/微信）+ **Stripe**；钱包扣款用 PostgreSQL `FOR NO KEY UPDATE` 行锁；团队钱包 + 上海自然月额度 |
| **aid-studio** | ✅ | ⚠️ | ❌ | ✅ | 后台有「模型与计费」「业务绑定」「任务并发」；有《公开 Provider 接入指南》——**计费是模型成本计价，非终端用户收款** |
| **ai-fusion-video** | ✅ | ❌ | ❌ | ✅ | 「初始化向导、用户与角色管理、密码重置和版本检查」；「管理创作项目、项目成员和协作角色」 |
| Toonflow-app | ❌ | ❌ | ❌ | ❌ | 「业务页面与 API **没有独立登录鉴权**」——公网部署需自行配认证反向代理 |
| 其余 7 个 | ❌ | ❌ | ❌ | ❌ | Jellyfish README 全文未提及用户/鉴权/租户 |

### 2.5 ⚠️ printfilm 计费的商业模式锁定（SaaS 画像的决定性发现）

`docs/BILLING.md` 原文：

> 用户支付价 = TokenFree 官方成本，**不再加价**。

公式：`charge_fen = cost_fen`（有上游成本时优先）

默认成本价：seedance2:video0 = 46 元/百万 tokens、video1 = 28、llm_chat = 5、seedream = 8、tts = 2。

**判断**：这套计费是为**团队内部成本分摊**设计的，不是为 SaaS 加价卖钱。基础设施（钱包、行锁、支付渠道、团队额度）齐备，**定价策略必须改**——你要在 `charge_fen` 上叠加自己的加价逻辑，并处理"上游成本拿不到 usage 时的保守估价"（原文用 `tokens_estimated` 标记本地估算，不能被识别为上游实测用量）。

### 2.6 角色一致性机制（能否做连载）

| 项目 | 机制（README 原文） |
|---|---|
| Toonflow-app | 素材库（角色三视图/场景/道具/视频片段统一管理）+「@ 引用资产」 |
| printfilm | 资产库（角色/场景/道具）+「每镜使用固定画风参考图，并参考前镜图片延续角色与视觉风格」 |
| LocalMiniDrama | 角色/场景/道具库 + `@图片N` 多图参考 + 尾帧衔接 |
| Jellyfish | shared asset library（演员/地点/道具/服装）+ 每场选参考图 |
| lumenx | 角色三视图 + 场景定调图 + 道具参考图 |
| ai-fusion-video | 参考图 + ComfyUI 工作流 |
| drama-skills | **连戏锁 + 锁定词**（如 `LOCK-JIANGCHEN-DRESS` + `pine-green lapel service jacket`）+ `creator_markdown_check.py` 跨文档校验 |
| manju-laoli-skill | 五道锁 + 画风锁 + 五宫格场景 + 四/八格角色板 + C1~C41 机检（104 子码） |
| shuohao-skills | 锚点图机制（正面全身锚点生成后，其余视图**只引用该锚点**）+ 18 道分镜质量门 |
| ViMax | 角色参考 + 关键帧跨镜传递 |

### 2.7 自我证伪记录（6 项，含推翻自己的结论）

| # | 我原本的判断 | 核验方式 | 结果 |
|---|---|---|---|
| 1 | 「三类形态互斥」（平台 / CLI / Skill 包），可砍掉 2/3 候选 | 仓库树 + README 检索 | **被自己推翻**：aid-studio 内置 **34 个 Skill 包**（37 个 SKILL.md）、Toonflow 支持 MCP/A2A、Jellyfish 画布可被外部 MCP 客户端驱动 ⇒ 形态边界已模糊，改判为「Agent 宿主是否为必需前置」才互斥 |
| 2 | aid-studio 用词「公开版」「公开源码目录」暗示有闭源部分 | `git/trees?recursive=1` | **怀疑排除**：7,084 个文件含完整 Java 后端（aid-interface 2,847 / aid-business 345）+ 前端（3,239），NOTICE 仅声明 RuoYi-Vue 第三方归属 |
| 3 | 「绑死单一上游」可作为二元判据 | 读配置原文 | **判据修正**：printfilm 重（BASE_URL 固定）、lumenx 中（DashScope 必填但其余配 Key）、Toonflow 轻（四路）。度量应为「换上游是否需改配置以外的任何动作」 |
| 4 | manju-laoli README 自述「175 文件 / 53 份规则库」 | 仓库树实测 | **基本属实但措辞不精确**：实际 174 文件、11 个技能目录（与自述一致）、`references/` 下 125 个文件（"53 份规则库"是概念数不是文件数） |
| 5 | 多个项目「最近提交」落在同一天（2026-12-07~09）可疑 | 读 commits 明细 | **怀疑排除**：均为真实开发（Toonflow 修 Linux 音视频兼容与并发落盘、printfilm 修 Seedance 参考图高度校验、LocalMiniDrama 有 bot 提交与多语言文档同步）。日期聚集是活跃项目的自然结果 |
| 6 | 上一轮报告「Skill 包无测试无版本管理，不能量产」 | 读 README + 校验脚本 | **部分推翻**：drama-skills 有 CI + `creator_markdown_check.py`（能报出「人物『周博森』」人名错字与「分镜时长 2 秒与视频提示词 3 秒不一致」）+ 断点续跑 + `audit` 找回未完结任务；shuohao-skills 强制每 skill 带 `selftest.mjs`（92 断言，**不调模型不耗额度**）；manju-laoli 有 C1~C41 + G1~G8 闸门。**Skill 包的工程化投在生成前的文本校验，平台类投在生成中的任务调度**——不该用同一把尺子量 |

### 2.8 版本号与发布渠道矛盾（3 处，已归因）

| 项目 | 矛盾 | 归因（判断） |
|---|---|---|
| manju-laoli-skill | README 自称 V8.2.0-SLIM，GitHub release 停在 v6.9.8（2026-09-20） | **不用 Releases 发布**。最近 8 次提交全是文档/赞助栏维护 |
| printfilm | README 写「版本 0.2.0」，release 为 v0.3.0（2026-10-15），release 仅 2 个 | **README 落后于发布** |
| lumenx | 0 个 release，README 说 v1.2.1 | **按 CHANGELOG 发布**（最新条目 1.2.1 / 2026-06-09），但 README 提到的模型（Seedance 2.0 / Kling V3 / Vidu Q3）明显更新 |

---

## 三、I 阶段：三条洞察

### I-1｜对 SaaS 画像，"能不能收款"比"出片好不好"更早决定生死

- **陈述**：卖 SaaS 的第一个工程问题不是画质，而是多租户与收款——这是 11 个项目里 9 个完全缺失的能力。
- **证据**：仅 printfilm 有完整链路（`/auth` 注册 → 订单 → 易支付支付宝/微信 + Stripe → 团队钱包 → 行锁扣款）；aid-studio 有「模型与计费」但计的是模型成本（原文：「确认可用能力、业务绑定和计费后启用」）；ai-fusion-video 有用户/角色权限但无计费；Toonflow 明写「业务页面与 API 没有独立登录鉴权」；Jellyfish README 全文未提及用户/鉴权/租户。
- **反常识**：漫剧工具的宣传重心全在"角色不变脸"，但**做 SaaS 的第一道坎是钱包和支付**。从零写多租户 + 支付 + 扣款互斥，是几周的工作量。
- **行动**：把「是否自带可改的收款链路」作为 SaaS 画像的第一筛。printfilm 的基础设施齐备但定价逻辑要改（见 §2.5）。

### I-2｜上游锁定的真正成本不是"能不能换"，而是"换的时候你已投入多少"

- **陈述**：锁定程度应按"迁移时已沉没的工程量"度量，而非"是否只支持一家"。
- **证据**：printfilm 把 `OPENAI_BASE_URL` 写死 TokenFree 且 README 全文只教这一条路径（OpenAI 兼容协议理论可换，但**未实测**）；manju-laoli 是**包内唯一模型线** Seedance 2.5/2.0（A 锁强制二选一，语法契约彻底分流）——换模型等于换掉整个提示词语法；lumenx 的 DashScope 必填但 Kling/Vidu 可配 Key 直连，迁移成本中等。
- **反常识**：`manju-laoli` 的锁定最隐蔽——它不锁"API 地址"，锁的是**提示词语法**。换模型要重写全部 53 份规则库的语法契约，比改一个 URL 贵得多。
- **行动**：写代码前先问「我在这家上游上会沉淀什么？」如果沉淀的是**可移植的抽象**（OpenAI 兼容接口）风险低；沉淀的是**专有语法**风险高。

### I-3｜"维护状态"要看主力贡献者是否仍在，而非总贡献者数

- **陈述**：bus factor 应看**最近 30 天谁在提交**，而不只是贡献者总数。
- **证据**：Jellyfish 2 贡献者却有 2,598 commits（单人主导信号）；lumenx 主力 `Mike4Ellis` 最后提交 2026-11-04（**已停手 1 个月**），12-07 的提交是 `Star-Lotus` 合并 PR；shuohao-skills README 首段作者自述「**I'm between jobs right now**」并推荐自己的付费产品 Reelbench Studio；LocalMiniDrama 14 贡献者是 11 个里最多且有 bot 参与。
- **反常识**：Jellyfish 的 2,598 commits 看起来"工程量大"，但 2 人主导意味着上游断更后你要独自接手全部代码。
- **行动**：fork 前看最近 10 次提交的作者分布。**主力停手 + 少人 = 你将继承全部维护成本**。

---

## 四、按你的画像的选型结论

### 4.1 推荐（判断）

| 排序 | 项目 | 为什么 | 你必须自己做的工程 |
|---|---|---|---|
| **首选** | **printfilm**（MIT，7,072★，3 贡献者） | 唯一自带完整收款链路；Python 3.12 + FastAPI + React 19，技术栈主流易改；Docker 一键起 | ① 改 `OPENAI_BASE_URL` 支持多上游并实测；② **改 BILLING.md 的不加价逻辑**，叠自己的加价；③ 补多租户隔离审计（现有团队钱包机制可复用） |
| **备选** | **ai-fusion-video**（MIT，1,857★，11 贡献者） | 不锁模型（5 种协议）；有用户/角色权限体系；Java 21 + Next.js 16 企业栈；11 贡献者是 11 个里第二多 | ① 从零写计费与支付；② ComfyUI 工作流需自备 GPU（**未核实硬件门槛**） |
| **不建议** | Toonflow-app | 虽 24,065★ MIT，但**无登录鉴权**（「业务页面与 API 没有独立登录鉴权」），做 SaaS 要自建全部用户体系；且**许可已变更两次**，v1.0.7 及更早仍是 AGPL | — |
| **不建议** | manju-laoli-skill | 「包内唯一模型线」Seedance——换模型要重写 53 份规则库的语法契约 | — |
| **不建议** | 3 个 Skill 包（drama-skills / shuohao-skills / manju-laoli） | Skill 包交付的是**提示词与文档**（README 原文：「本包不持有图」），做 SaaS 需要自建全部前后端与生成调度；可作为**内部生产方法论**而非产品底座 | — |

### 4.2 组合方案（可叠加，非二选一）

Skill 包 + 平台可以同时用：把 `drama-skills` 的**连戏锁/锁定词方法论**和 `creator_markdown_check.py` 的跨文档校验思路，借鉴进你 fork 的平台代码里——这是它的真实价值所在（不是当产品底座，而是当**一致性工程的方法论来源**）。

### 4.3 许可风险清单（SaaS 画像）

| 项目 | 商用 | 闭源二开 | SaaS 化 | 关键风险 |
|---|---|---|---|---|
| printfilm / ai-fusion-video / LocalMiniDrama / aid-studio / lumenx / ViMax / drama-skills / manju-laoli / Toonflow(≥v2.0) | ✅ | ✅ | ✅ | — |
| Jellyfish / shuohao-skills（Apache-2.0） | ✅ | ✅ | ✅ | Apache-2.0 含**专利授权与专利报复条款**，商用更稳妥 |
| **Toonflow-app（≤v1.0.7）** | ✅ | ❌ | ❌ | **AGPL-3.0 传染**——必须从 v2.0.x 起步 |
| **生成模型的 ToS（全部项目）** | ⚠️ | — | — | **MIT/Apache 只覆盖代码，不覆盖你生成的画面**。TokenFree / Seedance 等模型的 ToS 是否允许商用与转售，**必须逐家核实** |

> **⚠️ 法律提示（非法律意见）**：MIT/Apache 覆盖的是**代码**。你 SaaS 里生成的画面能否商用，取决于**模型供应商的 ToS**，与项目许可无关。这一条上一轮报告未讲清，对 SaaS 画像是 P0 级。

---

## 五、成本：100 元/月够做什么

### 5.1 README 内嵌报价（各家赞助商自述，**未核实**）

| 来源 | 报价 |
|---|---|
| 秘塔 MiniMax H3（Toonflow / aid-studio / ai-fusion-video / manju-laoli / shuohao-skills 赞助商） | 768P 0.01 元/秒、1080P 0.016 元/秒 |
| 优云智算 H3（Toonflow / aid-studio 赞助商） | 768P 0.08 元/秒 |
| Toonflow 赞助商 | 768P 0.09、2K 0.15 元/秒 |
| LL2（ai-fusion-video 赞助商） | MiniMax-H3 0.05 元/秒（自部署 768P） |

### 5.2 单集成本算式（60 秒成片 / 20 镜头 / 抽卡 3 次）

| 项目 | 金额 |
|---|---|
| 视频生成（0.01 元/秒档） | 60s × 3 次 × 0.01 = **1.8 元** |
| 视频生成（0.08 元/秒档） | 60s × 3 次 × 0.08 = **14.4 元** |
| 视频生成（0.15 元/秒档） | 60s × 3 次 × 0.15 = **27 元** |
| 分镜图 20 张 | 约 1~2 元 |
| TTS 60 秒 | 约 0.1~0.5 元 |
| **单集合计** | **约 3~30 元（差 15 倍）** |

**对你的含义**：100 元/月 ≈ **3~30 集的测试量**。开发期够用，但**必须把生成成本转嫁给终端用户**——这正对应 §2.5 要改的定价逻辑。

> **⚠️ 15 倍差价不能直接比**：0.01 元/秒是否为促销/限分辨率/限时长/限并发？0.08~0.09 是否含赞助商渠道加价？两者是否都含商用授权？**全部待核实**，本报告不作为采购依据。

---

## 六、其他画像的选型（简表）

如果你的画像不是"二次开发卖 SaaS + 会写代码 + 100 元内"：

| 画像 | 首选 | 理由 |
|---|---|---|
| 个人试水 / 不想碰代码 | **LocalMiniDrama**（exe 下载即用，SQLite 本地优先，9 家服务商） | 唯一"下载 exe 双击就能跑"的 |
| 日更做号（1 人） | **Toonflow-app**（≥v2.0，Docker/桌面，270 个已关闭 issue 有真实用户） | 生态最成熟，插件市场可扩展 |
| 工作室量产（多人） | **ai-fusion-video**（11 贡献者，有项目成员/协作角色/画布分享） | 协作能力最完整；或 aid-studio（34 内置 Skill + 并发管理） |
| 企业内网 / 数据不出域 | **LocalMiniDrama**（SQLite + 本地文件，素材不上云） | 本地优先架构 |
| 已在用 Claude Code，想零部署试水 | **drama-skills**（32 releases，有 CI） | Skill 包中工程化最完整 |

---

## 七、V 门对抗审查记录

| 来源 | 条数 | 已采纳修正 |
|---|---|---|
| 选型者视角（真实选型者代理） | 19（7×P0 + 8×P1 + 4×P2/P3） | **6 处**：①分表改为按画像分而非按形态分；②补成本算式（§5.2）；③补"许可仅覆盖代码不覆盖画面"（§4.3）；④补组合方案（§4.2）；⑤补卡点与失败退出点（§7.1）；⑥标注 Toonflow 许可变更史（§2.2） |
| 自我证伪 | 6 | 见 §2.7 全部 6 项（含**推翻自己的形态三分结论**） |
| 证伪者代理 | — | **超时未返回**（运行 4 分 9 秒后取消）。原计划攻击 I-1/I-2/I-3 与 printfilm 推荐；其职责未完成，**本报告的自我证伪强度不足以替代它**——这是已知缺口。 |

### 7.1 卡点与失败退出点（选型者视角建议 + README 推断，**未实测**）

| 步骤 | 最可能卡在哪 | 失败就换 |
|---|---|---|
| 1. 装环境 | Windows 上 Docker / Java / 软链权限；printfilm 需 PG + Redis | 换 LocalMiniDrama（exe 免装） |
| 2. 配 API Key | TokenFree 充值/限流；Seedance 可能需白名单或排队 | 换 ai-fusion-video（5 种协议任选） |
| 3. 第一次生成 | 等 5~20 分钟；跨镜头角色不一致需重抽 | 借鉴 drama-skills 的连戏锁方法论 |
| 4. 想改一处 | printfilm 定价逻辑要改 `charge_fen` 公式；TokenFree 路由要改 BASE_URL | 接受自研计费，换 ai-fusion-video |

### 7.2 未采纳意见及理由

- **选型者要求「同一段剧本跑 60 秒样片对比」**（P0）：**无法完成**——我没有图像/视频生成能力。已在报告首部显著声明"未实测出片质量"，并把可信度降级。
- **选型者要求「先问用途再给建议」**（P0）：**已采纳并执行**——在给出结论前询问了三个问题（目标/折腾度/预算），本报告全部结论针对确认的画像。
- **选型者建议「标注 star 含推广期水分」**（P1）：**部分采纳**——上一轮已撤回刷星指控（无 stargazer 证据），本报告只保留可验证的"watch/star 密度差 14 倍"，不作刷量推断。

---

## 八、结论与下一步

**核心判断（针对二次开发卖 SaaS + 会写代码 + 100 元内）**：

11 个项目全部是宽松许可，**许可不构成障碍**（Toonflow 需注意版本）。真正的分水岭是**收款能力**——仅 printfilm 自带完整链路。选它，接受两处改造：多上游接入 + 定价逻辑加价。

**建议第一步（今晚可做）**：

```bash
git clone https://github.com/yi1108/printfilm.git && cd printfilm
cp deploy/.env.docker.example deploy/.env.docker
# 改 POSTGRES_PASSWORD / SECRET_KEY / ARK_API_KEY，ARK_MOCK=true 可先只看界面
docker compose --env-file deploy/.env.docker up -d
# 访问 http://localhost:8080 注册，http://localhost:8081 进后台
```

然后读 `docs/BILLING.md` 和 `docs/MEDIA_MODEL_STRATEGIES.md`，确认加价逻辑要改哪几处。

**待补充（本次未覆盖，必须做）**：
1. **实测出片质量**——用同一段 200 字剧本在 printfilm 和 ai-fusion-video 各跑 60 秒样片，对比关键帧
2. 核实模型供应商 ToS 是否允许商用与转售（**SaaS 画像的 P0**）
3. 核实 15 倍成本差异的成因（促销/分辨率/并发/商用授权）
4. 补跑证伪者审查（本轮超时未完成）

---

## 附：数据采集方法

> 2026-12-09 采集的 README 原文与 API 响应曾放在 `.temp/exports/20261209-manju-github-survey/`。该目录属于不入库的任务中间产物，按保留期清理，不是本报告的长期附件；截至 2026-12-10 尚未清理，但不保证后续可用。以下实时命令用于重新核验当前上游内容，不能精确复原 2026-12-09 的快照。

```bash
# 重新采集当前数据（结果请写入新的临时目录，勿覆盖历史结论）
#   readme/*.md  compare11.json  tree-aid.json  tree-laoli.json  detail.json  license.json
# 实时核验命令
curl -s "https://raw.githubusercontent.com/<repo>/HEAD/README.md"          # 能力维度一手来源
curl -s "https://api.github.com/repos/<repo>/git/trees/HEAD?recursive=1"   # 文件数/目录结构核验
curl -s "https://api.github.com/repos/<repo>/commits?per_page=5"           # 主力贡献者活跃度
curl -s "https://raw.githubusercontent.com/yi1108/printfilm/HEAD/docs/BILLING.md"  # 计费原文
```

**口径说明**：Stars/Forks 取 `repos` 接口；贡献者数与 Commits 数取分页 `Link` 头末页页码；已关闭 Issue 数取 `search/issues?q=repo:X+type:issue+state:closed` 的 `total_count`；文件数与目录结构取 `git/trees?recursive=1`（核对 `truncated` 字段）；**许可以 `raw.githubusercontent.com` 原文为准，不采用 API 的 `license.spdx_id`（存在误判）**。未认证 API 额度 60 次/小时。
