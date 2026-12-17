---
type: Report
id: "retro-20261216-meoo-vibe-video-playbook-wiki"
title: "Meoo 官方 Vibe 视频指南站的知识沉淀复盘：三路径选路、11 条提示词库与内容绑定模板"
scenario: knowledge
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261216-miaowu-vibe-video-playbook
scope: project
status: archived
topic: meoo-vibe-video-playbook
date: "2026-12-16"
source: "事件：对 Meoo 官方活动教程站「Vibe 视频指南」（https://wgtj69pe2czx.events.meoo.com/，页脚标注内容更新 2026.11.17）执行「全面学习+洞察」任务；采集 5 条渲染路由 + 站点 SPA bundle 内嵌教程原稿（20,022 字符）与提示词/案例/FAQ 数据数组，落盘为 OKF v0.2 知识包（64 条编号事实、20 项 P0 核验 15✅/3⚠️/2❌、5 条四元组洞察、12 条构造物、7 篇概念教程 + 3 篇 reference + 洞察/模式/日志），并萃取原生 Skill content-binding-prompt-template。任务：以七概念方法论编排执行 R→I→E→V→C、导出本报告。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-meoo-vibe-video-playbook-20261216.toml"
---

# Meoo 官方 Vibe 视频指南站的知识沉淀复盘：三路径选路、11 条提示词库与内容绑定模板

## 执行摘要

任务范围：从用户给出的官方活动教程站 `https://wgtj69pe2czx.events.meoo.com/`（标题「Vibe 视频指南」/「一句话制作 Vibe 知识视频」）出发，到 OKF v0.2 知识包 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/`（16 个文件）落盘，到萃取原生 Skill `content-binding-prompt-template` 并完成四处登记、导出本报告的完整闭环。

本次产出 **64 条编号事实**（页面事实 16 / 站点与内嵌原稿主张 48，含 1 条 derived 规格互锁）、**20 项 P0 核验（15 ✅ / 3 ⚠️ / 2 ❌）**、**5 条四元组洞察（I1–I5）**、**12 条构造物（T-001–T-012）**、**4 条脱平台迁移实践（M1–M4）**、**1 个可复用模式「内容绑定提示词」**、**1 个原生 Skill（v1.0.0，质量门 100/100）**。

> **核心结论**：这个站最容易复述的是「三条路径 + 11 条提示词」，最值得拿走的却是三件藏在页面细节里的事——① **长提示词是为稳定，不是为复制**：`product` 提示词 7,439 字符自居「固定执行文档」，把所有可变内容提成 48 个 `{{字段名}}`（F-040、F-048），并配 5 条绑定规则（同名取值、递归展开、全局一致、不泄露、缺失/循环先问（F-049）与「只换内容不改规格」（F-050）——换产品只换内容文档，不改结构（T-005、T-006、模式「内容绑定提示词」）；② **能力路由靠关键词**：提示词包含「知识短片 / 知识科普 / 角色故事 / 演示短片」任一关键词即可触发「Meoo 专属 Vibe 视频技能」（F-024），首句因此成了固定槽位（T-002）；③ **录制/格式是独立交付链**：FAQ 明确「只把 `.webm` 改名为 `.mp4` 不会转换视频格式」「播放有声音不代表导出文件一定有声音」（F-061、F-062），提示词把 `Canvas.captureStream` + `MediaRecorder`、音轨录入与「不含网页按钮」写进要求（F-039）。站点无成本数字、无效果成功率、提示词未实跑；「极致模式」与 `Kimi K3.1 Pro` 经 2026-12-16 官方文档补验（核验项 5 ✅），「关键词触发」「录制导出」仍只作站点教程口径或提示词要求（核验项 6–7 ⚠️、17–18 ❌）——所以本束 `status: flagged`。

> **为什么把「站点教程口径」与「官方文档口径」分开写？** 站点页脚自述「教程依据提供的 Meoo 文档整理」，但文档里能回查的功能名字与站点教程里的推荐措辞并不等价；把两者混写，读者就会把「推荐组合（模型/模式）当成效果承诺」，或把提示词里的 `captureStream` 要求当成平台内置能力。

方法论链路：场景 4 知识沉淀（「全面学习+洞察」+「生成 OKF Wiki 教程」+「萃取可复用 skills」+「导出报告」），链路 `R → I → E → V → C`，`depth=standard`。

> 本报告所有数字均为 **2026-12-16 现跑快照**。站点事实冻结在采集时点（`stale_after` 2027-05-17）；口径与具体平台解耦。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述。完整台账见知识包 [references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/references/source-ledger.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact` | 16 | F-001–F-016 | 页面标题/导航/徽标/四板块/6 精选案例、Vite SPA 与运行时标题、7 路由公开可抓取、页脚声明（内容更新 2026.11.17）、内嵌教程原稿 20,022 字符与本地素材引用、教程免责与 CTA 链接、JS 数据数组计数（11 提示词 / 11 案例 / 6 FAQ）、FAQ 双版本、录制格式 5 mp4 / 6 webm、凭证样式链接、视觉参考与外链域名 |
| `site_claim` | 47 | F-017–F-064（除 F-055） | 什么是 Vibe 视频 7（F-017–F-023）+ 三路径与关键词触发 13（F-024–F-036）+ 提示词库详目与规格 11（F-037–F-047）+ 内容绑定模板 7（F-048–F-054）+ 案例库 4（F-056–F-059）+ 录制 FAQ 5（F-060–F-064） |
| `derived` | 1 | F-055 | 规格互锁样例：38 秒 × 30fps = 1140 帧（提示词自证）；30 秒 × 60fps = 1800 帧（本束计算并标注）；128 BPM → 每拍 0.46875 秒、每四拍 1.875 秒（提示词自证） |
| **合计** | **64** | F-001–F-064 | 单源同源（官方活动子域 + 其前端产物），提示词未实跑 |

