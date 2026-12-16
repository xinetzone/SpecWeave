# 提交前门禁：目录与计数面同批入库校验 - The Implementation Plan (Decomposed and Prioritized Task List)

## Task 1: 取证钩子作用域与计数面清单
- **Status**: `pending`
- **Priority**: high
- **Depends On**: None
- **Description**:
  - 只读取证：子仓 `projects/awesome-okf-xs/.git/hooks` 是否已有 pre-commit；父仓 `.agents/scripts/hooks/pre_commit.py` 对子仓路径是否可见、是否会被触发
  - 列出计数面清单及其行级锚点（总索引 frontmatter/计数行/域节标题/分组表/toctree；`projects/awesome-okf-xs/doc/index.md`；`projects/awesome-okf-xs/README.md` 徽章 alt、正文、表格；`projects/awesome-okf-xs/doc/bundles-knowledge-system.md`；域/组 `index.md` 的「N 束」文本）
  - 记录一次真实 `git commit` 时钩子的调用栈证据（在临时夹具仓库复现，不污染真仓）
- **Acceptance Criteria Addressed**: AC-1, AC-2
- **Test Requirements**:
  - `rule` TR-1.1: 产出「钩子挂载点结论 + 计数面清单表」，每项注明文件与行级锚点，且有命令与输出佐证
  - `rule` TR-1.2: 记录子仓与父仓两种提交路径下钩子是否执行的实测结果（执行/未执行/条件执行三态择一）
- **Notes**: 本任务只做取证，不改任何文件；钩子挂载点结论写入 spec.md 的 Open Questions 收敛结果

## Task 2: 抽取共享束计数实现
- **Status**: `pending`
- **Priority**: high
- **Depends On**: Task 1
- **Description**:
  - 从 `projects/awesome-okf-xs/scripts/check-bundles-index.py` 抽取「锚点束/导航目录/叶子束/marker 目录」判定为可复用函数（优先落在 `.agents/scripts/lib/` 共享库）
  - 保证抽取后原脚本行为不变（回归对比同一仓库的输出一致）
  - 提供「给定 git 树对象（或路径集合）→ 束计数」的纯函数接口，供门禁复用
- **Acceptance Criteria Addressed**: AC-1, AC-2, AC-3
- **Test Requirements**:
  - `rule` TR-2.1: 抽取前后对同一工作树运行 `check-bundles-index.py`，退出码与计数输出逐字一致
  - `rule` TR-2.2: 共享函数对「锚点组 / 导航目录 / 叶子束 / marker 目录」四类各有一个单测夹具，结果与现有脚本口径相同
- **Notes**: 禁止复制规则文本；若抽取成本过高，改为「import 现有脚本模块」并在 spec 中记录取舍

## Task 3: 实现暂存集解析
- **Status**: `pending`
- **Priority**: high
- **Depends On**: Task 1
- **Description**:
  - 解析 `git diff --cached --name-status` 得到新增/删除路径集合
  - 解析 `git ls-tree -r HEAD` 得到基线树，计算「本次净新增束数」
  - 输出结构化结果：`{added_bundles, removed_bundles, changed_count_files}`，供判定层消费
  - 支持 `--range <base>..<head>` 供 PR 预检复用（复用同一解析器）
- **Acceptance Criteria Addressed**: AC-1, AC-2
- **Test Requirements**:
  - `rule` TR-3.1: 夹具仓库中「新增 1 束」「删除 1 束」「仅改正文」三种暂存集解析结果与预期集合逐项相等
  - `rule` TR-3.2: `--range` 模式与 `--staged-only` 模式对同一变更给出相同束集合
- **Notes**: 只读 git 索引，不调用 `git add`；解析失败时以退出码 2 告警而非误判

## Task 4: 实现双向判定与期望值推导
- **Status**: `pending`
- **Priority**: high
- **Depends On**: Task 2, Task 3
- **Description**:
  - 判定 A：`changed_count_files` 非空且净新增束数为 0 → 阻断，列出未入库目录与差值
  - 判定 B：净新增束数非 0 且计数面缺项 → 阻断，列出缺失文件与期望值
  - 判定 C：同批但数值不符 → 阻断，按文件+行号输出「实际值 / 期望值 / 差值来源」
  - 期望值 = HEAD 束计数 + 净新增束数；覆盖 spec FR-3 列出的全部计数面
