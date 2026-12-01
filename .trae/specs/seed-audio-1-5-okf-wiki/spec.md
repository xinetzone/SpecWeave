# Seed Audio 1.5 博文 → OKF Wiki 教程知识包 - 需求规格（PRD）

## Overview

- **Summary**：用户以 `@scene#47:创作文档 + @skill:seven-concepts-cmd + @scene#50:深度研究` 触发，指定微信公众号文章《Seed Audio 1.5：看懂画面，更懂配音》（火山引擎，2026-11-30 15:04）并要求「全面洞察 + 学习，生成 OKF wiki 教程到 `projects/awesome-okf-xs/doc/bundles` 恰当位置」。按 `blog-article-to-okf-wiki` 七阶段工作流（预检 → R → I → E → V → C）与 `seven-concepts` 知识沉淀链路（R→I→E→V→C），在 `jishu/ai/models/seed-audio-1-5/` 新建模型能力型 OKF v0.2 bundle（8 篇 concepts + 4 份 references + 各级 index/log），并接入 models / ai / jishu / 总索引 / README / 站点首页六级计数。
- **Purpose**：把一篇厂商产品发布稿升级为「规格可溯源、口径可区分、边界可复用」的音频模型知识包。本文信源属**厂商自宣**（火山引擎官方公众号 + 字节 Seed 官方博客同源同文），成效数字全部默认 P0，且大部分**只有厂商单源**——知识包的核心价值不在于转述参数，而在于把「官方声称」与「当前真实可调用能力」分开：官方文档截至 2026-12-01 仍只列 `seed-audio-1.0`，1.5 的 API 尚在上线窗口内。
- **Target Users**：想判断「Seed Audio 1.5 能否接进现有音视频流水线」的影视/广告/有声书后期与工具平台开发者；想理解「统一条件空间 + 指令级分轨 + 全要素时间戳」为何是音频生成范式变化的算法与产品读者。

## Goals

- G1：在 `jishu/ai/models/seed-audio-1-5/` 产出符合 OKF v0.2 的完整 bundle（frontmatter、三层目录、toctree、log）。
- G2：全部具体声明（时长、参考数、语种数、分轨、评测数字、定价、上线时点）登记 F 编号，附官方或第三方信源。
- G3：P0 逐项核验，重点过勘误四张清单——日期/版本表（1.0 与 1.5 发布日、API 上线时点）、成效数字溯源表（可用率/CMOS/MOS 仅厂商自述）、口径对照表（30 个 vs 30 多个语种；1.5 的 6 参考/6 分钟 vs 现行 1.0 API 的 3 参考/120 秒）、引文逐字核对表（客户引语、ElevenLabs 对比数字）。
- G4：操作可复现性两问判定并记录；判定不通过则不设 `examples/`，避免伪结构。
- G5：与既有束互链：`audiox-turbo`（开源 Anything-to-Audio 对照）、`magi-2`（原生音视频路线对照）、`mainecoon`（实时音视频）、`libtv-shortdrama`（分发平台）。
- G6：完成六级计数同步（models 13→14、ai 317→318、jishu 561→562、total 759→760、README 757→760、doc/index.md 757→760）并通过手动等效门禁。

## Non-Goals

- N1：不复现任何音频/视频 case（不调用方舟、fal、即梦、剪映接口，不消耗额度），效果描述一律按「厂商/客户自述」口径引用。
- N2：不做 1.5 的 API 接入教程——官方 API 文档截至 2026-12-01 仍只列 `seed-audio-1.0`，1.5 参数未公开；因此不设 `examples/`，接口章节只呈现**已存在的 1.0 契约**并标注「非 1.5 口径」。
- N3：不评价 Seed Audio 1.5 与 ElevenLabs 的绝对优劣——只呈现官方自述对比与第三方转述的差异。
- N4：不执行任何 `git commit` / `git push`（主仓与 `projects/awesome-okf-xs` 子模块均不提交），完成后由用户决定。
- N5：不修改 `audiox-turbo`、`magi-2`、`libtv-shortdrama` 等既有束正文，只做单向引用；不改 `doc/bundles/index.md` 之外的既有计数语义（只做数值与描述同步）。

## Background & Context

