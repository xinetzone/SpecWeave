---
type: Report
id: "retrospective-session-okf-stale-path-cache-20261215"
title: "会话全链路复盘：TRAE 知识包生产 → 失效路径修复 → 语料缓存 → 推送与部署核查"
category: "retrospective"
date: "2026-12-15"
last_verified: "2026-12-15"
status: "stable"
author: "SpecWeave Agent（七概念 R→I→E）"
tags: ["retrospective", "seven-concepts", "stale-path", "perf", "okf", "deploy-verification"]
summary: "一次会话内完成四段工作：公众号转 OKF 知识包（58 事实/14 信源/5 洞察）、docgen 统计路径族修复、规范语料缓存优化（30 天窗口由超时降到 10.8 秒）、提交推送与双渠道部署核查；沉淀 5 条洞察并把两条新证据回写进 stale-path-remediation Skill v1.1.0。"
source: "会话执行记录 + 提交 353b318fd / 577a9d838 / 9ac010bdc 及推送记录"
---

# 会话全链路复盘（2026-12-14 ～ 2026-12-15）

> **一句话结论**：这一轮真正被修掉的不是五个路径，而是**三处「看起来在跑、实际没在工作」的静默降级**——统计脚本扫不到目录、规范建议工具扫 0 个文件、发布链只推了一个远端。路径修复只是入口；证据链、性能取数与部署核验才是闭环。

## 1. 关键数字

| 维度 | 数值 |
|---|---|
| 知识包 | 18 个文件；F-001～F-058；S01～S14；5 条洞察；V 阶段 10 条攻击（采纳 5 / 降级 3 / 驳回 2） |
| 失效路径 | 主修 2 处（docgen 统计源 + 归档路径），连带 3 处同类消费方；1 个回归用例 |
| 性能 | `--days 30`（921 个模式）：4 分钟未完成 → **10.8 秒**；窄窗口 7.1s → 7.0s |
| 测试 | `tests/docs` 334 passed / 9 skipped；`tests/specs` 216 passed / 1 既有失败 |
| Git | 3 次原子提交（`353b318fd` / `577a9d838` / `9ac010bdc`）；推送 `d66596300..9ac010bd`（21 个提交） |
| 部署 | GitCode 已同步；GitHub Pages 停在 `63e34af5`（12-13）；RTD 无项目 |

## 2. 事实台账（R 阶段，G1 已过）

> 只记「发生了什么」，不写「为什么」。

| 编号 | 事实 |
|---|---|
| F-01 | 任务起点为一条公众号 URL，要求按七概念生成 OKF wiki 教程 |
| F-02 | 内容敏感度判为公开，产出落 `docs/knowledge/dev/tech/trae-agent-team-wiki/` |
| F-03 | 知识包共 18 个文件：8 篇 concepts、5 篇 references、index、log、3 个 README |
| F-04 | 事实编号 F-001～F-058 连续；信源 S01～S14 |
| F-05 | 官方文档索引无 Agent Team 专页、更新日志首条仍为 2026-11-17、本机构建日期 2026-12-11 |
| F-06 | 可复现性门两问均答「否」，未建立 `examples/` |
| F-07 | 知识包经三次提交入库：`5583bde8a`、`d81975594`、`65530b096` |
| F-08 | `docgen.py all` 首次运行停在 stats：`StatsSourceError: 统计源路径不存在 .agents/rules` |
| F-09 | `.agents/rules`、`.agents/commands`、`.agents/roles`、`docs/development-standards.md` 四项 Test-Path 零命中 |
| F-10 | `git log -- .agents/rules` 指向迁移提交 `fc5bf30bf refactor(agents): 按契约、规范与资产分层迁移目录` |
| F-11 | 继任目录 `.agents/standards/{rules,commands,roles}` 实测存在，含 23 / 16 / 10 个 Markdown |
| F-12 | docgen 修复 6 处引用 + 归档路径补 `reports/governance/` 段 |
| F-13 | 另修三处同类消费方：`suggest-spec-updates.py` 的 `SPEC_DIRS` 四项、`fix_directory_and_missing.py` 根相对前缀、`add-agents-frontmatter.py` 示例 |
| F-14 | 修复后 `SPEC_DIRS` 可扫描 267 个 Markdown；修复前仅命中 `AGENTS.md` 1 个文件 |
| F-15 | 测试 fixture 改为 standards 布局，新增「旧布局必须抛 `StatsSourceError`」用例 |
| F-16 | `docgen.py all` 修复后退出 0；`pytest tests/docs` 334 passed / 9 skipped |
| F-17 | `suggest-spec-updates.py --days 30` 修复后首次运行 4 分钟未完成，人工中止 |
| F-18 | 语料缓存上线后 `--days 30`（921 个模式）10.8 秒完成；窄窗口 7.1s → 7.0s |
| F-19 | 缓存改动新增 4 条用例；`pytest tests/specs` 216 passed / 1 failed（`test_spec_tool_summary_only` 的既有 spec 基线漂移） |
| F-20 | 两次并发指标复核：`origin/main..HEAD` 由 21 提交推送后归零；`upstream/main...HEAD` 为 0 落后 / 30 领先 |
| F-21 | GitHub Pages 最近一次成功部署 headSha `63e34af5`（2026-12-13）；新包 URL 返回 404 |
| F-22 | `specweave.readthedocs.io` 返回 `404 Project not found`；仓库内无 RTD 项目链接 |
| F-23 | 门禁基线：`generate-readme --check` 报 22 个目录缺 README（均不在本包）；`check-frontmatter` 本包 17/18 报缺 `x-toml-ref`，同目录既有 medium-wiki 20/20、gemini-wiki 24/24 同样不过 |
| F-24 | `repo-check all` 因 Mermaid 基线超限失败（全仓 5386 错误，本包 0 个 mermaid 块） |

