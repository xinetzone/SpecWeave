---
name: scoped-submodule-commit
version: 1.0.0
description: 在真实嵌套子模块仓库中执行作用域钉死的 gitlink 指针提交与按序推送：只读预检（暂存区/钩子链/远端可达性）→ 点名暂存子模块路径 → 路径级 git commit -F 提交 → 最内层先推的分层推送 → ls-remote 与 ls-tree 逐字节验收。当用户提到「子模块指针提交」「gitlink 前移」「嵌套子模块推送」「更新 submodule 指针」「子模块提交父仓推送」「分层推送顺序」「detached HEAD 子模块」时，必须使用此技能。不用于沙箱预演、共享分支 merge/rebase 门禁、同一文件混合改动拆分或普通单仓原子提交。
argument-hint: "<submodule-path> [parent-repo]"
user-invocable: true
paths:
  - ".agents/skills/scoped-submodule-commit/**"
title: "嵌套子模块作用域提交与分层推送"
x-toml-ref: "../../../.meta/toml/.agents/skills/scoped-submodule-commit/SKILL.toml"
metadata:
  source: "本会话（2026-11-26）mystx→xuanspace→SpecWeave 三层嵌套子模块指针提交与按序推送实测"
writes-state: false
---

# 嵌套子模块作用域提交与分层推送

本技能只做一件事：在**真实仓库**里，把一个嵌套子模块的新提交，沿「子仓提交/推送 → 父仓 gitlink 前移 → 父仓推送」的顺序安全落地，且每次提交的作用域被路径参数钉死，不借道「工作区干净」这种不可靠假设。它不预演流程、不处理合并冲突、不拆分同文件改动。

## 1. 这个技能解决什么

嵌套子模块操作有两类高发事故，且都在「看起来成功」处爆炸：

| 事故 | 典型现场 |
|---|---|
| 提交混入无关改动 | 裸 `git commit` 或 `git add .` 把工作区里其他会话的改动、不相关 dirty 子模块一并带入 |
| 父仓引用不可达提交 | 先推父仓后推子仓（或漏推子仓），父仓远端的 gitlink 指向一个任何人都拉不到的对象 |

配套的隐性坑还有：子模块处于 detached HEAD、工作区 `-dirty` 后缀污染判断、pre-commit 被与 gitlink 无关的历史卫生债务拦截、HTTPS 通道超时被误判为远端不可达。

> **为什么需要独立技能而不是直接套用原子提交？** 普通原子提交面对的是单仓文件改动；子模块提交的暂存对象是 `160000` 模式的 gitlink（一个 40 字节 SHA 指针），验收对象是**多仓远端之间的引用可达性**，且推送顺序本身就是正确性条件。把单仓纪律原样套过来，会漏掉「最内层先推」和「gitlink 链逐字节对账」这两个硬约束。

## 2. 适用与不适用

### 2.1 决策树

```text
需要在真实仓库提交子模块指针 / 推送嵌套链？
├─ 只想先验证流程能不能跑通、不碰真实仓库
│  └─ 转 git-sandbox-rehearsal 搭一次性沙箱预演
├─ 真实仓库 + 单个 gitlink 指针、改动可按路径隔离
│  └─ 用本技能：S1 预检 → S6 验收全流程
├─ 真实仓库 + 共享分支落后上游，需要先 merge/rebase
│  └─ 先过 shared-branch-merge-push-gate，过门后回到本技能做提交
├─ 同一文件里混了两类改动，需要非交互拆分
│  └─ 先转 atomic-commit-mixed-file-split，拆完再回本技能
├─ 共享工作树里有其他会话进行中的 rebase/merge
│  └─ 先转 shared-worktree-rebase-write-guard 判定可写面
└─ 普通单仓提交、不涉及子模块
   └─ 转 atomic-commit-cmd / git-commit-helper
```

### 2.2 移交边界

| 任务 | 交给 |
|---|---|
| 不碰真实仓库的沙箱重放与断言 | `git-sandbox-rehearsal` |
| 共享分支 fetch/merge/rebase 六道推送门与并发保护 | `shared-branch-merge-push-gate` |
| 同一文件两类改动的非交互拆分 | `atomic-commit-mixed-file-split` |
| 共享工作树中隔离他人未提交改动 | `scoped-commit-shared-worktree` |
| 并发 rebase/merge 进行中的写入防护 | `shared-worktree-rebase-write-guard` |
| 常规单仓原子提交 | `atomic-commit-cmd` |