**信源清单**：`S1` 首页；`S2` 制作教程三路径（`#/learn/direct` / `reference` / `materials`）；`S3` 提示词库（11 条）；`S4` 案例灵感（11 个）；`S5` 常见问题（6 问）；`S6` 站点 SPA bundle（`assets/index-BULwunMe.js`，内含 20,022 字符教程原稿与三组数据数组）；`S7` 官方文档入口 `docs.meoo.com`（仅页面挂接，本轮未重新逐页核验，能力口径沿用 `S8` 的 2026-12-16 核验）；`S8` 同主题微信文章版知识包 `miaowu-vibe-video-guide`（对照，不重复计事实）；`S9` 平台首页 `meoo.com`（仅记录按钮指向）。

关键事实抽样：

| 编号 | 事实 |
|---|---|
| F-001–F-008 | 主标题「一句话制作 Vibe 知识视频」/ 眉题「THE MEOO VIBE VIDEO GUIDE」；导航四入口 +「申请专属积分」；徽标「中文对话 / 创作提示词一键复制 / 支持录制导出」；四板块叙事（THE IDEA → GET INSPIRED → MAKE YOUR FIRST VIDEO → COPY & CREATE）；6 精选案例；Vite SPA `assets/index-BULwunMe.js`，`document.title` = 「Meoo Vibe 视频制作教程 · 让想法动起来」；7 路由无登录墙；页脚「教程依据提供的 Meoo 文档整理 · 内容更新：2026.11.17 · 案例版权归原作者所有」 |
| F-009–F-016 | 内嵌教程原稿 20,022 字符；引用 `钉钉录屏_2026-11-16 222504.mp4` 与 3 张步骤截图 → 渲染为 1:18 演示；「不会直接发起收费生成」；数据数组 11/11/6 与分类 8/2/1；FAQ 6 问与内嵌 3 问并存；录制格式 5 `.mp4`（rocket/blackhole/moon/roadster/water）/ 6 `.webm`；logo 与 Word 模板链接带 `auth_key`（本束不复制完整 URL）；2 张视觉参考 PNG + 外链域名分布 |
| F-022–F-033 | 三路径（direct / reference / materials）；Step1 统一「网页应用模块 + `Kimi K3.1 Pro`（教程推荐模型）+ 极致模式」；4 个触发关键词；写法 A 自由发挥 / 写法 B 明确分镜；48 字段文档与两张视觉参考；参考视频「自来水厂工作原理」2min（B 站 `BV1E93s6YET8`）；路径 A 先片后素材 / 路径 B 先素材后片（3 步，明确「背景音乐一同录入」）；1:18 演示录屏；预览与导出收尾提示 |
| F-035–F-045 | 11 条提示词矩阵（direct 4 / reference 2 / materials 5）；字符数：`llm` 225、`blackhole` 268、`rocket` 1,027、`festival` 3,389、`product` 7,439、`goosebumps` 1,117、`enhance` 45、`birthday` 226（其余 3 条页面未标注）；`rocket` 45 秒 / 60fps / 6 段 / Three.js；`festival` 30 秒 / 128 BPM / 8 场 / captureStream + MediaRecorder / `meoo-live-30s.webm`；`product` 38 秒 / 30fps / 1140 帧 / 11 镜 / 9 色板 / ≥85% 近白 / 约 120 BPM |
| F-048–F-055 | 48 字段清单（6 组 11/3/9/7/7/11）；5 条绑定规则；替换只改内容不改规格；禁止添加未经验证数字/客户 Logo/真实网址/二维码/商业承诺；交付 5 项 + 可编辑网页界面要求；11 镜分镜表；规格互锁 |
| F-056–F-064 | 11 案例分类 8/2/1 与技术标签；「原站限制网页嵌入」声明；FAQ 三节点流程与录制提示、音频缺失三查、适用边界 |