## 3. 过程还原

| 阶段 | 动作 | 结果 |
|---|---|---|
| 知识包 | 采集 14 个信源 → 58 条事实 → 5 条洞察 → V 对抗审查 → 落盘与登记 | 18 文件入库；明示「无 UI 实测、Flow 参数无官方口径」 |
| 失效路径 | grep 全部消费方 → Test-Path 证伪 + git 考古 → 继任者确认 → 同族修复 → 实跑 | `docgen all` 由必失败转为退出 0；五处引用改指 standards |
| 缓存优化 | 语料加载上提、按文件预计算领域、匹配退化为集合交集 | 921 模式 10.8s；结果顺序与语义不变 |
| 提交推送 | 两轮原子提交 + 一次批量推送 + 指针核对 | GitCode 指针 `9ac010bd` 一致；GitHub 未同步 |
| 部署核查 | Pages 部署记录 + 目标 URL + RTD 探测 | 发现「已推送 ≠ 已上线」的渠道断点 |

## 4. 洞察（I 阶段，G2 已过）

### I-1 「静默空转」比崩溃更贵：修复会放大负载

- **现象**：`suggest-spec-updates.py` 修复前「很快」，因为它只扫到 1 个文件；修复后立刻变成 4 分钟跑不完 [F-14][F-17]。
- **机制**：脚本的耗时与「它以为自己在扫什么」成正比。静默扫 0～1 个文件时，性能问题被错误的快完全掩盖；路径一指对，隐藏的 O(模式数×文件数) 立刻显形 [F-18]。
- **影响**：若只验证「退出码 0」，会把一个正确但不可用的脚本交付上线，然后在下一次大窗口使用时被当成新故障。
- **建议**：路径修复类改动把「大输入耗时」列为必测项；本次已写入 Skill 的 S5 第四层。

### I-2 门禁的「绿」有三种，只有第一种能当证据

- **现象**：同一轮里出现三种通过：真检查通过（链接门 168 条全通）、无输入空转通过（SPEC_DIRS 扫 0 个文件仍退出 0）、基线豁免通过（Mermaid 5386 错误按基线放行）[F-14][F-24]。
- **机制**：退出码只表达「本次没有触发拦截」，不表达「覆盖了应有范围」。空转与豁免都会产出与真通过相同的 0。
- **影响**：用 0 当验收证据时，最该被发现的「什么都没检查」恰恰最安静。
- **建议**：对扫描类脚本同时记录「扫描对象数量」，数量为 0 时按失败处理；基线类检查要求附上「增量是否为 0」的单独结论。

### I-3 文档工具链的「降级成功」是隐藏债

- **现象**：三处同型——`generate_index.py --help` 不识别参数而直接执行全量生成；`docgen` 归档路径不存在时只打印「跳过」；`apps/README.md` 再生成会用 README 首行覆盖人工描述 [F-12][F-23]。
- **机制**：工具用「警告 + 继续」替代「失败 + 停止」，把错误折叠成噪音；维护者每天看到警告，逐渐不再读它。
- **影响**：这类降级不会让 CI 红，却会让自述文档与真实状态长期背离（徽章数字 459 vs 实际 478 即为一例）。
- **建议**：区分「可恢复降级」与「不可恢复降级」；后者一律非零退出，或至少在汇总里给出非零计数。

### I-4 双远端发布链：已提交 ≠ 已上线

- **现象**：GitCode 已推到 `9ac010bd`，GitHub Pages 仍停在 `63e34af5`，新包 URL 404；RTD 只有 `.readthedocs.yml`，站点返回 `Project not found` [F-20][F-21][F-22]。
- **机制**：发布链由「本地 → 代码托管 → 构建平台 → 站点」四段组成，每段都有独立开关；本次只闭合了前两段，第三段的触发器绑在另一个远端上。
- **影响**：任何以「已 push」宣告完成的验收，都可能把 404 留给读者；本次若不做 URL 探测，会误以为知识包已对外可用。
- **建议**：部署验收固定三件套——目标 URL 200、页面内出现新增条目、构建记录 headSha 与本地一致。

