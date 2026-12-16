---
title: "提交前门禁：目录与计数面同批入库校验"
status: "draft"
version: "1.0"
methodology: seven-concepts 场景2（问题解决）I→F→V→C；立项来源为 bug-fix 复盘行动项 A-1
content-sensitivity: Public（仓库治理工具规范，无访问控制，不含个人信息与凭证）
---

# 提交前门禁：目录与计数面同批入库校验 - Product Requirements Document

## Overview

- **Summary**: 为 `projects/awesome-okf-xs` 子仓新增一道**提交前门禁**：校验「本次暂存的知识包目录集合」与「本次暂存的计数面声明」是否同批且自洽，阻断「计数面先行、目录后补」与「目录已入库、计数面未跟」两类提交。
- **Purpose**: 2026-12-15 的并发会话事故暴露了一个结构性缺口——现有四道门（`check-bundles-index` / `check-toctrees` / `check-asset-baseline` / `check-utf8`）都在**工作区或提交后**运行，没有任何门禁在**提交前**比对「待提交目录集合」与「计数面声明」。结果是：计数面可以只在脏工作树里成立，干净检出（CI 与克隆者看到的状态）为红；反过来也能把 776 的计数连同 773 个目录一起提交。
- **Target Users**: 在 `projects/awesome-okf-xs` 内落盘知识包的智能体与维护者；跑 CI 的 Reviewer；以及需要判断「这次提交能不能单独成立」的并发会话参与者。

## Goals

- 在 `git commit` 前拦截两类不一致：**计数面变更而目录未同批**、**目录变更而计数面未同批**。
- 把「计数应该等于几」从「文件里写的数字」改为「HEAD 计数 + 本次新增束数」的机械推导，不再依赖人工心算。
- 用夹具证明门禁双向有效：构造两个反例（应红灯）与一个正例（应绿灯），改前红、改后绿可复跑。
- 接入 pre-commit 钩子，默认阻断；保留一条**显式、留痕**的豁免通道，禁止用 `--no-verify` 静默绕过。
- 门禁只读、幂等、单次运行 < 2 秒，不修改任何文件、不写 git 索引。

## Non-Goals (Out of Scope)

- 不做通用「提交集一致性」框架：本 spec 只覆盖 `awesome-okf-xs` 的束计数面（总索引、域/组索引、README、`projects/awesome-okf-xs/doc/index.md`、`projects/awesome-okf-xs/doc/bundles-knowledge-system.md`），不推广到其他子模块或文档域。
- 不修复存量漂移：已存在的数字不一致仍由 `check-asset-baseline` 与人工修复处理；本门禁只拦「本次提交引入的新不一致」。
- 不替代现有四道门：门禁是提交前的最小拦截，四道门仍是提交后/CI 的权威判定。
- 不实现「自动补计数」：不替用户改数字，只报差值、给可执行修法。
- 不检测非计数类元数据（`stale_after`、`sources` 等）的一致性。

## Background & Context

- 事故证据：`docs/retrospective/reports/engineering/bug-fix/2026-12-15-gitlink-reachability-count-surface.md` §1、§5（A-1 行）；其中记录了「计数面只在脏工作树自证」与「父仓 gitlink 指向子仓远端不存在提交」两层问题，本 spec 只处理第一层。
- 现有门禁分工：`projects/awesome-okf-xs/scripts/check-bundles-index.py`（总索引五面对账，扫工作树）、`projects/awesome-okf-xs/scripts/check-toctrees.py`（导航可达）、`projects/awesome-okf-xs/scripts/check-asset-baseline.py`（HEAD 口径规模基线）、`projects/awesome-okf-xs/scripts/check-utf8.py`（编码）。四者均在提交后或工作区运行。
- 计数面清单（子仓内）：`projects/awesome-okf-xs/doc/bundles/index.md`（frontmatter `total_bundles` + 正文计数行 + 域节标题 + 分组表束数列 + toctree）、`projects/awesome-okf-xs/doc/bundles/<domain>/index.md`、`projects/awesome-okf-xs/doc/bundles/<domain>/<group>/index.md`、`projects/awesome-okf-xs/doc/index.md`、`projects/awesome-okf-xs/README.md`、`projects/awesome-okf-xs/doc/bundles-knowledge-system.md`。
- 束计数的权威规则已由 `check-bundles-index.py` 定义（锚点束/导航目录/叶子束/marker 目录），本门禁复用同一规则，不另立口径。
- 仓库已有 pre-commit 钩子体系（`.agents/scripts/hooks/pre_commit.py`），并在多个规则升级中被复用；子仓是否有独立钩子需在实施阶段核实（子仓 `.git/hooks` 与父仓钩子的作用域不同）。