## 2. 洞察（I 阶段）：5 条四元组（I1–I5）

| # | 洞察 | 反常识点 | 证据 |
|:--:|---|---|---|
| I1 | 关键词是能力路由：先让系统认出「你要做哪种视频」 | 第一条「提示词规范」不是写分镜，而是写对触发器词 | F-024、F-036–F-041；T-002 |
| I2 | 选路要显式前置：三路径对应三类「材料准备度」 | 教程把「先选一个简单主题」放在三路径入口前，建议从最轻的 direct 开始 | F-022–F-023、F-029–F-030；T-001、T-008 |
| I3 | 固定提示词 × 内容文档 = 内容合同，不只是模板变量 | 最长的提示词（7,439 字符）反而最不需要改——可变内容全交给 48 字段文档 | F-040、F-048–F-053；T-005、T-006 |
| I4 | 录制/格式是独立交付链，不是视频生成的附属 | 「播放时有声音」不等于「导出的文件有声音」；`.webm` 改后缀不叫转码 | F-039、F-052、F-060–F-062；T-009 |
| I5 | 11 个案例是三维参照（类型/技术/格式），不是能力证明 | 知识科普占 8 个——这个教程站的真主场是知识科普 | F-014、F-056–F-059、F-064；T-012 |

迁移层剥离出 4 条脱平台实践（M1 内容绑定提示词 / M2 选路决策 / M3 首句槽位化 / M4 录制交付检核），逐条通过「去掉 Meoo 后是否仍成立」检验（详见 [knowledge-map.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/references/knowledge-map.md) §3）。

## 3. 萃取（E 阶段）

### 3.1 知识包构造物（T-001–T-012）

三路径选路表、关键词触发表、写法选择表、提示词分类矩阵、内容绑定契约、48 字段清单、规格互锁表、素材先后序决策表、录制导出检核表、证据分层表、授权与安全红线表、案例观察法表。**新增的是判据、模板、边界与清单，不是新事实。**

### 3.2 模式：「内容绑定提示词」（L1-draft）

- **一句话**：不要把产品名、标题、CTA 写死在提示词里；把稳定层（规格/分镜/视觉/声音/交付/验收）留在固定正文，把可变层（产品身份、素材描述、页面文案、词条、标题与 CTA）提成 `{{字段名}}`，另配一份同名内容文档，再写 5 条绑定规则——换产品只换文档。
- **五步**：冻结稳定层 → 抽可变层为 `{{字段名}}` 并按 6 组归类 → 写 5 条绑定规则（同名取值/递归展开/全局一致/不泄露/缺失先问）→ 建并填同名内容文档 → 双文件交付与验收（详见 [patterns.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/patterns.md)）。
- **五条反模式**：只喊变量不写规则 / 规格与内容混写 / 一份文档塞多个产品 / 字段遗漏不做反查 / 把固定提示词当效果保证。
- **成熟度**：L1-draft，单案例待验证；提示词未实跑，不把「提示词要求」当平台承诺。

### 3.3 原生 Skill：`content-binding-prompt-template`（v1.0.0，质量门 100/100）

**为什么萃取「内容绑定提示词模板」而不是复刻同主题提示词技能？** 落盘前做去重检索：共享工作树中已有 `vibe-video-prompt-design`（分镜契约、三档输入、五段骨架、模板变量绑定 4 条）与 `remix-video-prompt-design`（参考绑定四件套、分时段四防），另有 `docx-template-report`（模板驱动报告生成）与 `batch-spec-anchor-gate`（同构单元一致性锚点）。覆盖对照：