- **信源**：`https://mp.weixin.qq.com/s/uwwYZN_zCVQyOt0Y9pEZwA`（公开可访问，无 `share?code=`/`token=` 访问控制参数 → 公开内容，标准工作流）。
- **信源形态**：**厂商官方发布稿**（公众号「火山引擎」，`ct=1796022254` → 2026-11-30 15:04）。属信源距离五分类中的「厂商自宣」，其成效数字默认 P0 且多为单源。
- **同文平行信源**：字节跳动 Seed 官方博客《从音频创作走向专业生产｜Seed Audio 1.5 正式发布》（2026-11-30，分类「语音智能」）——比公众号版多出完整机制叙述、评测口径与官方局限自述，是本包机制章节的**主要技术信源**。
- **前代信源**：Seed 官方博客《从"会说"走向"会创作"｜Seed Audio 1.0 音频创作模型发布》（2026-07-20）与 `seed.bytedance.com/zh/seedaudio1_0` 项目主页——用于建立「1.0 承诺 → 1.5 兑现」的演进基线。
- **接口信源**：`volcengine.com/docs/doubao-voice/audio-generation-http`（火山引擎音频生成 HTTP 文档）——**当前仍仅列 `seed-audio-1.0`**，是判定「1.5 API 未上线」的硬证据。
- **第三方信源**：the9.pro 英文报道（含 fal 四端点定价与官方 MOS 数值）、51ALLAI 推文（含「方舟 API 计划 12 月 2 日上线」与即梦会员折算价）、腾讯新闻/北京商报、广州日报新花城、中关村在线；`xinyuai.app` 转售平台规格（单源，仅交叉印证）。
- **受限信源**：`seed.bytedance.com/seedaudio1_5` 项目主页（前端渲染，WebFetch 仅取到导航骨架）——标注「未直接核验」。
- **归属依据**：`jishu/ai/models/` 已容纳 `audiox-turbo`（音频生成）、`magi-2`（原生音视频）、`mainecoon`（实时音视频）等同性质「模型能力」束，Seed Audio 1.5 作为音频创作模型直接落此组；单篇博文不新建分组。

## Functional Requirements

- **FR-1（束结构）**：`seed-audio-1-5/` 含根 `index.md`（`okf_version: "0.2"` + `type: bundle`）、`log.md`、`concepts/`（00~07 共 8 篇 + index）、`references/`（article-source / verification / knowledge-map + index）。不设 `examples/`。
- **FR-2（信源先行）**：E 阶段先落 `references/`，再写 `concepts/`，各级 `index.md` 最后写；所有正文声明以 F 编号回指。
- **FR-3（内容主线）**：00 概览（1.0→1.5 三级跳与关键数字）→ 01 统一条件空间与跨模态时间轴对齐 → 02 任务谱系与评测口径 → 03 指令级分轨 → 04 长时生成与全要素时间戳 → 05 视频翻配与多语种 → 06 生产落地手册（非官方）→ 07 接口现状、定价与生态路线图。
- **FR-4（事实与核验）**：`references/article-source.md` 与 spec `facts.md` 双份 F 编号一致；`references/verification.md` 给出核验总表 + 勘误 + 口径注意事项。
- **FR-5（导航与计数）**：`models/index.md` 加表格行 + toctree + 计数 13→14；`ai/index.md` 317→318 与 models 行描述；`jishu/index.md` 561→562 与 ai 行描述；`bundles/index.md` total 759→760、jishu 561→562；`README.md` 与 `doc/index.md` 的 757 → 760（存量漂移修正，见 review.md）。
- **FR-6（验证）**：执行 `scripts/check-toctrees.py` / `check-bundles-index.py` / `check-utf8.py` 可用部分 + 手写等效门禁（双份 F 编号正则比对、相对链接全可达、敏感路径零出现、frontmatter 完整）。

## Non-Functional Requirements

- **NFR-1（零虚构）**：不出现 facts 之外的数字/模型名/URL；无法核验的一律标 `single-source` 或「未直接核验」。
- **NFR-2（口径分层）**：官方规格（verified）、厂商自宣成效（self-reported）、客户自述（customer_claim）、第三方媒体转述（media-reported）、本包作者推导（derived）五层不得混写。
- **NFR-3（时效）**：API 上线时点、定价、模型名称为高漂移信息，`stale_after: 2027-01-31`，index 顶部设时效提示。
- **NFR-4（可维护）**：所有相对链接用 Markdown 相对路径，禁止 `file:///` 与本地绝对路径。

## Acceptance Criteria

- AC-1：bundle 目录结构、frontmatter、toctree 全部合规，`models/index.md` 表格行数 = toctree 条目数 = 实际束数 = 14。
- AC-2：`facts.md` 与 `article-source.md` F 编号集合完全相等且连续。
- AC-3：verification 至少覆盖 12 项 P0，其中「6 分钟」「6 个声音参考」「30 语种」「分轨」「API 未上线」必须有官方或官方文档证据。
- AC-4：全部 `self-reported` / `single-source` 决策在正文有对应措辞，不出现「已证实」式表述。
- AC-5：六级计数同步，机械门禁与手动等效验证全过。
