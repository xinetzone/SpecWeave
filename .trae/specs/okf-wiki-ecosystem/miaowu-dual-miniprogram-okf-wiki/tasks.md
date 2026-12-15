---
status: "completed"
version: "1.0"
---

# 任务队列

| # | 任务 | 状态 | 验收标准 |
|---|---|---|---|
| T1 | 信源获取（S1 正文） | ✅ | 本地 curl 取到 3966711 字节 HTML，正文 1515 字，标题/账号/时间戳可解析 |
| T2 | F 编号事实采集 | ✅ | F-001–F-046 连续无跳号，逐条挂 S1–S9 |
| T3 | P0 权威核验 | ✅ | 15 项，10 ✅ / 4 ⚠️ / 1 ❌，逐项给权威源 |
| T4 | 勘误四张清单 | ✅ | 日期版本 / 成效数字 / 口径对照 / 引文逐字各一张 |
| T5 | 骨架判定（两问） | ✅ | 第 ② 问为否 → 不设 examples/，理由入 knowledge-map |
| T6 | 归属判定 | ✅ | 落 `miaowu/` 既有分组，未新建分组 |
| T7 | references/ 生成（信源先行） | ✅ | source-ledger / verification / knowledge-map + index |
| T8 | concepts/ 生成 | ✅ | 6 篇 + index，逐篇引用 F 编号 |
| T9 | insights.md（四元组） | ✅ | 5 条，含证据/反常识/行动 |
| T10 | patterns.md（模式） | ✅ | 「四账分账」含触发边界、6 步、6 反模式、检验标准、3 个迁移示例 |
| T11 | 束级 index.md + log.md | ✅ | frontmatter 十项齐备，sources 含 S1–S4 |
| T12 | 分组索引接入 | ✅ | `miaowu/index.md` bullet + toctree 追加 |
| T13 | 全库计数同步 | ✅ | total 771（HEAD）→ 772；jishu 571→572；ai 322→323；ecosystems 116→117 |
| T14 | 萃取 Skill + 四处登记 | ✅ | `dual-channel-miniprogram-parity` 质量门 100/100，登记检查 count_drift=0 |
| T15 | V 四视角对抗审查 | ✅ | 9 条意见，采纳 5 条并回改（见 review.md） |
| T16 | 机械门禁 | ✅ | 双份 F 编号 46=46；UTF-8；相对链接可达；toctree 完整 |
| T17 | 导出复盘报告 | ✅ | `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-dual-miniprogram-20261215.md` |
| T18 | 原子提交 | ⏳ | 子模块先提交 bundle，主仓再提交 spec/技能/报告，最后更新子模块指针 |

## 已知并发情况

- 工作树中存在**另一并行会话**在途产物（`miaowu-ai-support`、`miaowu-miniprogram-publish-guide`、`miaowu-cloud-readiness`、`miaowu-miniprogram-launch-case` 四个未跟踪束 + 多个索引文件改动）。
- 本任务索引计数一律按 **HEAD 已提交事实 + 本束 1 个** 计算（771→772），不吸收他方未提交束，避免把未提交内容写进已提交声明导致 CI 红。
- 因此本任务提交后，**工作树**门禁仍会报 +他方差额；该差额由对应会话在自己的提交中收敛，本任务如实报告不代改。
