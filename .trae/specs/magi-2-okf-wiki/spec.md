# MAGI-2 博文 → OKF Wiki 教程知识包 - 需求规格（PRD）

## Overview

- **Summary**：用户以 `/七概念` 触发，指定微信公众号文章《AI视频模型也终于迎来了斩杀线，它的名字，叫MAGI-2。》（数字生命卡兹克，2026-11-25 07:56）并要求「生成 OKF wiki 教程」。按 `blog-article-to-okf-wiki` 七阶段工作流（预检 → R → I → E → V → C）与 `seven-concepts` 知识沉淀链路（R→I→E→V→C），在 `projects/awesome-okf-xs/doc/bundles/jishu/ai/models/magi-2/` 新建一个模型能力型 OKF v0.2 bundle（5 篇 concepts + 4 份 references + 各级 index/log），并接入 models / ai / jishu / 总索引四级计数。
- **Purpose**：把一篇自媒体首发测评，升级为「规格可溯源、口径可区分、边界可复用」的视频模型知识包——重点解决博文类信源三大固有风险：作者观点与官方规格交织、厂商自宣成效数字被当事实、价格与榜单时效快速过期。
- **Target Users**：想判断「MAGI-2 值不值得接入」的 AI 视频创作者与产品/技术选型者；想理解 480B 稀疏 MoE 视频模型为何能同时做长时长、多模态参考与低价的工程读者。

## Goals

- G1：在 `jishu/ai/models/magi-2/` 产出符合 OKF v0.2 的完整 bundle（frontmatter、三层目录、toctree、log）。
- G2：全部具体声明（参数、时长、素材数、价格、榜单、开源计划、发布日期）登记 F 编号，并附官方或独立权威信源；作者主观判断显式标注 `author_claim`。
- G3：P0 逐项核验，重点过「勘误四张清单」——日期/版本表、成效数字溯源表、口径对照表（刊例价 vs 积分/年卡折算）、引文逐字核对表。
- G4：操作可复现性两问判定并记录；判定不通过则不设 `examples/`，避免伪结构。
- G5：与既有束互链：`libtv-shortdrama`（分发平台）、`odyssey3`（同期视频/世界模型）、`jishu/ai/models/index`、`doubao-seedream-5-5` 所在主题簇按需单向引用。
- G6：完成四级索引计数同步（models 12→13、ai 315→316、jishu 559→560、total 757→758）并通过机械门禁等效验证。

## Non-Goals

- N1：不复现作者的任何视频 case（不调用 LibTV/VidMuse/API，不消耗额度），所有效果描述按「作者实测观察」口径引用。
- N2：不评价 MAGI-2 与 Seedance 2.5 的绝对优劣——只呈现作者判断、官方自宣指标与第三方榜单口径三者的差异。
- N3：不做 API 接入教程（平台定价页 `platform.sand.ai` 被 WAF 拦截，参数/计费细节无法核实），因此不设 examples/。
- N4：不执行任何 `git commit` / `git push`（主仓与 `projects/awesome-okf-xs` 子模块均不提交），完成后由用户决定。
- N5：不修改 `jishu/ai/frameworks/ai-agent/doubao-*`、`libtv-shortdrama` 等既有束的任何正文，只做单向引用。

## Background & Context