**不适用**：纯只读的子模块现状审计、需要改写子仓历史的操作、任何 force 推送诉求（本技能一律拒绝）。

## 3. 输入与前置

| 输入 | 说明 | 缺失时 |
|---|---|---|
| 子模块路径 | 相对父仓根的 pathspec，如 `projects/xuanspace/libs/mystx` | 先询问，禁止猜路径 |
| 目标 SHA | 父仓 gitlink 应前移到的子仓提交 | 用 `git -C <sub> rev-parse HEAD` 现取 |
| 嵌套层级 | 链路涉及的仓库序列（内层→外层） | 按 `.gitmodules` 与 `git rev-parse --show-superproject-working-tree` 现推 |

前置环境（Windows 统一用 PowerShell 7.4+，禁止 Windows PowerShell 5.1）：

```powershell
$env:GIT_TERMINAL_PROMPT = '0'
$env:GIT_SSH_COMMAND = 'ssh -o BatchMode=yes -o ConnectTimeout=20'
git --version
```

`GIT_TERMINAL_PROMPT=0` 让凭据缺失时直接失败而不是挂起等待输入；`BatchMode=yes` 禁用交互式认证，`ConnectTimeout=20` 防止 SSH 握手无限等待。两个变量在收尾阶段必须清除，无残留。

> **为什么预检第一步是枚举钩子而不是直接看 status？** 本仓 pre-commit 是一条多检查链（放置校验 → temp 生命周期 → 敏感信息 → 模式 V2 → PEP563 → Ruff → 并发安全，以仓库 `.git/hooks/` 与钩子配置的实际枚举为准）。历史卫生债务（例如超期 `.temp/` 文件）会拦截与它完全无关的 gitlink 提交。先枚举钩子、先跑只读预检，等于在任何写操作之前完成一次 dry-run，把拦截点暴露在暂存之前而不是提交失败之后。

## 4. S1 只读预检（零写入，等价 dry-run）

按从外到内的顺序对链路上每个仓库执行：

```powershell
# 1) 工作区与分支现状
git -C <repo> status --short --branch

# 2) 暂存区必须为空（或只含本会话此前已登记的预期条目）
git -C <repo> diff --cached --name-only

# 3) 枚举实际生效的钩子链
git -C <repo> config --get core.hooksPath
Get-ChildItem <repo>/.git/hooks -File | Where-Object Name -notmatch '\.sample$'

# 4) 父仓视角的 gitlink 差异（确认确实是指针移动）
git -C <parent> diff -- <submodule-path>

# 5) 目标 SHA 在子仓远端是否可达（关键预检，先证可达再谈提交）
git -C <sub> ls-remote origin refs/heads/main
```

预检通过判据：

- 目标 SHA 已存在于子仓远端（ls-remote 输出包含该 SHA），或本轮计划先在子仓产生并推送该提交；
- 暂存区无意外条目；不相关的 dirty 子模块（如其他工作目录的 tvm-ffi）保持不动，不做清理也不暂存；
- 钩子链已枚举并记录，可能拦截的检查项已预判出处置方案。

## 5. S2 点名暂存与索引核对

只暂存目标路径，禁止 `git add .` 与 `git add -A`：

```powershell
git -C <parent> add -- <submodule-path>
git -C <parent> ls-files -s -- <submodule-path>
```

`ls-files -s` 的合格输出形态：

```text
160000 <40位干净SHA> 0	<submodule-path>
```

核对要点：

1. 模式字段必须是 `160000`（gitlink），不是 `100644`/`100755` 文件模式；
2. SHA 必须是**干净 SHA**，与子仓 `rev-parse HEAD` 完全一致；
3. `git status` 里子模块若带 `-dirty`/`modified content` 后缀，只描述工作区状态——未提交内容不进索引，索引仍记录干净 SHA；不要为了消后缀而乱 stash 或清理子模块工作区。

> **为什么信任 `ls-files -s` 而不是 `git status` 的文字描述？** status 是面向人类的摘要，会把子模块工作区脏、新提交、跟踪分支偏移混成一行文案；`ls-files -s` 直接打印索引对象的模式与 SHA，是暂存内容的机械证据。提交作用域是否干净，只能由索引证据回答。

## 6. S3 路径级提交

提交信息用 UTF-8 无 BOM 临时文件承载中文正文，提交命令带 pathspec 钉死作用域：

