---
status: "completed"
version: "1.0"
---

# 秒悟 Meoo「二创爆火短视频」教程博文 → OKF Wiki 教程 Spec

## Why

微信公众号「秒悟Meoo」（账号 `gh_56db2b150d94`，发布方即平台方）2026-11-30 18:04（CST）发布公开教程文《用 Meoo 二创爆火短视频！（附提示词）》（`https://mp.weixin.qq.com/s/6nI1_G1sgkxHWz3PoYjtPA`）。正文约 4,332 字符 / 32 段 / 14 图（8 PNG + 6 GIF）/ 2 个内嵌微信视频播放器，给出两个用品牌 IP「小 Me」二创热门视频的案例：

- 案例一「动作跟跳、换装类视频」：先跟跳 → 生背景图 → 叠加卡点换装 → 剪映后期（3 步 + 5 段提示词）；
- 案例二「动作模仿、转场类视频」：先在「叹人间」模板试做失败 → 改用 Meoo 先生成秋日蘑菇屋背景图 → 再用「全能参考」上传背景图 + 人物图 + 参考视频生成 6 秒分时段动画。

按 `seven-concepts-cmd`（R→I→E→V→C 知识沉淀链路）叠加 `blog-article-to-okf-wiki` 七阶段工作流，转化为 OKF v0.2 知识包，归入 `jishu/ai/ecosystems/miaowu/` 分组。

## 内容敏感度预检

**结论：公开内容（Public）**。信源为公开发布的微信公众号文章，URL 不含 `share?code=`/`token=` 等访问控制参数；2026-12-16 以浏览器 UA 直取 HTTP 200，无登录墙、验证码或付费墙。→ 标准工作流，spec 位于 `.trae/specs/okf-wiki-ecosystem/`，产出物位于 `projects/awesome-okf-xs/doc/bundles/`。

## 归属判定

**结论：`jishu/ai/ecosystems/miaowu/miaowu-remix-video-guide/`**（⚙️ 技术域 / AI 与大模型 / 厂商与开源社区生态 / 秒悟 Meoo）

### 候选位置对照表

| 候选位置 | 判定 | 理由 |
|---|---|---|
| `jishu/ai/ecosystems/miaowu/miaowu-remix-video-guide/` | ✅ 采纳 | 与同分组既有 15 束同属 Meoo 平台生态；本束补齐「热门短视频二创（参考绑定 + 图文/视频生成提示词）」教程面 |
| `jishu/ai/products/` | ❌ 排除 | 该处为面向终端任务的 AI 产品教程（电脑操作/浏览器工具）；本文是内容运营二创方法 |
| `sheke/marketing/` | ❌ 排除 | 该处为营销/增长方法论；本文主体是 AI 素材生成与提示词写法 |
| 新建分组 | ❌ 禁止 | 单篇博文不允许新建分组 |

### 同主题查重

全库检索 `miaowu|秒悟|Meoo|二创|跟跳|换装|短视频|素材制作`：既有 15 束主题分别为「大使入驻」「实训案例」「赏金广场」「增长 Skill」「CLI 开放平台」「产品功能全景」「豆掌柜案例」「副业教程」「云服务就绪」「小程序上线案例」「双端小程序」「小程序发布指南」「AI 客服」「软件交付提效」「安全巡检」、另有 `miaowu-vibe-video-guide`（知识短片 / Vibe 视频，代码动画提示词）。**无「热门短视频二创 / 参考图+参考视频绑定 / 分时段四防提示词」主题** → 新建 bundle `miaowu-remix-video-guide`。

## 骨架判定（操作可复现性两问）

1. 博文是否有读者可照做的安装/配置/代码/实测流程？→ **部分有**：给出 UI 路径（「素材制作」→「视频生成」→「全能参考」/「图片生成」）与 5 段提示词，但无命令、无接口、无模型参数、无输入素材下载。
2. 这些流程是否经作者实测、具备可复现性（有版本、有输入输出、有步骤顺序）？→ **否**：未给模型名、分辨率、时长参数（除提示词内 12 秒 / 6 秒）、参考素材（小 Me 全身图、狼爪舞参考视频、蘑菇屋背景/人物/视频）与失败次数统计；示例提示词含错别字与条款冲突；输出以 GIF/内嵌视频展示、无抽帧验收记录。

第 2 问为「否」→ **不设 `examples/`**。骨架：`index.md + log.md + concepts/ + references/`（另含 `insights.md`、`patterns.md` 承载 I/E 阶段产出）。

## What Changes

- 新增 OKF bundle：`doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-remix-video-guide/`
  - `index.md` + `log.md` + `insights.md` + `patterns.md`
  - `concepts/`：`index.md` + `00-overview` / `01-two-remix-formats` / `02-reference-binding` / `03-prompt-anatomy` / `04-iteration-and-finishing` / `05-boundaries-and-checklist`
  - `references/`：`index.md` + `source-ledger`（S1–S5 + F-001–F-047 + T-001–T-012）/ `verification`（20 项 P0：15✅5⚠️0❌）/ `knowledge-map`
  - 不设 `examples/`（无可复现流程）
- 更新 `jishu/ai/ecosystems/miaowu/index.md`：description、bullet 与 toctree 追加条目
- 更新五级索引计数（ecosystems / ai / jishu / bundles / doc/index / README / bundles-knowledge-system）
- 更新 `doc/_search/okf-userdict.txt`：新增 二创短视频 / 动作跟跳 / 卡点换装 / 参考绑定 / 全能参考 等复合词
- 新增 `.agents/skills/remix-video-prompt-design/`（E 阶段可复用 Skill）并完成四处登记 + TOML 镜像
- 导出复盘报告 `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-remix-video-20261216.md` + 伴生 TOML + 两处索引登记

## 事实基础

共 47 条（F-001–F-047；页面事实 10 条 + 源文主张 37 条），详见 [facts.md](facts.md)；另行构造物 T-001–T-012 显式分层。信源 S1–S5（S1 源文；S2–S4 Meoo 官方文档；S5 同库上游 `miaowu-product-guide`）。

## 洞察与模式

- 洞察 I1–I5（[insights.md](../../../../projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-remix-video-guide/insights.md)）：参考不是附件而是分工 / 单变量叠加 / 分时段脚本把不确定性变成可验收条 / 负向清单是四防 / 证据分层与缺口。
- 模式（[patterns.md](../../../../projects/awesome-okf-xs/doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-remix-video-guide/patterns.md)）：「参考绑定四件套」与「单变量叠加迭代」（均 L1-draft，单案例待验证）。

## 质量门

| 门 | 判据 | 结果 |
|---|---|---|
| G1 | 47 条事实无因果推断词、逐条挂信源 | 通过 |
| G2 | 5 条洞察含现象/机制/影响/行动/反常识四元组，引用 F 编号 | 通过 |
| G3 | 2 个模式含适用边界、核心步骤、≥3 反模式、检验标准、跨域迁移 | 通过 |
| V | 四视角 9 条意见，采纳 ≥2 条并回改 | 通过（见 [review.md](review.md)） |
| G4 | 索引计数、toctree、UTF-8、资产基线、链接门、技能质量门全通过 | 见 log.md 门禁表 |

## 已知并发情况

- 工作区存在并行会话在途产物（`miaowu-vibe-video-guide`、`enterprise-ai-efficiency-workshop`、两枚 Skill 与两份报告），本任务**只增不改**：共享索引文件用定点精确替换插入本束条目，先读现值再改数字，不触碰并行会话文件。
- 索引计数以编辑时现读值为准（开工时 780 束 → 本束 781 束），并在 log.md 记录取数时间。
