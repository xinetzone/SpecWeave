---
title: 引用面门禁化复盘报告
date: 2026-12-07
type: bug-fix
status: completed
id: reference-surface-gate-20261207
tags: [reference-surface, quality-gate, ci-workflow, path-migration, test-refs, workflow-refs, gate-vacuum]
source: "11 域物理拆分（1b2bba75e）后的引用面漂移治理"
methodology: R-I-E-C-A-F-V
chain: F->V->C->R->I->E
depth: standard
x-toml-ref: "../../../../../../.meta/toml/docs/retrospective/reports/engineering/bug-fix/reference-surface-gate-20261207/README.toml"
---

# 引用面门禁化复盘报告

**日期**：2026-12-07
**方法论**：七概念 F→V→C→R→I→E（问题解决场景，F/V/C 已于同日完成，本报告为 R/I/E 段）

---

## 一、概览表

| 维度 | 内容 |
|------|------|
| **问题** | 11 域物理拆分后，tests 与 CI workflow 两个引用面共 35 处路径失效 |
| **根因** | 引用面无门禁覆盖；既有模式与清单模板齐备但从未被执行 |
| **方案** | 修 35 处失效 + 新建两道常驻门禁（GATE-TSR / GATE-WFR）+ 扩展既有模式 |
| **提交** | `4059ca154` `961d502ad` `87dcae506` `05c332381` `c69030484` |
| **验证** | 双向实证（修后 0 / 修前恰好等于已知失效数）+ 契约测试 30 项 |
| **最重要发现** | `ci-quality-gates.yml` 的 16 道质量门此前**从未执行过** |

---

## 二、事件时间线

| 时间 | 提交 | 事件 |
|------|------|------|
| 2026-12-07 10:38 | `1b2bba75e` | 186 个一级脚本按职责域拆入 11 个子目录（184 files / 52738 insertions） |
| 同日 | `516957700` | 全仓引用适配，新增机器可读域契约 |
| 同日 | `8142ea945` | 完成跨目录引用重写 |
| 同日 | `9e4a37a72` | 修复脚本迁入 11 域后未同步的 2 处断链 |
| 同日 | `4059ca154` | 修正 11 处测试脚本路径断裂（11 个测试文件） |
| 同日 | `961d502ad` | 新增 GATE-TSR（测试脚本引用可达性门禁） |
| 同日 | `87dcae506` | 修 GATE-TSR 报出的 3 处存量断裂 + 2 类误报 |
| 同日 | `05c332381` | 修复 5 个 workflow 的 22 处脚本引用失效 |
| 同日 | `c69030484` | 新增 GATE-WFR（workflow 脚本引用可达性门禁） |

---

## 三、R：事实清单

> 纯客观陈述，无因果词。编号 F-xxx 供 I 阶段引用。

