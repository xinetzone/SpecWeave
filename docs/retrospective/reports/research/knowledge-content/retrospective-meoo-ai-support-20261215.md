---
type: Report
id: "retro-20261215-meoo-ai-support-wiki"
title: "秒悟 Meoo AI 客服公告的知识沉淀复盘：五步分诊、证据分级与「公告给场景、FAQ 给阈值」（OKF 知识包）"
scenario: knowledge
methodology: "seven-concepts R→I→E→V→C"
session: sc-20261215-miaowu-ai-support
scope: project
status: archived
topic: meoo-ai-support
source: "事件：对微信公众号「秒悟Meoo」2026-12-02 公开文章《Meoo 上线 AI 智能客服！》执行「全面学习+洞察」任务；采集 1 篇平台方公告 + 1 份官方 FAQ + 3 家第三方媒体报道，落盘为 OKF v0.2 知识包（38 条编号事实、18 项 P0 核验、5 条四元组洞察、12 条构造物、8 篇概念教程 + 3 篇 reference），并萃取原生 Skill support-ticket-triage。任务：以七概念方法论编排执行 R→I→E→V→C、导出本报告、原子提交。"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/research/knowledge-content/retrospective-meoo-ai-support-20261215.toml"
---

# 秒悟 Meoo AI 客服公告的知识沉淀复盘：五步分诊、证据分级与「公告给场景、FAQ 给阈值」

## 执行摘要

任务范围：从用户给出的一篇微信公众号公告（`https://mp.weixin.qq.com/s/Ou_lshw1j-m59yKsPZKucA`，标题《Meoo 上线 AI 智能客服！》，2026-12-02 08:30，账号「秒悟Meoo」）出发，到 OKF v0.2 知识包 `projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-ai-support/` 落盘（15 个文件），再到萃取原生 Skill `support-ticket-triage` 并完成四处登记、导出本报告的完整闭环。

本次产出 **38 条编号事实**（页面事实 8 / 源文主张 30）、**18 项 P0 核验 + 4 项补充核验（7 ✅ / 5 ⚠️ / 3 ❌ 单源）**、**5 条四元组洞察**、**12 条构造物**、**1 个可复用技能（原生 Skill，v1.0.0，质量门 100/100）**。

> **核心结论**：这篇不到 800 字的公告真正可迁移的不是「秒悟上了个 AI 客服」，而是**一条读产品公告的方法**——**公告给场景，官方文档给阈值**。公告只说「SSL 证书卡在【申请中】可以问」，官方 FAQ 才说「通常 10–30 分钟签发，**超过 1 小时**请提交工单」。缺了后半句，读者就只有两个动作：继续等（可能白等）或立刻催（可能被回「请等待」）；有了阈值，这两个动作才变成一个判断。

方法论链路：场景 4 知识沉淀（「全面学习+洞察」+「生成教程」+「萃取技能」），链路 `R → I → E → V → C`，`depth=standard`；V 作为横切加固门强制执行。

> 本报告所有数字均为 **2026-12-15 现跑快照**。平台事实冻结在采集时点（`stale_after` 2027-06-02）；口径与具体平台解耦。

---

## 1. 客观事实清单（R 阶段）

> 全部为可复核的客观陈述。完整台账见知识包 [references/source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-ai-support/references/source-ledger.md)。

| 类型 | 条数 | 编号区间 | 含义 |
|---|---|---|---|
| `page_fact` | 8 | F-001–F-008 | 标题、账号、时间戳、URL、体量（776 字符 / 31 行）、四段章节结构、零量化、未给模型与知识库范围 |
| `author_claim` | 30 | F-009–F-038 | 命名与入口 6 + 截图与排查 4 + 转人工与工单 6 + 三类场景 11 + 负向事实 3 |
| **合计** | **38** | | 全部平台主张按 `single-source` 处理 |

关键事实抽样：