### I-5 最小修复的单位是「同族常量」，不是「首个命中」

- **现象**：docgen 的 `critical_paths` 与计数调用共用同一组目录常量，修完 `rules` 后下一次必在 `commands` 失败 [F-08][F-12]。
- **机制**：同源路径在脚本里通常以「清单 + 调用」两种形态重复出现；按报错逐处修，等于让测试替人做穷举。
- **影响**：一次修复被拖成多轮；更糟的是每轮都要重跑慢门禁，边际成本递增。
- **建议**：先用局部变量收敛父路径，再一次性改完所有引用；已写入 Skill 的 F5 与「同族一次修完」处方。

## 5. 萃取（E 阶段，G3 已过）

### 5.1 Skill 更新：`stale-path-remediation` v1.1.0

| 变更 | 内容 |
|---|---|
| 形态表 | 新增 F5「同族常量」：同一脚本内一组同源路径常量同时失效 |
| S1 | 增加「同一文件内同族常量一次列全」，附 docgen 二次失败实例 |
| S4 | 增加「同族一次修完」处方：父路径收敛为局部变量 |
| S5 | 增加第四层「性能取数」：修复后必须用大输入对比耗时 |
| 案例 | 新增案例四（docgen 统计路径族 + 归档静默降级）、案例五（修复后性能回归与语料缓存） |
| 反模式 | 新增「只修同文件首个命中」「不测大输入就算修完」 |
| 检查清单 / Gotchas | 各补 2 项 / 1 条 |

质量门：`check-skill-quality.py` 100/100，32 项检查通过。

### 5.2 可迁移模式（已入库，2026-12-15）

| 候选模式 | 入库形态 | 成熟度 | 入口 |
|---|---|---|---|
| 三态绿灯判定 | 并入既有 `automated-stats-three-defense-lines`，新增「绿灯三态判据」小节 | L1.5（同谱系双案例） | [自动化统计三防线](../../../../patterns/methodology-patterns/governance-strategy/automated-stats-three-defense-lines.md) |
| 同族路径收敛 | 新建 | L1-draft | [同族路径收敛](../../../../patterns/methodology-patterns/tools-automation/path-family-convergence.md) |
| 发布链四段核验 | 新建 | L1-draft | [发布链四段核验](../../../../patterns/methodology-patterns/governance-strategy/publication-chain-stage-verification.md) |

> 去重判定（各比对 4 个邻近模式）、成熟度重裁与 V 门四视角裁定，记录在每篇模式的「沉淀与校验记录」；三处索引（子区 toctree、子区 README、方法论总表）已同步。

## 6. 质量门与证据

| 门 | 判定 | 证据 |
|---|---|---|
| G1 事实无因果词 | 通过 | 第 2 节 24 条事实只描述观测值 |
| G2 洞察四元组 | 通过 | 5 条均含现象 / 机制 / 影响 / 建议 |
| G3 模式可迁移 | 通过 | Skill 更新含触发场景、步骤、反模式、迁移案例 |
| 知识包门禁 | 通过（带基线） | 链接门 168 条全通；`docgen all` 退出 0；Skill 质量 100 |
| 测试 | 通过（含既有失败标注） | `tests/docs` 334 passed；`tests/specs` 216 passed / 1 既有失败 |
| 部署 | 未完成 | GitCode 已同步；GitHub 上游落后 30 提交；RTD 无项目 |

## 7. 行动项

| 编号 | 行动 | 状态 |
|---|---|---|
| A-01 | 修复 docgen 统计路径族与归档路径 | 已完成（`353b318fd`） |
| A-02 | 重算核心数据徽章并记录归档条目 | 已完成（`577a9d838`） |
| A-03 | 规范语料整轮只加载一次 | 已完成（`9ac010bdc`） |
| A-04 | 推送 21 个提交到 GitCode 并核对指针 | 已完成 |
| A-05 | 同步 GitHub 上游并触发 Pages 重建 | **待办**（`git push upstream main`，快进 30 提交） |
| A-06 | 在 readthedocs.org 导入项目并完成首次构建，或删除 `.readthedocs.yml` | **待决策** |
| A-07 | 处理 22 个目录的 README 缺口与 Mermaid 基线 | 存量债务，另行排期 |
| A-08 | 将三个模式候选登记进模式库 | 已完成（2 新建 + 1 并入既有模式，2026-12-15） |

## 8. 风险与遗留

- **知识包时效**：TRAE Agent Team 处于放量期，`stale_after` 设为 2027-03-13；官方补齐 Flow 文档后需重跑核验。
- **幂等基线**：`generate_index.py` 重跑只产生时间戳 diff，已回滚；若后续引入内容变更，需再次确认是否需要提交。
- **生成器覆盖人工内容**：`apps/README.md` 的描述截断问题未修，后续再生成仍会重复出现。
- **未实测声明**：知识包全文不含 UI 实测，引用时不得升格为产品规格。
