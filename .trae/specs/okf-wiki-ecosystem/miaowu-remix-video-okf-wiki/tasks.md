---
status: "completed"
version: "1.0"
---

# 任务队列

| # | 任务 | 状态 | 验收标准 |
|---|---|---|---|
| T1 | 信源获取（S1 正文） | ✅ | 浏览器 UA 直取 HTTP 200；正文 38 文本块 / 4,332 字符 / 32 段 / 14 图 / 2 内嵌视频 iframe 可解析 |
| T2 | F 编号事实采集 | ✅ | F-001–F-047 连续无跳号；页面事实 10 + 源文主张 37，逐条挂 S1 |
| T3 | P0 权威核验 | ✅ | 20 项：15 ✅ / 5 ⚠️ / 0 ❌，逐项给官方源或复核口径（S2 素材中心 / S3 定价 / S4 更新日志 / S5 同库上游） |
| T4 | 勘误清单 | ✅ | 提示词错别字 8 处 + 同段冲突 1 处；「叹人间」/成片发布/成本模型三项标 ⚠️ 不推断 |
| T5 | 骨架判定（两问） | ✅ | Q2 为否 → 不设 examples/，理由入 knowledge-map §5 |
| T6 | 归属判定 | ✅ | 落 `jishu/ai/ecosystems/miaowu/` 既有分组，未新建分组 |
| T7 | references/ 生成（信源先行） | ✅ | source-ledger / verification / knowledge-map + index |
| T8 | concepts/ 生成 | ✅ | 6 篇 + index，逐篇引用 F 编号 |
| T9 | insights.md（四元组） | ✅ | 5 条，含现象/机制/影响/行动/反常识 |
| T10 | patterns.md（模式） | ✅ | 2 个：「参考绑定四件套」「单变量叠加迭代」，含适用边界、步骤、≥3 反模式、检验标准、跨域迁移（L1-draft） |
| T11 | 束级 index.md + log.md | ✅ | frontmatter 十项齐备，sources 含 S1–S5 |
| T12 | 分组索引接入 | ✅ | `miaowu/index.md` description + bullet + toctree 追加 |
| T13 | 全库计数同步 | ✅ | 以编辑时现读值为准，五级索引 + doc/index + README + bundles-knowledge-system 全部 +1 并对账通过 |
| T14 | 子模块质量门 | ✅ | check-bundles-index / check-toctrees / check-utf8 / check-asset-baseline 全通过 |
| T15 | 萃取 Skill + 四处登记 | ✅ | `remix-video-prompt-design` 质量门 100/100；README / 02-skills / CHANGELOG / TOML 镜像齐备 |
| T16 | V 四视角对抗审查 | ✅ | 9 条意见全部采纳（见 review.md） |
| T17 | 导出复盘报告 | ✅ | `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-remix-video-20261216.md` + 伴生 TOML + index toctree + README 表行 |
| T18 | 链接门复核 | ✅ | 新增/修改文件 0 断链、0 警告 |
| T19 | 原子提交 | ⏸️ | 待用户授权；本轮不 staging、不 commit、不 push |

## 已知并发情况

- 工作区存在并行会话在途产物（`miaowu-vibe-video-guide`、`enterprise-ai-efficiency-workshop`、两枚 Skill 与两份报告、一条模式），本任务只增不改，不纳入本轮交付清单。
- 索引计数按编辑时现读值为准，见 log.md 的「C 阶段」快照。