| 编号 | 事实 |
|---|---|
| F-001–F-003 | 标题「Meoo 上线 AI 智能客服！」；账号「秒悟Meoo」；2026-12-02 08:30 |
| F-005 | 正文约 776 字符 / 31 行；提取未返回图片占位，配图未作解读 |
| F-007 | 全文无价格、无配额、无 SLA、无成功率、无响应时长 |
| F-010/F-011 | 官网叫「小 Me」，钉钉群里叫「喵仔」 |
| F-012–F-014 | 三条入口：官网对话框右上角 / 左下角头像→【问题反馈】/ 钉钉群 @喵仔 |
| F-015–F-018 | 可直接上传截图；小 Me 结合截图与描述给排查方向；示例「我想升级应用，但一打开编辑页就白屏了」 |
| F-019–F-024 | 输入「转人工」→ 生成工单摘要 → 核对并补截图 →【提交工单】→【工单列表】看进度 |
| F-025 | 功能查询入口五项：关闭自动续费 / 停用云服务 / 冻结应用 / 绑定自有域名 / 申请发票 |
| F-026–F-029 | 额度查询四项：套餐升级价格 / 积分包到期 / 云函数额度变少 / 哪些资源能扩容 |
| F-030–F-034 | 报错五项：域名验证失败 / SSL 卡在【申请中】/ 小程序审核被打回 / 预览正常但发布后打不开 / 重发布仍是旧内容 |
| F-036–F-038 | 未给 AI 回答准确性与时效承诺、未给工单响应时限与升级路径、未给客服服务时段 |

## 2. 洞察（I 阶段）

| # | 洞察 | 反常识点 | 证据 |
|:--:|---|---|---|
| I1 | 「双名」不是笔误，是渠道化命名 | 多数 SaaS 追求一名打天下以降低认知成本；这里反向把成本换成渠道亲和度 | F-010、F-011、F-012、F-014 |
| I2 | 卖点不是「答得快」，是「交接无损」 | 传统认知里「转人工」是 AI 的失败路径；这里把它设计成一等公民并预置交付物 | F-019–F-023 |
| I3 | 三类问题对应三种信息缺口，只有证据类真需要截图 | 「提问必带截图」被过度泛化；对「在哪关自动续费」截图只会稀释问题 | F-025–F-035 |
| I4 | 客服答得准不准，继承知识库的术语一致性 | 通常把术语统一当文档问题；实际它会以「答非所问」在客服层显形 | `S2`「边缘函数」vs `S4`/`S5`「云函数」、F-028 |
| I5 | 「何时该提工单」本有官方数字判据，AI 客服只是把它变成可对话入口 | 默认「公告即结论」；实际公告常只给场景不给阈值 | F-031 + `S2` 第 17 问（10–30 分钟 / 超 1 小时） |

迁移层剥离出 4 条脱平台实践（M1 AI 客服选型四问 / M2 提问按缺口分三型 / M3 报错提报四要素 / M4 公告与 FAQ 合读法），逐条通过「去掉 Meoo 后是否仍成立」检验。

## 3. 萃取（E 阶段）

### 3.1 知识包构造物（T-001–T-012）

渠道→名称映射、入口可用性判定、提问四要素模板、证据四级分级、转人工三段式、工单摘要自查四问、三类信息缺口分类器、五类报错→FAQ 条目索引、四条升级判据、AI 客服选型四问、公告与 FAQ 合读法、术语双写规则。**新增的是判据、模板、分级与索引，不是新事实。**

### 3.2 可复用技能 `support-ticket-triage`

| 项 | 内容 |
|---|---|
| 五步分诊 | 判渠道与命名 → 判信息缺口型 → 按型备料 → 查官方阈值 → 交接复核 |
| 关键组件 | 证据四级分级 L1–L4、四要素模板 + 「哪些是正常的」增量行、截图脱敏四查、四条升级判据 + 三条不该升级、工单摘要四问、AI 客服选型四问 |
| 质量门 | `check-skill-quality.py --verbose` → **32 项全 PASS、100/100、退出码 0（首跑即满分）** |
| 登记面 | README 完整 Skill 表 +1 行（→96）、`02-skills.md` +1 行（→96）、CHANGELOG v1.123、`.meta/toml` 镜像 |
| 去重判定 | 与 `ai-app-cloud-readiness`（后端面就绪）、`ai-builder-launch-gate`（交付面五闸）、`platform-review-precheck`（提审面）互补不重复：本技能只管「上线后出问题怎么把问题交出去」 |
| 成熟度 | L1（单案例、平台方自述来源，未在第二个平台复测） |

## 4. 对抗审查（V 阶段）

| 视角 | 攻击点 | 处置 |
|---|---|---|
| 魔鬼代言人 | 「双名」是否其实是两个不同机器人？ | 源文只并列声明两个名字，未说后端是否互通 → 从正文断言降级为**放弃核验项**，并在 07 章显式写明「不推断」 |
| 新人 | 「提问都要带截图」是否与「路径类不用截图」冲突？ | 06 章原则 2 加「路径类」限定，与 02 章证据分级对齐 |
| 老板 | 公告全是推广话术，有可迁移价值吗？ | 价值不在功能描述，在**场景分类与阈值缺口**；阈值从官方 FAQ 补齐，故本束给出可执行路径 |
| 未来 | 入口位置一年后还准吗？ | `stale_after` 收紧到 2027-06-02，并在 07 章把「入口与名称」列为最易失效部分 |
| 采用修正 | 05 章原拟统一用「云函数」 | 改为双写「云函数（边缘函数）」，并新增 T-012 术语双写规则 |