```powershell
$msg = @"
chore(libs): 前移 <submodule-name> 指针至 <短SHA>

<为什么前移：对应子仓哪条已推送提交、解决什么问题>
"@
$tmp = Join-Path $env:TEMP "commit-msg-$(Get-Date -Format yyyyMMddHHmmss).txt"
[System.IO.File]::WriteAllText($tmp, $msg, (New-Object System.Text.UTF8Encoding($false)))

git -C <parent> commit -F $tmp -- <submodule-path>
Remove-Item $tmp
```

纪律：

- 禁止裸 `git commit`（不带 pathspec 时会提交暂存区全部条目，作用域失控）；
- 禁止 `--no-verify`（钩子问题走 S4 的文档化单检查开关）；
- 提交信息遵循 Conventional Commits，主体中文；
- 临时文件提交后立即删除，收尾检查无残留；
- Bash 环境等价写法是 heredoc 写入临时文件后 `git commit -F "$tmp" -- <path>`，同样要求无 BOM。

> **为什么 `-F` 临时文件加路径钉死，而不是 `-m` 或裸提交？** 中文多行提交信息经命令行参数传递时，PowerShell 5.1 的默认编码是 UTF-16，跨层引号转义也会破坏正文；`-F` 配合显式 `UTF8Encoding($false)` 让字节确定。尾部 `-- <path>` 是最后一道作用域保险：即使暂存区混入意外条目，pathspec 之外的内容也不会进入本次提交。

## 7. S4 pre-commit 钩子分诊

钩子失败时先读完整报错，按检查项归因，禁止一律跳过：

| 拦截类型 | 处置 |
|---|---|
| 与 gitlink 无关的历史卫生债务（如超期 `.temp/` 文件） | 取得用户明确授权后，使用文档化的单检查开关，如 `$env:TEMP_LIFECYCLE_CHECK_SKIP='1'`，仅跳过这一项，其余检查全量保留 |
| 敏感信息扫描（gitleaks 未安装等环境缺失） | gitlink 提交无文件内容差异，该检查对纯指针变更直接 PASS；如实记录环境缺失，不伪造安装 |
| 本次改动自身触发的格式/规范检查 | 修内容，重跑预检后重新提交，不得跳过 |
| 任何不明失败 | 保留完整输出，停止并上报，禁止反复重试 |

单检查开关使用纪律：

1. 必须有仓库内文档化依据（检查脚本自身声明的跳过变量），不得自创环境变量；
2. 授权、使用、清除三个动作都要在交付报告中留痕；
3. 提交成功后立即 `Remove-Item Env:TEMP_LIFECYCLE_CHECK_SKIP`，并回读确认已清除、无残留；
4. `check-temp-lifecycle.py --clean` 只清理**合规的过期项**，对不合规项无效——不要用它替代归因。

## 8. S5 分层推送（最内层先推是铁律）

### 8.1 推送顺序

嵌套链按「最内层 → 最外层」推送。以三层链 mystx → xuanspace → SpecWeave 为例：

```text
第 1 步：mystx（最内层子仓）
第 2 步：xuanspace（中间仓，其 gitlink 指向 mystx 新 SHA）
第 3 步：SpecWeave（最外层父仓，其 gitlink 指向 xuanspace 新 SHA）
```

> **为什么顺序反了就是事故？** 父仓推送后，其远端 gitlink 立刻对所有协作者可见。若该 SHA 指向的子仓提交尚未推送，任何克隆/拉取者都会得到 `fetched in submodule but it did not contain ...` 的不可达对象，且这种破损不会在推送者本机暴露——本机对象库里什么都有。最内层先推把「引用先于对象可见」的窗口降为零。

### 8.2 单仓推送三步门

每个仓库推送前依次执行，任一不过即停止：

```powershell
git -C <repo> fetch origin
# 1) 分歧度：必须是「只领先、不落后」，输出形如 N<TAB>0
git -C <repo> rev-list --left-right --count HEAD...origin/main
# 2) fast-forward 证据：退出码必须为 0
git -C <repo> merge-base --is-ancestor origin/main HEAD
# 3) 推送
git -C <repo> push origin HEAD:main
```

`rev-list` 读数解释：`N 0` 可推；`0 0` 先确认刚 fetch 过否则是陈旧读数；`0 N` 落后，停止并转共享分支门禁；`N M` 分叉，停止交用户决定。全程禁止 `--force` 与 `--force-with-lease` 之外的强推，本技能连后者也不使用。

### 8.3 detached HEAD 子模块

推送前先探测：

```powershell
git -C <sub> symbolic-ref -q HEAD   # detached 时退出非零、无输出
git -C <sub> branch -vv
```