| # | 事实 | 来源 |
|---|------|------|
| F-01 | `1b2bba75e` 提交信息写明「移动同时对内部路径表达式统一 +1 层（`Path(__file__).parent`→`parents[1]`、lib 引用、薄包装兄弟调用）」 | `git show` |
| F-02 | 拆分后 `.agents/scripts/` 有 30 个条目，含 11 个域目录 | `ls` |
| F-03 | `ci-quality-gates.yml` 共 23 个 step，「Verify script syntax」是第 4 个 | `grep -c "^      - name:"` |
| F-04 | 该 workflow 有 6 处 `continue-on-error: true`（第 84/88/95/108/112/130 行），均不在第 4 步 | `grep -n` |
| F-05 | 16 道质量门编号 `[1/16]`–`[16/16]`，全部位于第 4 步之后 | step 清单 |
| F-06 | `py_compile` 对不存在文件退出码为 1（实测） | 命令行实测 |
| F-07 | 22 处失效分布：`ci-quality-gates` 16、`filename-check` 2、`sensitive-info-scan` 2、`daily-stats-update` 1、`weekly-iteration-reminder` 1 | 门禁扫描 |
| F-08 | `weekly-iteration-reminder.yml` 同一文件内第 34 行用旧裸名、第 74 行已用正确全路径 | 文件内容 |
| F-09 | `cascade-update-prerequisite-check` 模式 md 原写「L2 已验证」，toml 写 `maturity = "L1"`，`architecture-patterns/README.md` 写「L1 实验性」 | 三处原文 |
| F-10 | 该模式第 86 行把「脚本硬编码路径」扫描目标写为「Python/Shell/PowerShell/**CI** 中的字符串路径构造」，严重度「高」 | md 表格 |
| F-11 | 该模式第 21 行记录 2026-07-15 同类事故：`docs/`→`.agents/docs/` 迁移后 `docgen.py stats` 路径未同步，核心数据连续 3 天显示「模式0+」（实际 493 个存活） | md 原文 |
| F-12 | `migration-cascade-checklist-template.md` 存在，214 行 | `wc -l` |
| F-13 | 该模板第 89–91 行与第 197–198 行两处给出 `grep -rn "<旧路径片段>" .github/workflows/` | 模板原文 |
| F-14 | 全仓检索 `migration-cascade-checklist-template` 引用数：0（除模板自身） | `grep -rl` |
| F-15 | 全仓检索 `cascade-update-prerequisite-check` 命中 9 个文件，均为 patterns 索引、README、复盘报告与 baseline manifest，无执行期引用 | `grep -rl` |
| F-16 | `1b2bba75e`、`516957700`、`8142ea945`、`9e4a37a72` 四个提交的 `--stat` 中均无迁移影响清单文件 | `git show --stat` |
| F-17 | GATE-WFR 双向实证：修后工作树 0 失效；HEAD 内容恰好 22 处，每条 hint 指向同名脚本真实位置 | 前序实测 |
| F-18 | GATE-TSR 契约测试 15 项；GATE-WFR 契约测试 15 项 | 前序实测 |
| F-19 | 存在 2026-07-18 同构先例：`retrospective-ci-quality-gates-path-migration-20260718`（CI 路径迁移复盘） | `ls` |
| F-20 | `filename` 门禁曾误报 42447 条未跟踪产物（`docs/_build` 的 31807 个 Sphinx `.doctree` 等） | 前序实测 |
| F-21 | `repo-check.py all` 在 filename 修正后从 7 分 17 秒降到 49 秒 | 前序实测 |
| F-22 | `repo-check.py all` 仍因 mermaid 历史基线为红（此前已验证为存量） | 前序实测 |

---

## 四、I：三条洞察

### I-1 引用面判据早已入库，本次事故是「有模式未执行」而非「无模式可用」

- **陈述**：本次 22 处失效对应的判据在 5 个月前（2026-07-19）已写进 `cascade-update-prerequisite-check`，且该模式明确把 CI 列入扫描目标、标为「高」严重度。
- **证据**：F-10、F-11、F-13。
- **反常识**：默认假设是「事故发生 ⇒ 缺方法论」。实际是方法论、扫描命令、清单模板三者齐备，缺的是**执行**。补模式文档不会阻止下一次。
- **行动**：不新建同义模式，改为扩展既有模式——把「靠人按清单执行」升级为「门禁强制执行」；并记录该模式 `reuse_count = 0`。

### I-2 清单模板零引用，说明「模板存在」不等于「模板在使用」

- **陈述**：`migration-cascade-checklist-template.md` 给了两处现成的 `grep .github/workflows/` 命令，但全仓 0 处引用它，本次拆分的 4 个提交也未产出任何迁移影响清单。
- **证据**：F-12、F-13、F-14、F-16。
- **反常识**：「有模板兜底」通常被当作风险已缓释。这里模板本身是**未被调用的代码**——它和被删掉的脚本一样会静默失效，而且失效时没有任何信号。
- **行动**：给模板补「零引用自检」章节，并要求影响清单必须落盘随迁移提交；模式 maturity 不得高于 L1。

### I-3 模式成熟度口径三处矛盾，使「已验证」不可信

- **陈述**：`cascade-update-prerequisite-check` 的 md 写「L2 已验证」、toml 写 `L1`、`README.md` 写「L1 实验性」。而本次事故正是它声称已覆盖的迁移场景。
- **证据**：F-09、F-11、F-15。
- **反常识**：成熟度本该是「可依赖程度」的指示器。口径漂移 + 声称已验证 + 实际零复用，会让后续决策者误以为该模式可直接信任。
- **行动**：更正为 L1 并写明依据；本次事故记为**反证**，不计入 `validation_count`。

---

## 五、E：萃取产出

模式判据已并入既有模式 `cascade-update-prerequisite-check`（不新建同义模式），新增章节：

| 判据 | 内容 |
|------|------|
| **核心判据** | 解析结果必须真实存在（不绑目录约定）——「必须带域段」会随约定漂移且对域外目标误判 |
| **引用面四段论** | 代码内路径 / Markdown 链接 / 测试脚本 / CI workflow；任一段无门禁覆盖即迟早漂移 |
| **零误报优先** | 只判能确定解析结果的表达式；排除 `-m pip`/`-m sphinx`、heredoc 正文、引号内文本、容器内绝对路径、`${{ }}`、未初始化子模块 |
| **修复策略** | 保留 `working-directory`，只补脚本名域段（改 wd 会牵连同 step 的产物相对路径） |
| **双向实证** | 修后 0 失效 + 修前恰好等于已知失效数；缺后者无法排除门禁恒空转 |
| **成熟度判据** | 清单零引用时 maturity 不得高于 L1 |

同时给 `migration-cascade-checklist-template.md` 补「零、清单有效性自检」章节。

---

## 六、执行层实例

| 门禁 | 扫描范围 | 实现 | 契约测试 |
|-----|---------|------|---------|
| **GATE-TSR** | `tests/**/*.py` 内指向脚本的路径拼接表达式 | `lib/checks/test_script_refs.py` | 15 项 |
| **GATE-WFR** | `.github/workflows/*.yml` 内 `python <脚本>` / `-m py_compile` / `-m pytest <路径>` | `lib/checks/workflow_refs.py` | 15 项 |

均注册在 `git-repo/repo-check.py`（`test-refs` / `workflow-refs` 子命令，已进 `CHECKS_CI_ORDER`）。

---

## 七、未处理事项

| 事项 | 状态 |
|------|------|
| `repo-check.py all` 仍因 mermaid 历史基线为红 | 此前已验证为存量，不在本次范围 |
| `ci-quality-gates.yml` 修好后 16 道质量门首次真正执行，可能暴露存量红 | 属恢复门禁的应有代价 |
| GATE-WFR 不覆盖 `uses:` action 版本与 shell 命令 | 记为已知边界 |
| 嵌套子模块（`xuanspace/libs/mystx`）声明在子模块自己的 `.gitmodules`，根仓读不到 | 记为已知局限 |