| 已有技能 | 覆盖 | 本技能不同点 |
|---|---|---|
| `vibe-video-prompt-design` | 视频提示词契约：三档输入、五段骨架、分镜验收 | 本技能不管分镜怎么写，只管「同一套结构如何跨产品复用」的稳定层/可变层拆分与字段绑定契约 |
| `remix-video-prompt-design` | 参考绑定四件套、分时段四防负向清单 | 面向二创跟跳/换装；本技能面向「固定模板 + 内容文档」的可换内容生产 |
| `docx-template-report` | 文档模板占位渲染与产物校验 | 面向 docx 生成链；本技能面向自然语言提示词与内容文档之间的绑定规则（同名取值、递归、缺失先问） |
| `batch-spec-anchor-gate` | 同构批次的一致性锚点与自建校验器 | 本技能不止锚点，含五步拆分与 5 条绑定规则及其验收 |

- **形态**：纯文档 SOP（`writes-state: false`，无 scripts），六步流程（判适用 → 冻结稳定层 → 抽字段层 → 写 5 条绑定规则 → 建并填同名内容文档 → 双文件交付与验收），含决策树、6 条检验标准、5 条反模式、8 条 Gotchas、7 类错误处理、14 项安全检查清单、3 条 Why 解释。
- **质量门**：`check-skill-quality.py --path .agents/skills/content-binding-prompt-template --score --threshold 100` → **100/100**；`check-skill-registration.py` → `count_drift=0，cross_surface=0，unregistered_native=0，toml_drift=0，orphan_mirror=0，changelog_missing=0`。
- **四处登记**：`.agents/skills/README.md`（完整 Skill 110→111 + 表行）、`.agents/contract/capability-registry/02-skills.md`（同分类 110→111 + 表行）、`.agents/skills/CHANGELOG.md`（v1.139）、`.meta/toml/.agents/skills/content-binding-prompt-template/SKILL.toml`（五字段镜像）。

## 4. 对抗审查（V 阶段）

四视角（魔鬼代言人 / 新人 / 老板 / 未来）× 6 次攻击，采纳 4 条修正、2 条说明：

| # | 视角 | 攻击 | 处置 |
|:--:|---|---|---|
| 1 | 魔鬼代言人 | 同一活动主题已有 `miaowu-vibe-video-guide`（微信文章版），再建一束是不是重复造轮子？ | **采纳**：明确分工（文章版管骨架/成本/过期条款，站点版管页面地图、三路径步骤、11 条提示词全文、48 字段与 11 镜、11 案例与 FAQ）；不重复计事实、不引用兄弟束成本数字 |
| 2 | 新人 | 站点说的「极致模式」「关键词触发专属技能」「支持录制导出」能当官方功能写吗？ | **采纳**：降级为站点教程口径或提示词要求（核验项 5–7 ⚠️），index 顶部与 00-overview 置顶单源/口径提示；2026-12-16 官方文档补验：极致模式见 `guides/choose-model`（项 5 升 ✅），关键词触发与录制导出未命中（6–7 仍 ⚠️） |
| 3 | 老板 | 「跟着做就能出片」吗？要花多少积分？ | **部分采纳**：站点无任何成本/积分/耗时/成功率数据；核验项 16 确认缺失、项 17–18 判 ❌；不承诺、不给预算、不设 `examples/` |
| 4 | 未来 | 站点内容更新 2026.11.17，模型名与页面入口会变 | **采纳**：`stale_after: 2027-05-17`；复核触发项 6–8（5 已于 2026-12-16 官方文档补验）；写明「模型名称与入口以秒悟当前界面为准」 |
| 5 | 魔鬼代言人 | 11 条提示词与 11 个案例是你实跑的吗？ | **采纳**：明确未实跑；不把提示词当实测示例；`examples/` 两问判定皆否 |
| 6 | 事实批判 | 48 字段、5 条绑定规则、规格互锁数字都对吗？ | **采纳**：机械复核 48 字段唯一、5 条规则逐条对照、38×30=1140、128 BPM 换算；30×60=1800 标为本束计算（F-055）；6 组字段计数 11/3/9/7/7/11=48 |

**20 项 P0 核验结果：15 ✅ / 3 ⚠️ / 2 ❌**（其中项 5 与项 8 于 2026-12-16 补验；详见 [verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/references/verification.md)）：