detached 状态下提交不挂任何分支，直接推 HEAD 虽可成功但无人继承。须先确认目标分支与上游跟踪关系（checkout 既有分支或基于当前 SHA 创建跟踪分支），再走三步门。分离 HEAD 的分支归属问题无法判定时，停止并上报，不替用户决定分支名。

## 9. S6 逐字节验收与幂等重入

### 9.1 验收命令

```powershell
# 每个仓库：远端 main 必须与本地 HEAD 逐字节一致
git -C <repo> ls-remote origin refs/heads/main
git -C <repo> rev-parse HEAD

# 父仓：gitlink 必须指向下一层远端 head
git -C <parent> ls-tree HEAD -- <submodule-path>
```

整条链路从最内层向外逐层对账：每层 `ls-tree` 输出的 SHA == 下一层 `ls-remote` 的 main SHA == 下一层本地 HEAD。三个值全等才算闭环。

### 9.2 通道降级（不改配置）

HTTPS（443）出现 connection reset/timeout 时，不修改仓库 remote 配置，改用 SSH URL 做等价核验：

```powershell
git ls-remote git@github.com:<org>/<repo>.git refs/heads/main
```

SSH 输出中的 post-quantum key exchange 等 WARNING 行是非阻塞噪声，判据是命令退出码与 SHA 是否正确，不要把 WARNING 当失败。

### 9.3 幂等重入保证

| 命令 | 重复执行的预期行为 |
|---|---|
| S1 全部探针 | 纯只读，结果幂等，可随时复跑做收尾验证 |
| `git add -- <path>` | 索引已记录同一 SHA 时无变化、无新条目 |
| `git commit -F ... -- <path>` | 无暂存变化时 `nothing to commit`，不产生空提交 |
| `git push origin HEAD:main` | 远端已是同一 SHA 时 `Everything up-to-date` |
| `ls-remote` / `ls-tree` | 纯只读，重复对账结果必须一致 |

中断后重入：先重跑 S1 取证当前状态，再按「内层 → 外层」找到第一个未满足 `ls-remote == HEAD` 的仓库，从该层继续，禁止盲目从头重推。

> **为什么 ls-remote 是远端真值的唯一来源？** `rev-list`、`ls-tree origin/main` 读的都是本地 remote-tracking 引用，不联网就可能是 fetch 前的旧值；只有 `ls-remote` 实时查询远端。推送是否真的成功，本地引用说了不算，远端实时应答才算。

## 10. 失败处理矩阵

| 现象 | 原因 | 处置 |
|---|---|---|
| pre-commit 被超期 `.temp/` 拦截 | 与 gitlink 无关的历史卫生债务 | 授权后 `TEMP_LIFECYCLE_CHECK_SKIP=1` 单检查跳过，提交后立即清除 |
| `--clean` 跑完拦截依旧 | 它只清合规过期项，不合规项需人工归因 | 定位具体文件归属，不把 `--clean` 当万能修复 |
| gitleaks 未安装 | 本机环境缺失 | 纯 gitlink 无内容差异，该项直接过；报告如实记录 |
| `git add` 后 `nothing to commit` | 子模块工作副本 HEAD 未移动 | 先在子仓 fetch + checkout 目标 SHA，再回父仓暂存 |
| push 被拒 `non-fast-forward` | 远端已领先 | 停止，转 shared-branch-merge-push-gate，禁止 force |
| HTTPS ls-remote 超时/reset | 443 通道故障 | SSH URL 等价核验，不改 remote 配置 |
| 命令无输出挂起 | 交互式凭据/SSH 握手等待 | 确认 GIT_TERMINAL_PROMPT 与 BatchMode 已设置 |
| `rev-list` 显示 `0 0` 但 push 被拒 | fetch 前的陈旧读数 | 重新 fetch 后复核 |
| 子模块 symbolic-ref 失败 | detached HEAD | 先确认/创建跟踪分支再推送 |
| 索引 SHA 与子仓 HEAD 不一致 | 暂存后子仓 HEAD 又移动 | 重新 `git add -- <path>` 并再次 `ls-files -s` 核对 |
| 中文提交信息乱码 | 临时文件编码错误 | 用 UTF8Encoding($false) 重写，禁止 PS 5.1 默认编码 |

## 11. Gotchas

