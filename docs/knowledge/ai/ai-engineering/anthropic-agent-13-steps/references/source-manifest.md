---
id: "anthropic-agent-13-steps-source-manifest"
type: Reference
title: "Anthropic 13 步 Agent 落地法 信源清单（Source Manifest）"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/anthropic-agent-13-steps/references/source-manifest.toml"
status: draft
stale_after: "2027-06-11"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: anthropic-official
    - id: official-search-cache
    - id: zh-full-translation
    - id: explainx-analysis
    - id: ai53ai-translation
    - id: datatalk-compilation
---

# Anthropic 13 步 Agent 落地法 信源清单（Source Manifest）

> 采集协议：wechat-public-okf（公开文章 → OKF）的 R 阶段。本页登记可访问来源、所有权信号、转述层级与采集边界。

## 采集信息

| 项 | 值 |
|----|----|
| 采集会话 | `sc-20261211-anthropic-13-steps` |
| 触发来源 | 微信公众号「数梦空间」文章（用户指定 URL） |
| 采集方式 | 公开 URL 读取；搜索引擎缓存文本；中文全译与英文分析双向比对 |
| 采集时间 | 2026-12-11（Asia/Shanghai） |
| 内容敏感度 | 公开（Public）→ 根 `docs/knowledge/` |
| 方法论编排 | seven-concepts-cmd 场景 4（知识沉淀）：R → I → E → V → C |

## 转述层级（本包最关键的采集事实）

这套方法论存在一条**四层转述链**，本包是第 4 层：

| 层 | 载体 | 时间 | 性质 |
|----|------|------|------|
| L1 原始 | Anthropic Claude 官网《How Anthropic's engineers turn ideas into AI agents》 | 2026-12-07 | 一手（厂商方法论） |
| L2 编译 | DataFunTalk《Anthropic 公开内部实战手册：生产级 Agent 的 13 步落地法》 | 2026-12-07 | 二手编译（文章自述，未独立核验） |
| L3 提炼 | 微信公众号「数梦空间」《Anthropic的13步Agent落地法：三个反直觉的工程智慧》 | 2026-12-09 | 三手评论（不列 13 步） |
| L4 教程 | 本知识包 | 2026-12-11 | 回到 L1 逐条核验后重写 |

**采集纪律**：本包不按 L3 复述。L3 的每一处断言先登记为事实，再回 L1（经独立转述交叉确认）核验；L3 独有的组织框架（「三个反直觉」「三条底线」）一律标为 L3 作者观点，不升级为 Anthropic 表述。

## 来源登记表

| source_id | URL | 标题/身份 | 账号/归属 | 所有权信号 | 可达性 | status |
|-----------|-----|-----------|-----------|-----------|--------|--------|
| `wechat-article` | https://mp.weixin.qq.com/s/lUb-fNhIDlm0UpRjH5LixQ | 《Anthropic的13步Agent落地法：三个反直觉的工程智慧》 | 微信公众号「数梦空间」，2026-12-09 07:08（北京） | 公众号名片与发布元信息；文末「资料来源」自列 L1/L2 | 公开读取，无登录/验证码/邀请码/code 参数 | collected |
| `anthropic-official` | https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents | 官方正文：五阶段 13 步完整手册 | Anthropic（Claude 官网，Notes from the Field 系列） | 官网域名、署名作者与 FDE 团队、官方图表编号体系 | **直接抓取不可达**（HTTP 直连被环境拦截，本地回退禁用） | partial |
| `official-search-cache` | 同上（搜索引擎索引正文） | 官方正文首段与五阶段定义 | Anthropic | 索引正文与另两份转述逐字一致 | 可读取已索引段落 | partial |
| `zh-full-translation` | https://2aran.com/articles/research/topics/anthropic-engineers-ideas-to-ai-agents | 《Anthropic 的工程师如何把想法做成 AI 智能体》中文全译，2026-12-08 | 涂阿燃（个人技术站） | 文末标注「转译自 Anthropic 原文，非站内原创」并给出 L1 链接；保留阶段编号、图表说明与延伸阅读清单 | 公开读取 | collected |
| `explainx-analysis` | https://www.explainx.ai/blog/anthropic-fde-agent-playbook-checkpoints | 英文分析，2026-12-08 | ExplainX（第三方分析站） | 逐字引用官方英文清单表（Orchestration/Judgment/Steerability/Verifiable output/Definability）与商业侧五问，并标注官方图片来源 | 公开读取 | collected |
| `ai53ai-translation` | https://www.53ai.com/news/LargeLanguageModel/2026120980349.html | 《Anthropic发布自身 FDE 经验：五阶段、13 步》，2026-12-09 | 53AI（AI 知识库站，署名「AI与现实观察」） | 保留官方 Figure 1~6 编号与图注、五阶段/13 步编号表 | 公开读取 | collected |
| `datatalk-compilation` | L3 文末所列，未给出可直达 URL | DataFunTalk 编译稿，2026-12-07 | DataFunTalk | 仅 L3 单方提及 | **未找到可核验入口** | not-collected |

## 交叉确认方式

- **五阶段与 13 步的名称、编号**：`zh-full-translation`（中文全译）+ `ai53ai-translation`（编号表）+ `explainx-analysis`（英文阶段表）三份独立转述一致，且与 `official-search-cache` 的官方首段定义吻合 ⇒ 判定为 L1 内容，可引。
- **技术关清单**：`explainx-analysis` 逐字保留英文五项（Orchestration / Judgment / Steerability / Verifiable output / Definability）并附官方图注；`zh-full-translation` 中文五项与之一一对应 ⇒ 判定为 L1 内容。
- **旗舰原话**：`a bar that keeps moving is a common reason a go-live is delayed`、`输入按智能体所见冻结，不预清洗、不挑樱桃`、`close to mechanical` 三句在 `explainx-analysis` 与 `zh-full-translation` 中均出现，措辞一致 ⇒ 可直接引用英文原句。
- **图 1~6 的存在与图注**：`ai53ai-translation` 与 `zh-full-translation` 均逐图标注，`explainx-analysis` 亦引用官方图 ⇒ 图存在为事实，但本包**不复刻图片**，仅以文字与 Mermaid 等价表达（图中数字为示意，非实测）。

## 采集边界与停步规则

1. **L3 正文只做事实登记与原创改写，不做全文镜像**；L3 的修辞化标题与评论性措辞不入本包正文。
2. 不绕过登录、验证码、邀请码或访问控制；本包全部来源均为无门槛公开页。
3. **L1 直接抓取失败已登记为 `partial`**，不以「转述一致」冒充「已读原文」：凡三份转述未同时覆盖的细节，本包不写。
4. `datatalk-compilation` 未找到可核验入口，登记 `not-collected`；其存在性本身只作 L3 自述记录，不作任何事实依据。
5. 未执行任何 Agent 实机搭建；本包是流程与判据教程，不含实测数据或客户案例。
6. 官方明示其内容「来自厂商自身客户经验、未独立测量」，本包沿用此限定，不给任何效果数字。

## 关联文档

- [facts.md](facts.md) — 连续编号事实台账
- [verification.md](verification.md) — P0 核验（含三手转述的信息衰减清单）
- [knowledge-map.md](knowledge-map.md) — 三层知识地图、机制假设与四元组洞察