- **信源**：`https://mp.weixin.qq.com/s/JkZM9s6tC_Wz5MKeYcccxw`（公开可访问，无 `share?code=`/`token=` 访问控制参数 → 公开内容，标准工作流）。
- **信源形态**：科技自媒体首发测评（作者一手实测 + 官方参数转述 + 厂商自宣混合），属「厂商自宣 + 作者实测」复合信源，成效数字默认 P0。
- **官方核验源**：`sand.ai/blog/magi-2/`（2026-11-24）、`sand.ai/blog/magi-2-preview/`（2026-08-05）、`sand.ai/research`、`sand.ai/`、`github.com/SandAI-org`。
- **分发渠道核验源**：`libtv.com`（首页「MAGI-2 独家首发·低至 12 积分/秒」）、LibTV 官方 B 站视频（「LibTV × SandAI 独家首发」，含「抽卡成功率超 90%」「最多 20 份图/视/音素材」）。
- **受限信源**：`platform.sand.ai`（WAF 405）、`vidmuse.ai/en/magi-2`（Cloudflare 403）、`artificialanalysis.ai` 榜单（客户端渲染，正文不可抓取）——一律标注「未直接核验」，禁止硬编结论。
- **归属依据**：`jishu/ai/models/` 已容纳 odyssey3（世界模型）、mainecoon（实时音视频基础模型）、audiox-turbo（音频生成）、minit2i（文生图）等同性质「模型能力」束，MAGI-2 作为 480B 原生音视频视频生成模型直接落此组；单篇博文不新建分组。

## Functional Requirements

- **FR-1（束结构）**：`magi-2/` 含根 `index.md`（`okf_version: "0.2"` + `type: bundle`）、`log.md`、`concepts/`（00~05 共 6 篇含 index）、`references/`（article-source / verification / knowledge-map + index）。不设 `examples/`。
- **FR-2（信源先行）**：E 阶段先落 `references/`，再写 `concepts/`，各级 `index.md` 最后写；所有正文声明以 F 编号回指。
- **FR-3（内容主线）**：00 概览（发布事实与定位）→ 01 架构（多流/单流、Multi-Head Latent MoE、Head Parallel、训练栈）→ 02 能力（30s/1080p/20 素材/时间线/编辑）→ 03 涌现与边界（数独、叙事补全、跨语翻译、对齐税、官方局限）→ 04 提示词工程（作者 7 个 case 的结构化拆解，标注「非官方教程」）→ 05 市场与定价（0.5 元/秒、LibTV 独家、VidMuse、开源计划、竞争格局）。
- **FR-4（事实与核验）**：`references/article-source.md` 与 spec `facts.md` 双份 F 编号一致；`references/verification.md` 给出核验总表 + 勘误 + 口径注意事项。
- **FR-5（导航与计数）**：`models/index.md` 加表格行 + toctree + 计数 12→13；`ai/index.md` 计数 315→316 与描述；`jishu/index.md` ai 行描述；`bundles/index.md` total 757→758、jishu 559→560、ai 315→316。
- **FR-6（验证）**：手写等效门禁——UTF-8 严格解码、双份 F 编号正则比对、三级 toctree 条目 Test-Path、相对链接全可达、敏感路径零出现、frontmatter 完整。

## Non-Functional Requirements

- **NFR-1（零虚构）**：不出现 facts 之外的数字/模型名/URL；无法核验的一律标 `single-source` 或「未直接核验」。
- **NFR-2（口径分层）**：官方规格（verified）、厂商自宣（self-reported）、作者实测（author observation）、第三方媒体转述（media-reported）四层不得混写。
- **NFR-3（时效）**：价格、榜单、开源状态为高漂移信息，`stale_after: 2027-01-31`，index 顶部设时效提示。
- **NFR-4（可维护）**：所有相对链接用 Markdown 相对路径，禁止 `file:///` 与本地绝对路径。

## Acceptance Criteria

- AC-1：bundle 目录结构、frontmatter、toctree 全部合规，`models/index.md` 表格行数 = toctree 条目数 = 实际束数 = 13。
- AC-2：`facts.md` 与 `article-source.md` F 编号集合完全相等且连续。
- AC-3：verification 至少覆盖 10 项 P0，其中「0.5 元/秒」「LibTV 独家」「开源计划」「480B/30s/20 素材」必须有官方或官方渠道证据。
- AC-4：全部 `single-source` 决策在正文有对应措辞，不出现「已证实」式表述。
- AC-5：四级计数同步，机械门禁 6 项全过。