18 项 P0 核验中，**双名（#5）、三入口（#6）、截图能力（#7）、工单列表界面（#9）** 在官方 FAQ 中均无收录，全部降级为 `single-source`；**工单＋客服协助（#8）、冻结应用 30 天窗口（#10）、域名 4 步排查（#15）、SSL 数字阈值（#16）** 获官方口径印证。

## 5. 关键发现：公告与官方文档的信息落差

| 场景 | 公告说了什么 | 官方 FAQ 说了什么 | 落差性质 |
|---|---|---|---|
| SSL 卡在【申请中】 | 这是一个「可以问」的场景（F-031） | 满足条件通常 **10–30 分钟**签发；**超 1 小时**仍在申请中请提交工单；失败则删除域名重加 + 配 TXT | **公告无阈值** |
| 冻结应用 | 这是一个「可以问」的功能入口（F-025） | 冻结后停止运行但数据保留；冻结期间套餐到期，数据 **30 天内**可恢复，超 30 天可能被释放 | **公告无后果** |
| 域名验证失败 | 这是一个「可以问」的报错（F-030） | 4 步排查（DNS 记录 → 等待 10 分钟–48 小时 → ICP 备案 → 清缓存） | **公告无步骤** |
| 云函数额度变少 | 这是一个「可以问」的额度问题（F-028） | 无额度规则；且官方 FAQ 称「**边缘函数（Edge Functions）**」，与公告用词不一致 | **公告无规则 + 术语分裂** |

> 这张表是本束最有价值的产出：它证明**公告类文章的阅读价值不在其结论，而在其「场景清单」**——把每个场景当检索词回查官方文档，才能拿到可用判据。

## 6. 未做与受限期

- **未做实测**：没有点开小 Me、没有上传截图、没有提交工单。全部结论止步于「据公告」与「据官方 FAQ」。
- **未产出模式文档**：本次只有 1 个案例，不满足模式库 L2 的「≥2 个独立案例」要求；已把可迁移部分固化进 Skill（M1–M4 四条）而非模式库，避免单案例模式污染。
- **并发环境限制**：落盘期间同目录另有并行会话持续新增 `miaowu-*` 束（本轮观察到 `miaowu-cloud-readiness`、`miaowu-miniprogram-launch-case`、`miaowu-dual-miniprogram`、`miaowu-miniprogram-publish-guide` 四个在途目录，其中一个缺根 `index.md` 仍在构建），因此**共享索引计数与提交范围须按当时目录树真值重新核对**，本报告的计数不代他方声明。

## 7. 行动项

| # | 行动 | 状态 |
|:--:|---|---|
| 1 | 知识包 15 个文件落盘（index/log/concepts×9/references×4） | ✅ |
| 2 | 原生 Skill `support-ticket-triage` 落盘 + 质量门 100/100 | ✅ |
| 3 | 四处登记（README / registry / CHANGELOG v1.123 / TOML 镜像） | ✅ |
| 4 | 链接门复跑（0 断链） | ✅ |
| 5 | 本报告落盘 + TOML 镜像 + knowledge-content 索引登记 | ✅ |
| 6 | 三层 bundle 索引计数同步（bundles / jishu / jishu-ai / ecosystems / miaowu） | 待按目录树真值执行 |
| 7 | 门禁复跑（check-bundles-index / check-toctrees / check-utf8） | 待执行 |
| 8 | 原子提交（子模块 → 主仓 spec → gitlink） | 待授权 |

## 8. 关联产出

| 产出 | 路径 |
|---|---|
| OKF 知识包 | [miaowu-ai-support](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-ai-support/index.md) |
| 信源台账 | [source-ledger.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-ai-support/references/source-ledger.md) |
| 核验记录 | [verification.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-ai-support/references/verification.md) |
| 知识地图 | [knowledge-map.md](https://github.com/awesome-flexloop/awesome-okf/blob/main/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-ai-support/references/knowledge-map.md) |
| 可复用技能 | [support-ticket-triage/SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/support-ticket-triage/SKILL.md) |