1. 父仓 gitlink 记录的是**子模块工作副本当前 HEAD**，不是子模块远端的 head；子仓推送后父仓不会自动感知。
2. 工作区 `-dirty` 后缀不进索引，索引只存干净 SHA；别为消后缀做破坏性清理。
3. 「最内层先推」是正确性条件不是风格偏好；反向推送会制造远端不可达引用。
4. `rev-list` 与 `ls-tree origin/...` 都只读本地引用，不 fetch 就可能读到旧值，`0 0` 可能是假安全。
5. `--no-verify` 一次绕过整条钩子链；文档化单检查开关只跳过一项且必须留痕，二者不等价。
6. `check-temp-lifecycle.py --clean` 对不合规项无效，跑了不等于问题解决。
7. detached HEAD 下 `push HEAD:main` 可能成功，但提交不挂任何本地分支，后续维护者找不到它。
8. HTTPS 443 不通不等于远端不可达；SSH 通道的 ls-remote 是等价证据，且不需要改 remote 配置。
9. SSH 的 WARNING 与致命错误靠退出码区分；看到 post-quantum 字样不要误判失败。
10. 不相关的 dirty 子模块应保持不动；作用域钉死依赖 pathspec，而不是「工作区全部干净」这个不可能稳定满足的前提。
11. 裸 `git commit` 会提交暂存区全部条目；尾部 `-- <path>` 是提交阶段的最后一道保险，不能省。
12. PowerShell 5.1 默认文本编码是 UTF-16，即使在 pwsh7 中也应显式构造无 BOM 的 UTF8 编码对象。
13. 父仓 pre-commit 链可能随仓库演进增减检查项，S1 的实际枚举结果优先于本技能列出的历史链条。

## 12. 安全检查清单

- [ ] 已确认 S1 预检全部跑在只读命令上（status/diff/ls-files/ls-remote），预检阶段零写入、零提交、零推送。
- [ ] 已确认暂存区除目标 gitlink 外无其他条目，不相关 dirty 子模块保持原样未动。
- [ ] 已检查 `ls-files -s` 输出为 `160000` 模式且索引记录的是干净 SHA，与子仓 HEAD 完全一致。
- [ ] 已验证目标 SHA 经 `ls-remote` 在子仓远端可达，不可达时先推子仓再动父仓。
- [ ] 已确认提交命令为 `git commit -F <tmp> -- <path>` 路径钉死形态，未使用裸 commit、`git add .` 或 `--no-verify`。
- [ ] 已检查提交信息临时文件为 UTF-8 无 BOM，提交后文件已删除、无残留。
- [ ] 已枚举实际生效的 pre-commit 钩子链；若动用单检查跳过开关，已取得用户明确授权，且提交后环境变量已清除、无残留。
- [ ] 已验证每仓推送前 fetch 后 `rev-list` 计数为 `N 0`，且 `merge-base --is-ancestor origin/main HEAD` 退出码为 0。
- [ ] 已确认推送顺序严格遵循最内层→最外层，不存在父仓先于子仓推送的窗口。
- [ ] 已验证每仓 `ls-remote` 的 main SHA 与本地 `rev-parse HEAD` 逐字节一致。
- [ ] 已检查父仓 `ls-tree` 的 gitlink 链逐层指向下一层远端 head，三层 SHA 全等。
- [ ] 已确认全程未使用 force 推送、未修改 remote 配置、未写入任何 global git 配置。
- [ ] 收尾验证：交付报告中每个 SHA 均来自命令实测输出，未验证项与环境缺失项明确标注，不以「命令没报错」代替断言。

## 13. 相邻技能与变更记录

### 13.1 相邻技能

- `git-sandbox-rehearsal`：真实操作之前的沙箱预演，本技能是其在真实仓库的对应执行面。
- `shared-branch-merge-push-gate`：共享分支的合并与推送并发门；本技能假设分支可 fast-forward，过门需求移交它。
- `atomic-commit-mixed-file-split`：同文件混合改动拆分完成后，gitlink 提交阶段回到本技能。
- `atomic-commit-cmd` / `git-commit-helper`：不含子模块的常规单仓原子提交。

### 13.2 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0.0 | 2026-11-26 | 首次创建。萃取自 mystx→xuanspace→SpecWeave 三层嵌套链实测：xuanspace 提交 `chore(libs): 前移 mystx 指针至 3ce4628`，两仓推送后 ls-remote 与本地 HEAD 逐字节一致；同步修复 git-sandbox-rehearsal、atomic-commit-mixed-file-split、shared-branch-merge-push-gate 三个技能对本技能名的 9 处悬空引用。本包不含 scripts：流程本质是有界 git 命令序列与断言，脚本维护成本高于收益。 |