## Functional Requirements

- **FR-1**: 暂存集解析
  - 读取 `git diff --cached --name-status` 与 `git ls-tree HEAD`，得出「本次新增/删除的知识包目录集合」与「本次变更的计数面文件集合」。
  - 目录识别复用 `check-bundles-index.py` 的束判定规则（锚点束 / 导航目录 / 叶子束 / marker 目录不计束），保证与权威口径一致。
  - 支持 `--staged-only`（默认）与 `--range <base>..<head>`（供 PR 预检复用）。

- **FR-2**: 双向一致性判定
  - 若计数面有变更但新增束数为 0 → 阻断，并输出「计数面改了哪些文件、差值与哪几个未入库目录对应」。
  - 若新增/删除束数 ≠ 0 但计数面未同批变更 → 阻断，并输出「缺哪几个计数面文件、期望的新计数」。
  - 若两者同批但数值不符 → 阻断，并输出「文件里写的数字 / 机械推导应得的数字 / 差值来源」。

- **FR-3**: 计数推导与数值断言
  - 期望值 = HEAD 束计数 + 本次净新增束数（删除为负）。
  - 校验面与 `check-asset-baseline.py` 对齐：总索引 frontmatter、正文计数行、域节标题、分组表束数列、`projects/awesome-okf-xs/doc/index.md`、`projects/awesome-okf-xs/README.md`（含徽章 alt 文本与精选行）、`projects/awesome-okf-xs/doc/bundles-knowledge-system.md`。
  - 数值不符时给出逐文件、逐位置的期望值，不自动改写。

- **FR-4**: 门禁接入与豁免
  - 提供 CLI（`check-count-surface-sync.py`）与 pre-commit 钩子两种调用形态，退出码契约：`0` 通过、`1` 不一致（阻断）、`2` 环境不可用（跳过并告警）。
  - 豁免必须显式：`--allow <原因>` 或环境变量 `COUNT_SURFACE_GATE=off` + 提交信息中的 `Gate-Skip: <原因>` 行；缺原因时仍阻断。
  - 门禁只读：不写文件、不改索引、不调用 `git add`。

- **FR-5**: 夹具与自证
  - 在临时 git 仓库夹具中构造三种场景：①只改计数面；②只加束目录；③同批且数值正确。
  - 提供 `--self-test` 或 pytest 用例，断言 ①② 退出码为 1、③ 为 0；并断言门禁运行前后工作区与索引未被修改。
  - 在真实子仓上以默认模式运行一次，确认当前干净状态为 `0`（无假红）。

## Non-Functional Requirements

- **NFR-1**: 性能：单次运行 < 2 秒（子仓规模约 1.4 万文件，必须只读索引与必要文件，不遍历全树）。
- **NFR-2**: 可移植：仅 stdlib；Windows PowerShell 7 与 bash 下均可用；不依赖 `ruff`/`pytest` 之外的第三方包（pytest 仅测试用）。
- **NFR-3**: 可诊断：每条失败输出包含「哪里不一致、期望值、修法命令」，不用用户二次推导。
- **NFR-4**: 幂等：在已对齐的仓库上重跑零输出差异、退出码 0。
- **NFR-5**: 不误伤：对非计数面变更（如仅改 `log.md` 或概念正文）必须放行，零误报。

## Constraints

- **Technical**: 子仓与父仓钩子作用域不同，需先确认钩子挂载点；门禁必须能同时在「子仓内直接 commit」与「父仓内提交 gitlink」两种流程下工作。
- **Business**: 不得用门禁替代人工审查；豁免通道必须有留痕，避免变成常态化绕过。
- **Dependencies**: 复用 `projects/awesome-okf-xs/scripts/check-bundles-index.py` 的束判定实现（优先抽取为共享函数，而非复制规则）。

## Assumptions

