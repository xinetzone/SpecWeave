# Seed Audio 1.5 OKF Wiki 教程 — 任务分解（tasks.md）

> 链路：预检 → R → I → E → V → C（seven-concepts 场景 4「知识沉淀」+ blog-article-to-okf-wiki 七阶段）。

## T0 预检

- [x] 读 SpecWeave `AGENTS.md`（磁盘原文，锚点三验：启动协议 / 文档边界 / 内容敏感度预检）
- [x] 读 `projects/AGENTS.md`（区域路由）→ `projects/awesome-okf-xs/AGENTS.md`（子项目自治入口）
- [x] 内容敏感度预检：公开公众号发布稿，无访问控制参数 → 公开工作流，产出入 `doc/bundles/`
- [x] 读 `.agents/rules/frontmatter.md`（OKF v0.2 规范与 Sphinx 日期兼容）

## T1 R 阶段：信源获取与事实登记

- [x] 微信反爬处理：WebFetch 返回「访问过于频繁」→ curl + `#js_content` 解析，得正文 2,456 字
- [x] 读图补全：15 张正文图片逐张 OCR，补出 5 条客户引文（F-054~F-058）与 31 个语种标签（F-065）
- [x] 平行信源：Seed 官方博客同文（机制与评测的主信源）、Seed 1.0 官方博客、火山引擎 API 文档、英文报道、51ALLAI、腾讯新闻、ZOL
- [x] F-001~F-066 登记（六类 status）
- [x] 信源距离预判：本篇为**厂商自宣**，全部成效数字默认 P0

## T2 I 阶段：骨架与洞察

- [x] 操作可复现性两问 → 均为否 → 不设 `examples/`
- [x] 三层知识地图（发布事实 / 机制原理 / 落地生态）
- [x] 四条洞察 + 3 条跨束观察 + 5 项待压测清单

## T3 E 阶段：bundle 生成（信源先行）

- [x] `references/article-source.md`（由 spec `facts.md` 程序化生成，规避手抄漂移）
- [x] `references/verification.md`（14 项 P0 + 勘误四清单 + 受限信源）
- [x] `references/knowledge-map.md`
- [x] `concepts/00-overview.md` ~ `concepts/07-api-and-ecosystem.md`（8 篇）
- [x] 各级 `index.md`（bundle 根 / concepts / references）
- [x] `log.md`

## T4 V 阶段：对抗审查与门禁

- [x] 四视角审查（魔鬼代言人 / 新人 / 老板 / 未来），采纳 5 项修正
- [x] 机械校验：断链 0、绝对路径 0、toctree 条目缺失 0
- [x] 双份 F 编号：65 vs 65，集合相等且连续
- [x] `python scripts/check-utf8.py` → 通过（13,736 文件）
- [x] `python scripts/check-bundles-index.py` → 本束口径正确；因他方未跟踪 WIP（molt / skillpay）令目录树 761，门禁转红，已归因（见 review.md §4）
- [x] `python scripts/check-toctrees.py` → 涉及本束错误 0 条；红项全部来自他方 WIP
- [x] `python scripts/check-asset-baseline.py` → 提交前按设计报残差 +118,069（= 本束内容），提交后需复跑
- [x] 六级计数同步：models 14 / ai 318 / jishu 562 / total 760 / README 760 / doc/index.md 760
- [~] Sphinx 单包构建（`sphinx -b dummy` 指定 bundle 入口）——需先读全库 13,737 源，转后台执行

## T5 C 阶段：原子提交

- [ ] 子模块 `projects/awesome-okf-xs` 提交（bundle 15 文件 + models/ai/jishu/bundles 索引 + README + doc/index.md）
- [ ] 主仓提交 spec（`.trae/specs/seed-audio-1-5-okf-wiki/` 4 文件）
- [ ] 主仓更新子模块指针

> T5 未执行：用户本次只要求「生成教程到恰当位置」，提交需显式确认（与 `magi-2` 先例一致）。