- ✅ 项 1–4、9、10：可访问性与 7 路由、标题/来源/更新日期三要素、页面体量与数据数组一致、F 编号忠实度、录制格式字段与页面双通道、FAQ 双版本并存；
- ✅ 项 5（2026-12-16 补验）：官方文档 docs.meoo.com 全量 81 页检索，`guides/choose-model` 命中「极致模式」（生成模式：快速/适中/极致）、`features/models` 收录 `Kimi K3.1 Pro`；教程推荐组合不等于效果承诺；
- ✅ 项 8（2026-12-16 补验）：11 个原作品外链逐条请求均返回 HTTP 200（8 个标题与案例主题一致、3 个为 SPA 占位 title）；仅证明链路可达；
- ⚠️ 项 6–7、15：关键词触发专属技能/录制导出仅站点+提示词口径（6–7）、授权为站点自述（15）；
- ✅ 项 11–14、16、19、20：48 字段计数、绑定规则 5 条、规格互锁重算、凭证链接红线、成本信息缺失确认、同库边界、案例版权边界；
- ❌ 项 17–18：无效果/成功率/第三方评测数据；无工程源码/实跑记录（不设 `examples/`）→ `status: flagged`。

## 5. 质量门

| 门 | 判定 | 依据 |
|---|---|---|
| G1 事实层 | ✅ | 64 条 F 编号连续无跳号，正文不混入因果推断；页面事实与站点主张分型；每条可回指渲染页/内嵌原稿/数据数组 |
| G2 洞察层 | ✅ | 5 条四元组洞察（现象/根因（推断）/影响/行动/反常识），现象只引 F 编号，根因标注「推断」 |
| G3 模式层 | ✅ | 模式「内容绑定提示词」含适用边界、触发信号、五步做法、6 条检验标准、5 反模式、6 陷阱、迁移验证、L1-draft 标签 |
| G4 原子化层 | ✅ | 16 个知识包文件 + 1 个技能 + 1 份报告 + 1 份 TOML 镜像 + 索引/登记面；报告与技能均可独立验证 |
| V 对抗审查 | ✅ | 6 次攻击采纳 4 条 + 2 条说明；20 项 P0 核验 15✅3⚠️2❌（含官方文档与外链补验）；flagged 触发条件与复核点已写入 |
| Skill 质量门 | ✅ 100/100 | `check-skill-quality.py --path .agents/skills/content-binding-prompt-template --score --threshold 100` → 100 |
| Skill 登记检查 | ✅ | `check-skill-registration.py` → `count_drift=0，cross_surface=0，unregistered_native=0，toml_missing_native=0，toml_drift=0，orphan_mirror=0，changelog_missing=0` |
| 子模块门禁 | ✅ 全通过 | `check-bundles-index.py`（9 域 / 65 组 / 788 束五面一致）、`check-toctrees.py`（全部引用有效、所有文档可达）、`check-utf8.py`（14,199 文件）、`check-asset-baseline.py`（含 `--self-test`） |
| 门禁误判修复 | ✅ | `check-asset-baseline.py` 的 forbidden 匹配由「全文数字拼接子串」改为「独立数字 token 边界匹配」并补自检探针——`19 组 | 337 | 337 束` 拼接出的 `19337337` 不再被误判为引用旧快照值 `9337`（自检 20 项 PASS + 主校验 PASS） |

## 6. 未闭合项与边界