- 子仓的束计数规则在实施期内保持稳定（锚点/导航/叶子三分法）。
- 计数面文件清单在本 spec 范围内固定；新增计数面需同步更新门禁清单与本文档。
- 并发会话仍会同时写同一工作树，因此门禁必须基于**索引**而非工作树快照判断「本次提交」。

## Acceptance Criteria

### AC-1: 计数面单独变更被阻断
- **Type**: `rule`
- **Given**: HEAD 为 772 束，工作区新增一个未跟踪知识包目录但未 `git add`
- **When**: 仅暂存 `projects/awesome-okf-xs/doc/bundles/index.md` 的计数改动并运行门禁
- **Then**: 门禁退出码 1，输出指出「计数面变更 + 新增束目录未入库」并列出差值来源
- **Pass Condition**: 夹具运行退出码为 1，且输出含该目录名与「未暂存」判定
- **Evidence**: 夹具测试输出 + 断言代码位置

### AC-2: 目录单独变更被阻断
- **Type**: `rule`
- **Given**: HEAD 为 772 束，暂存一个新增知识包目录（含 `index.md` 与 `concepts/`）
- **When**: 不暂存任何计数面文件运行门禁
- **Then**: 门禁退出码 1，输出「缺少计数面文件」清单与期望新计数 773
- **Pass Condition**: 夹具运行退出码为 1，清单覆盖 `projects/awesome-okf-xs/doc/bundles/index.md`、`projects/awesome-okf-xs/doc/index.md`、`projects/awesome-okf-xs/README.md`、`projects/awesome-okf-xs/doc/bundles-knowledge-system.md`
- **Evidence**: 夹具测试输出 + 断言代码位置

### AC-3: 同批且数值正确被放行
- **Type**: `rule`
- **Given**: 同时暂存 1 个新增束目录与全部计数面，且各面数值均为 773
- **When**: 运行门禁
- **Then**: 退出码 0，无阻断输出
- **Pass Condition**: 夹具退出码 0；真实子仓干净状态运行退出码 0（无假红）
- **Evidence**: 两份运行记录

### AC-4: 数值不符时给出机械期望值
- **Type**: `rule`
- **Given**: 同批提交但 `projects/awesome-okf-xs/README.md` 仍写 772、其余面写 773
- **When**: 运行门禁
- **Then**: 退出码 1，输出定位到 `projects/awesome-okf-xs/README.md` 的具体位置（徽章 alt / 正文 / 表格）与期望值 773
- **Pass Condition**: 输出含文件、行号与期望值；门禁未修改任何文件（`git status` 与运行前一致）
- **Evidence**: 夹具输出 + 运行前后 `git status --porcelain` 对比

### AC-5: 豁免必须留痕
- **Type**: `rule`
- **Given**: 一处真实的计数面不一致
- **When**: 使用 `--allow <原因>` 或 `COUNT_SURFACE_GATE=off` + `Gate-Skip:` 提交信息
- **Then**: 门禁放行并输出豁免原因；未提供原因时仍以退出码 1 阻断
- **Pass Condition**: 两条用例（有原因/无原因）结果分别为 0 与 1，且豁免输出含原因原文
- **Evidence**: 夹具测试断言

### AC-6: 门禁可诊断性与性能
- **Type**: `rubric`
- **Dimension**: 失败输出是否让维护者无需二次推导即可修复；以及单次运行耗时
- **Scale**: 1-5
- **Anchors**: 1 = 只说「不一致」；3 = 给出文件与期望值；5 = 给出文件、行号、期望值、差值来源与一条可复制的修法命令，且实测 < 2s
- **Pass Threshold**: >= 4
- **Evidence**: 真实子仓运行日志与计时输出

## Open Questions

- [ ] 钩子挂载点：挂在子仓 `.git/hooks/pre-commit`，还是父仓 `.agents/scripts/hooks/pre_commit.py` 内按路径分派？需在 Task 1 取证后定。
- [ ] 是否把「父仓 gitlink 可达性」并入同一门禁？本 spec 暂列为 Non-Goal，但同一复盘的第二层问题（指针指向远端不存在提交）可能值得单独立项。
- [ ] 计数面清单是否包含各域/组 `index.md` 的「N 束」描述文本？当前只列文件级，行级覆盖需按误报率再评估。
