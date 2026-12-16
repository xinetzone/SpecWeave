---
status: "completed"
version: "1.0"
---

# 任务队列

| # | 任务 | 状态 | 验收标准 |
|---|---|---|---|
| T1 | 信源获取（S1 正文） | ✅ | 本地 `Invoke-WebRequest` 取到 4,010,109 字节 HTML，正文 1,980 字，标题/账号/时间戳可解析 |
| T2 | F 编号事实采集 | ✅ | F-001–F-061 连续无跳号，逐条挂 S1–S15 |
| T3 | P0 权威核验 | ✅ | 22 项，14 ✅ / 6 ⚠️ / 2 ❌，逐项给权威源 |
| T4 | 勘误清单 | ✅ | 条款编号误引（8.2.1→10.3 节）、GB 50720 改名换号两条 |
| T5 | 骨架判定（两问） | ✅ | 两问均为否 → 不设 examples/，理由入 knowledge-map §5 |
| T6 | 归属判定 | ✅ | 落 `miaowu/` 既有分组，未新建分组 |
| T7 | references/ 生成（信源先行） | ✅ | source-ledger / verification / knowledge-map + index |
| T8 | concepts/ 生成 | ✅ | 6 篇 + index，逐篇引用 F 编号 |
| T9 | insights.md（四元组） | ✅ | 5 条，含现象/机制/影响/行动/反常识 |
| T10 | patterns.md（模式） | ✅ | 「条款锚定四防线」含适用边界、6 步、5 反模式、7 Gotchas、检验标准、4 个迁移示例 |
| T11 | 束级 index.md + log.md | ✅ | frontmatter 十项齐备，sources 含 S1–S4/S7/S12 |
| T12 | 分组索引接入 | ✅ | `miaowu/index.md` description + bullet + toctree 追加 |
| T13 | 全库计数同步 | ✅ | total 777→778；jishu 575→576；ai 326→327；ecosystems 120→121；miaowu 14→15 |
| T14 | 子模块质量门 | ✅ | check-bundles-index / check-toctrees / check-utf8 / check-asset-baseline 全通过（9 域 / 65 组 / 778 束） |
| T15 | 萃取 Skill + 四处登记 | ✅ | `ai-field-inspection-closed-loop` 质量门 100/100，登记检查 count_drift=0 |
| T16 | V 四视角对抗审查 | ✅ | 9 条意见，采纳 8 条 + 部分采纳 1 条（见 review.md） |
| T17 | 导出复盘报告 | ✅ | `docs/retrospective/reports/research/knowledge-content/retrospective-meoo-anxun-zhiyan-20261216.md` + 伴生 TOML + index toctree + README 表行 |
| T18 | 原子提交 | ✅ | 子模块先提交 `83c7d240`（bundle + 五级索引），主仓再分笔提交 `2ba6ef53a`（Skill）、`e35025206`（报告）、`3c73e491c`（spec）、`f3c46540b`（子模块指针）；不 push |

## 已知并发情况

- 开工前主仓与子模块 `git status --short` 均为空，不存在并行会话在途产物。
- 索引计数按 **HEAD 已提交事实（777）+ 本束 1 个 = 778** 计算。