1. **提示词未实跑**（核验项 17–18 ❌）：11 条提示词与 3 路径步骤均未在本轮执行，无效果、成功率、耗时与成本数据；不设 `examples/`。
2. **站点无成本/积分数字**：全文仅有「本页是教程，不会直接发起收费生成」与「申请专属积分」入口；需要成本口径请查同主题微信文章版束，不能当作本束事实。
3. **能力口径分层**：「极致模式」与 `Kimi K3.1 Pro` 已见 2026-12-16 官方文档（`guides/choose-model`、`features/models`，核验项 5 ✅）；「关键词触发 Meoo 专属 Vibe 视频技能」「录制导出 / `Canvas.captureStream` + `MediaRecorder`」仍为站点教程口径或提示词要求（核验项 6–7 ⚠️），未在官方文档命中（二轮复核 81 页 + 站外检索：`features/skills` 仅见上传/配置技能、`features/asset-center` 仅见素材视频生成）。
4. **11 个原作品外链已逐条核验**（核验项 8 ✅，2026-12-16）：11/11 返回 HTTP 200（3 个为 SPA 占位标题）；仅证明链路可达，不构成内容完整、性能或授权背书；案例版权归原作者所有，不复制作品。
5. **授权为站点自述**（核验项 15 ⚠️）：音乐、照片、儿童肖像、Logo 与参考视频需使用者自证授权；站点已移除临时音乐链接。2026-12-16 复核官方用户协议 `/legal/terms-of-service` 4.2/4.2.2 佐证「应用归用户所有、内容须原创或已获合法授权、发布后许可平台及其他用户使用」，但活动「投稿即授权二次传播」仍无独立文件（维持 ⚠️）。
6. **站点为 SPA**：原始 HTML 的 `<title>` 为占位 `meoo-app-name`；站点内容依赖运行时与 bundle 数据，抓取时以渲染页 + bundle 数据双取。
7. **共享工作树并发改动**：同组子模块存在并行会话的在途未提交内容（如 `miaowu-treasure-tool-awards` 束的 `log.md`/`patterns.md`），本束未修改、未回退、未纳入本束改动；共享索引按目录树地面真值同步（788 束，含他束）。
8. **门禁脚本改动**：`check-asset-baseline.py` 的最小修复属于本次改动的一部分（独立文件），需与 `doc/bundles/index.md` 计数改动一起提交才能让 `pages.yml` CI 保持绿；`--self-test` 已覆盖新增探针。

## 7. 产出清单

| 产出 | 路径 | 说明 |
|---|---|---|
| OKF 知识包（16 文件） | [miaowu-vibe-video-playbook/index.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/index.md) | 入口/洞察/模式/日志 4 + 概念 8（含索引）+ 参考 4（含索引），共 16 个 |
| 信源台账 | [references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/references/source-ledger.md) | S1–S9、F-001–F-064、T-001–T-012 |
| 核验记录 | [references/verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/references/verification.md) | 20 项 P0（15✅3⚠️2❌）与复核触发条件 |
| 知识地图 | [references/knowledge-map.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/references/knowledge-map.md) | 三层地图、I1–I5、M1–M4、examples 两问判定（否） |
| 洞察 | [insights.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/insights.md) | I1–I5 五条四元组 |
| 模式 | [patterns.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook/patterns.md) | 「内容绑定提示词」L1-draft |
| 原生 Skill | [.agents/skills/content-binding-prompt-template/SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/content-binding-prompt-template/SKILL.md) | 六步流程，质量门 100/100，v1.0.0 |
| 报告 TOML 镜像 | [retrospective-meoo-vibe-video-playbook-20261216.toml](https://github.com/xinetzone/SpecWeave/blob/main/.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-meoo-vibe-video-playbook-20261216.toml) | 五字段镜像（含 bindings） |

**共享登记面同步**：`miaowu/index.md`（描述 + bullet + toctree）、上级索引与全库计数（`jishu/index.md`、`jishu/ai/index.md`、`jishu/ai/ecosystems/index.md`、`doc/bundles/index.md`、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`）按目录树地面真值同步；报告登记（`knowledge-content/README.md` 与 `index.md`）；Skill 四处登记 + TOML 镜像；`check-asset-baseline.py` 误判修复 + 自检探针。

## 8. 复核触发条件

- 站点内容更新日期变化（当前 2026.11.17）或路由、提示词、案例、FAQ 条数变化；
- Meoo 官方文档新增「Vibe 视频技能」「录制导出」条目，或 `Kimi K3.1 Pro` /「极致模式」口径变化（极致模式 2026-12-16 已在 `guides/choose-model` 命中）；
- 11 条提示词出现实跑记录、成本/积分或成功率数据；
- 11 个原作品外链改版、失效或需复核可用性（2026-12-16 首次核验 11/11 HTTP 200）；
- `stale_after: 2027-05-17` 前安排复核（优先项 6、7）。

## 9. 口径声明

本报告所有「支持 / 提供 / 可」类陈述均以取证日（2026-12-16）的官方活动教程站渲染页与站点 SPA bundle 为准；本束为**文档级知识沉淀**，不构成平台效果承诺、成功率保证或成本测算。官方文档口径（`Kimi K3.1 Pro` / 极致模式）与站点教程口径（关键词触发 / 录制导出）分层记录，公众号文章版的成本单源不跨束引用。