- **Acceptance Criteria Addressed**: AC-1, AC-2, AC-3, AC-4
- **Test Requirements**:
  - `rule` TR-4.1: 夹具场景「只改计数面」输出含未入库目录名且退出码 1
  - `rule` TR-4.2: 夹具场景「只加目录」输出的缺失清单覆盖四个基线文件且期望值为 773
  - `rule` TR-4.3: 夹具场景「同批但 README 滞后」定位到 README 的具体位置并给出期望值
  - `rule` TR-4.4: 门禁运行前后 `git status --porcelain` 与 `git diff --cached --name-only` 完全不变
- **Notes**: 报错文案必须含一条可直接复制的修法命令（如 `git add <路径>` 或「把 N 改为 M」）

## Task 5: 实现 CLI、退出码与豁免通道
- **Status**: `pending`
- **Priority**: medium
- **Depends On**: Task 4
- **Description**:
  - 新建 `.agents/scripts/git-repo/check-count-surface-sync.py`，参数：`--path`、`--staged-only`、`--range`、`--allow <原因>`、`--json`、`--verbose`、`--self-test`
  - 退出码契约：`0` 通过 / `1` 不一致 / `2` 环境不可用
  - 豁免：`--allow <原因>` 或 `COUNT_SURFACE_GATE=off` + 提交信息 `Gate-Skip: <原因>`；无原因仍阻断
  - 复用 `.agents/scripts/lib/` 的 CLI 与输出约定，不重复实现通用解析
- **Acceptance Criteria Addressed**: AC-5, AC-6
- **Test Requirements**:
  - `rule` TR-5.1: `--allow "原因"` 放行并回显原因；`COUNT_SURFACE_GATE=off` 但提交信息无 `Gate-Skip:` 时仍退出 1
  - `rule` TR-5.2: `--json` 输出含 `status`、`staged_bundles`、`changed_count_files`、`violations[]`、`expected_total`
  - `rule` TR-5.3: `--self-test` 在临时仓库内自建三种场景并返回 0
- **Notes**: 遵循仓库 Python 红线（禁止 `from __future__ import annotations`）

## Task 6: 夹具与 pytest 覆盖
- **Status**: `pending`
- **Priority**: high
- **Depends On**: Task 5
- **Description**:
  - 在 `.agents/scripts/tests/` 下新增测试文件，用 `tmp_path` 构造最小 git 仓库夹具（含 1 域 1 组 1 束）
  - 覆盖 AC-1~AC-5 的全部夹具场景，并断言门禁只读
  - 增加一条「真实子仓干净状态 → 退出码 0」的集成用例（可通过 marker 跳过非本机环境）
- **Acceptance Criteria Addressed**: AC-1, AC-2, AC-3, AC-4, AC-5
- **Test Requirements**:
  - `rule` TR-6.1: 三个核心场景用例全绿，且「改前红」证明：临时移除判定逻辑后对应用例失败
  - `rule` TR-6.2: 只读断言：运行前后索引与工作区哈希一致
  - `rule` TR-6.3: 真实子仓集成用例退出码 0（当前 776 束干净状态）
- **Notes**: 夹具禁止写入真实仓库；测试目录引用遵循「文件+形态」识别规则

## Task 7: 接入 pre-commit 并完成登记
- **Status**: `pending`
- **Priority**: medium
- **Depends On**: Task 6
- **Description**:
  - 按 Task 1 结论把门禁接入对应钩子（子仓 `pre-commit` 或父仓分派），并确保 `--no-verify` 之外的豁免路径可用
  - 在 `.agents/scripts/README.md` 与 `capability-registry` 中登记新脚本（若归入 `git-repo/`）
  - 回填本 spec 的 `tasks.md` 证据、`review.md` 检查点，并把复盘报告 §8 A-1 行更新为「已完成（含提交哈希）」
- **Acceptance Criteria Addressed**: AC-3, AC-5, AC-6
- **Test Requirements**:
  - `rule` TR-7.1: 在真实仓库构造一次「只暂存计数面」的提交尝试，钩子阻断且提示修法
  - `rule` TR-7.2: 登记面检查脚本（`check-script-registration` 或等价）通过，无漏登记
  - `rule` TR-7.3: 复盘报告 A-1 行状态与提交哈希一致（可点击、可回溯）
- **Notes**: 钩子接入后需在 CI 保留同一门禁的 `--range` 形态，避免本地绕过导致漂移再次发生
