---
name: scoped-commit-shared-worktree
version: 1.0.0
description: 在多个会话/多人共用的工作树里只提交自己的改动，并在提交后用哈希守恒证明他人未提交内容一字未动：基线快照（status/diff/stash/未跟踪清单）→ 归属判定与路径隔离 → 点名暂存并机械比对索引 → 路径级 commit 钉死 → 提交后守恒验证。当用户提到「共享工作树」「混杂工作区提交」「只提交我的改动」「别把别人的改动带进去」「暂存隔离」「工作区有别人的改动」「提交后别人的改动还在吗」时，必须使用此技能。不用于同一文件内两类改动拆分（用 atomic-commit-mixed-file-split）、子模块指针提交（用 scoped-submodule-commit）、rebase 进行中的写入判定（用 shared-worktree-rebase-write-guard）或共享分支合并推送门（用 shared-branch-merge-push-gate）。
argument-hint: "<path> [path...] [--repo <path>]"
user-invocable: true
paths:
  - ".agents/skills/scoped-commit-shared-worktree/**"
title: "共享工作树的作用域提交与守恒验证"
x-toml-ref: "../../../.meta/toml/.agents/skills/scoped-commit-shared-worktree/SKILL.toml"
metadata:
  source: "本会话（2026-11-26）SpecWeave 主仓实测：工作区同时存在他人未提交的两个 dirty 子模块与未跟踪 index.rst，本次仅按路径写入与核对，未提交"
writes-state: false
---

# 共享工作树的作用域提交与守恒验证

共享工作树里，「工作区干净」不是一个可以等到的状态。别的会话正在写文档、另一个 agent 正在跑实验、某个子模块停在别人的调试提交上——这些都会长期存在。本技能只做一件事：**证明本次提交只包含我的路径，且提交之后别人的东西一个字节都没变。**

## 1. 这个技能解决什么

| 事故 | 现场 |
|---|---|
| 顺手提交了别人的半成品 | `git add -A` / `git commit -a` 把工作区里不属于你的改动一起带走 |
| 为了让提交「干净」而销毁证据 | `git checkout -- .`、`git reset --hard`、裸 `git stash` 把别人未提交的工作抹掉或藏起来 |
| 事后无法自证清白 | 提交完只说「应该没动别人的」，拿不出前后对比证据 |

第三类最隐蔽：前两类会当场报错或被人发现，第三类只会在几小时后由另一个人发现自己写的东西不见了。

> **为什么需要独立技能而不是直接用原子提交？** 原子提交回答的是「这次提交是否单一职责」；共享工作树回答的是「这次提交是否只碰了我的路径，而且没碰别人的」。前者看内容语义，后者看路径集合与前后哈希守恒。二者的验收对象不同，混用会出现「提交信息很规范，但把别人的改动带走了」这种两边都判通过的漏洞。

## 2. 适用与不适用

### 2.1 决策树

```text
工作区里有不属于我的改动，现在要提交我自己的部分？
├─ 我的改动和别人的改动落在不同文件
│  └─ 用本技能：S1 基线 → S2 归属判定 → S3 点名暂存 → S4 路径级提交 → S5 守恒验证
├─ 我的改动和别人的改动落在同一个文件里
│  └─ 先转 atomic-commit-mixed-file-split 拆出只含单一关注点的中间态，再回本技能
├─ 我要提交的是子模块 gitlink 指针
│  └─ 先过 readonly-submodule-audit-to-commit 审计，再由 scoped-submodule-commit 执行
├─ 仓库正处于 rebase/merge/cherry-pick 中途
│  └─ 先转 shared-worktree-rebase-write-guard 判定可写面，本技能暂停
├─ 分支落后或已分叉，需要先合并再推
│  └─ 转 shared-branch-merge-push-gate，过门后回到本技能提交
└─ 工作区只有我自己的改动、无并发写入
   └─ 转 atomic-commit-cmd / git-commit-helper（不必背本技能的守恒开销）
```

### 2.2 移交边界

| 任务 | 交给 |
|---|---|
| 同文件两类改动的非交互拆分 | `atomic-commit-mixed-file-split` |
| 子模块状态审计与 gitlink 提交 | `readonly-submodule-audit-to-commit`、`scoped-submodule-commit` |
| rebase/merge 进行中的写入判定 | `shared-worktree-rebase-write-guard` |
| 共享分支 fetch/merge/推送门 | `shared-branch-merge-push-gate` |
| 工作区只有自己改动的常规提交 | `atomic-commit-cmd` |

**不适用**：`git clean`、`git reset --hard`、`git checkout -- .`、`git stash` 清理类诉求——本技能不执行任何会改变非目标路径内容的命令，包括「先清理干净再提交」。

## 3. 输入（先写下来，再动手）

| 变量 | 含义 | 缺失时 |
|---|---|---|
| `REPO` | 仓库根，默认当前目录 | 从 `git rev-parse --show-toplevel` 现取 |
| `MINE` | 本次要提交的路径集合（可多条） | 必须显式列出，禁止用「全部已修改」代替 |
| `BRANCH` | 目标分支 | `git symbolic-ref --short -q HEAD` |
| `OTHERS` | 已知属于他人的路径（可选，用于重点盯防） | 留空则把所有非 `MINE` 路径视为他人 |

> **为什么先把 `MINE` 写成路径集合？** 归属判定是一个集合运算：索引里出现的每个路径，要么在 `MINE` 中，要么必须保持原样。没有这个集合，「只提交我的改动」就退化成一句无法验证的口号。

## 4. S1 基线快照（只读，preview 阶段）

在**任何写操作之前**取一次快照，全部落盘保存，供 S5 逐条对照：

```powershell
$REPO = git rev-parse --show-toplevel
$BASE = Join-Path $env:TEMP "wt-baseline-$(Get-Date -Format yyyyMMddHHmmss)"
New-Item -ItemType Directory -Path $BASE | Out-Null
git -C $REPO rev-parse HEAD
git -C $REPO symbolic-ref --short -q HEAD          # 空输出=detached
git -C $REPO status --porcelain=v1 -z | Out-File -Encoding utf8 (Join-Path $BASE 'status.z')
git -C $REPO diff --stat | Out-File -Encoding utf8 (Join-Path $BASE 'diffstat.txt')
git -C $REPO diff --stat --cached                  # 预检：暂存区是否已有意外条目
git -C $REPO ls-files -u                           # 非空=存在未合并路径，停止
git -C $REPO stash list | Measure-Object -Line     # stash 条数基线
```

同时对每个 `MINE` 路径记录该路径的当前内容指纹：

```powershell
git -C $REPO hash-object -- <path>                 # 单文件内容哈希
git -C $REPO diff -- <path> | git hash-object --stdin   # 该路径 diff 的哈希
```

补充检查（任一命中即停止，不要「顺手修一下」）：

- `Test-Path (Join-Path $REPO '.git\index.lock')` 为真 → 有进程正在写索引；
- `.git\rebase-merge`、`.git\rebase-apply`、`.git\MERGE_HEAD` 任一存在 → 转 rebase 门禁；
- `git ls-files -u` 非空 → 存在冲突路径。

> **为什么基线必须在写操作之前取？** 守恒验证是「提交后的状态 == 提交前的状态，除了我的路径」。基线一旦取晚，被别人的并发写入污染，后面的相等就失去意义；基线取早于所有写，才能把「我造成的差异」和「别人造成的差异」分开。

## 5. S2 归属判定

把 `git status --porcelain` 的每一条按状态码拆开：

| 状态码 | 含义 | 处置 |
|---|---|---|
| ` M` / ` D` | 工作区改动，未暂存 | 在 `MINE` 内 → 本轮纳入；否则原样保留 |
| `M ` / `A ` / `D ` / `R ` | 已暂存 | 若不在 `MINE` 内，说明暂存区被他人或上一轮污染 → 停止并上报，**不要** `git reset` |
| `??` | 未跟踪 | 在 `MINE` 内才 `git add`；否则保持未跟踪 |
| `UU` / `AA` / `DD` | 冲突 | 停止，转 rebase/merge 门禁 |
| ` m`（子模块） | 子模块内容脏或指针移动 | 不在 `MINE` 内则原样保留，**禁止**进去 checkout 或 stash |

判定的唯一产物是一份清单：

```text
MINE_TO_STAGE = <path> ...        # 本轮要 add 的
OTHERS_KEEP  = <path> ...         # 本轮必须一字不动的
```

若 `MINE` 与 `OTHERS` 的交集在**同一个文件**上非空 → 转 `atomic-commit-mixed-file-split`，本技能停止。

> **为什么暂存区里出现非 MINE 条目就要停止而不是清空？** `git reset -- <path>` 会把别人刚暂存的内容撤出索引。对方可能正准备提交，撤出后他的 `git status` 会突然多出一条未暂存改动，且他不知道是谁干的。暂存区不属于任何人都不能擅自改，只能报告。

## 6. S3 点名暂存与索引核对

```powershell
git -C $REPO add -- <path1> <path2>
git -C $REPO diff --cached --name-only
```

核对判据（机械比对，不看颜色不看人眼）：

1. `git diff --cached --name-only` 的集合 **等于** `MINE_TO_STAGE`，一个不多一个不少；
2. 集合不相等时：多出来的 → 立即 `git restore --staged -- <多出的路径>` 后重比对（这是唯一允许的索引回退，且必须只针对自己刚加错的路径）；
3. `git status --porcelain` 中 `OTHERS_KEEP` 各条目的状态码与 S1 基线**逐字符相同**。

禁止：`git add .`、`git add -A`、`git add -u`、`git add -p`（交互式，与他人的中间态无法对齐）。

## 7. S4 路径级提交

```powershell
$msg = @"
<type>(<scope>): <中文摘要>

<为什么这样改，而非改了什么>
"@
$tmp = Join-Path $env:TEMP "commit-msg-$(Get-Date -Format yyyyMMddHHmmss).txt"
[System.IO.File]::WriteAllText($tmp, $msg, (New-Object System.Text.UTF8Encoding($false)))

git -C $REPO commit -F $tmp -- <path1> <path2>
Remove-Item $tmp
```

`git commit -- <path>` 是 pathspec 模式：它提交这些路径的当前工作树内容，**不**记录索引里其他已暂存条目。这是本技能的第二道隔离保险——即使 S3 的索引核对被跳过，pathspec 之外的内容也进不了这次提交。

代价也要知道：pathspec 模式下这些路径以工作树内容为准，若你只想提交已暂存的部分内容，本技能不适用（转 `atomic-commit-mixed-file-split`）。

禁止：裸 `git commit`、`git commit -a`、`--no-verify`。钩子失败按 `scoped-submodule-commit` 的钩子分诊办法处理：只允许文档化的单检查开关，且必须在报告中留痕。

> **为什么暂存核对之外还要 pathspec？** 两道门拦的是不同的失败：索引核对防「多加了别人的路径」，pathspec 防「索引被别人在你核对之后又改了」。共享工作树里这两个动作之间存在时间窗，单靠一道门都是竞态。

## 8. S5 守恒验证（本技能的核心产出）

提交成功后立即执行，四项全过才算完成：

```powershell
# 1) 本次提交只碰了 MINE
git -C $REPO show --name-only --pretty=format: HEAD

# 2) 他人路径状态与基线逐字符一致
git -C $REPO status --porcelain=v1 -z | Out-File -Encoding utf8 (Join-Path $BASE 'status-after.z')
#    对比 $BASE\status.z：把 MINE 中已提交的条目剔除后，两个集合必须相等

# 3) stash 条数未变（证明没有把别人的东西 stash 走）
git -C $REPO stash list | Measure-Object -Line

# 4) 他人路径的内容指纹未变
git -C $REPO diff -- <other-path> | git hash-object --stdin
```

判据：

- 第 1 项的输出集合 ⊆ `MINE`；
- 第 2 项剔除 `MINE` 条目后与基线完全相等，且 `OTHERS_KEEP` 每条状态码一致；
- 第 3 项条数与基线相同；
- 第 4 项每个 `OTHERS_KEEP` 路径的 diff 哈希与基线相同。

任一项不相等 → 停止并输出差异清单，**禁止**用任何命令把工作树「修回」基线：那会把差分原因一并抹掉。

### 8.1 幂等重入

| 命令 | 重复执行的行为 |
|---|---|
| S1 全部探针 | 纯只读，幂等，可随时复跑做收尾验证 |
| `git add -- <path>` | 索引已是该内容时无变化 |
| `git commit -F ... -- <path>` | 无差异时 `nothing to commit`，不产生空提交 |
| `git show --name-only HEAD` | 只读，重复结果一致 |
| S5 四项 | 纯只读，重跑结果必须一致 |

中断后重入：先重跑 S1 取新基线，再执行 S5 判断「上一次是否已经提交成功」；已提交则只做守恒核对，不重复提交。

## 9. 失败处理矩阵

| 现象 | 原因 | 处置 |
|---|---|---|
| `fatal: Unable to create '.git/index.lock'` | 另一进程持有索引锁 | 停止等待，**禁止**删除 lock 文件；报告中记录 lock 路径与出现时间 |
| `git diff --cached` 出现非 MINE 条目 | 暂存区被他人或上一轮污染 | 停止上报；仅对自己刚加错的路径 `git restore --staged -- <path>` |
| 提交后 `show --name-only` 含非 MINE 路径 | 未走 pathspec 或路径集合写错 | 保留现场，报告；不用 `reset --soft` 自行回滚 |
| 提交后他人状态码变了 | 并发写入或自己误触 | 输出基线/当前 diff 逐条对照，交用户判断 |
| `git commit` 报 `nothing to commit` | 目标路径无实际差异 | 复核是否已提交过（幂等重入），不要加空提交 |
| 钩子拦截 | 见 `scoped-submodule-commit` 的钩子分诊表 | 修内容或使用文档化单检查开关，禁用 `--no-verify` |
| `git ls-files -u` 非空 | 存在未合并路径 | 停止，转 `shared-worktree-rebase-write-guard` |

## 10. Gotchas

1. `git status` 的 ` m` 子模块条目只是工作区状态，不代表父仓 gitlink 要动；别为了「让状态干净」进子模块 checkout。
2. `git add -u` 会暂存所有已跟踪文件的改动，包含别人的；共享工作树里它和 `git add -A` 一样危险。
3. `git stash` 是仓库级操作，裸 stash 会把别人的改动一起藏走；本技能不使用 stash。
4. `git reset --hard`、`git checkout -- .` 在共享工作树里等于删别人的工作；本技能明确禁止，即使目的是「恢复干净」。
5. `git commit -- <path>` 以工作树内容为准，会忽略这些路径已暂存的部分内容；需要部分暂存语义时改用拆分技能。
6. 索引锁只能等待，删除 `.git/index.lock` 可能让两个写者同时写索引，损坏比等待严重得多。
7. 守恒验证必须比较**状态码**而非「有没有改动」；` M` 变成 `MM` 也是状态变化。
8. 基线快照必须写进仓库外的临时目录（如 `$env:TEMP`）；写进仓库内会产生额外的未跟踪条目，把守恒比对自身污染成「状态变了」。
9. `git show --name-only` 对重命名会输出两个路径，判定集合时按实际输出逐条比对，不要假设一条改动对应一个路径。
10. 未跟踪文件不在 `git status --porcelain -z` 的 diff 里，必须靠 `??` 条目单独盯；它们最容易被「顺手 add」带走。

## 11. 安全检查清单

- [ ] 已确认 `MINE` 路径集合显式列出，未使用「全部已修改」或通配代替。
- [ ] 已检查 S1 基线在首次写操作之前取得，且基线文件已落盘可复查。
- [ ] 已确认 `.git/index.lock` 不存在、无 rebase/merge/cherry-pick 中间态、`git ls-files -u` 为空。
- [ ] 已确认暂存区除 `MINE` 外无其他条目；发现非 MINE 条目时已停止上报，未擅自 `git reset` 清空。
- [ ] 已验证 `git diff --cached --name-only` 与 `MINE_TO_STAGE` 机械相等，一个不多一个不少。
- [ ] 已确认提交使用 `git commit -F <tmp> -- <path>` 路径钉死形态，未使用裸 commit、`git add -A`、`git add -u` 或 `--no-verify`。
- [ ] 已检查提交信息临时文件为 UTF-8 无 BOM，提交后已删除、无残留。
- [ ] 已验证 `git show --name-only HEAD` 输出集合 ⊆ `MINE`。
- [ ] 已验证 `OTHERS_KEEP` 各路径的状态码与 diff 哈希与基线逐条相等，他人改动仍在且未被 stash。
- [ ] 已确认 `git stash list` 条数与基线一致，未新增、未消费他人 stash。
- [ ] 已确认全程未执行 `git reset --hard`、`git checkout -- .`、`git clean`、裸 `git stash`。
- [ ] 收尾验证：报告中每条结论均引用命令实测输出，未验证项与无法判定项明确标注，不以「应该没影响」代替断言。

## 12. 相邻技能与变更记录

### 12.1 相邻技能

- `atomic-commit-mixed-file-split`：同一文件混着两类改动时，先拆再回到本技能。
- `scoped-submodule-commit`：确认要提交 gitlink 后，由它执行指针提交与分层推送。
- `readonly-submodule-audit-to-commit`：提交前先只读审计子模块六态与指针方向。
- `shared-worktree-rebase-write-guard`：仓库处于 rebase/merge 中途时的写入判定。
- `shared-branch-merge-push-gate`：分支落后或分叉时的合并与推送门禁。

### 12.2 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0.0 | 2026-11-26 | 首次创建。定位来自 7 个既有技能对本技能名的 14 处引用（atomic-commit-mixed-file-split 4、git-sandbox-rehearsal 1、scoped-submodule-commit 1、shared-branch-merge-push-gate 2、shared-worktree-rebase-write-guard 3、stale-read-edit-reconciliation 1、workspace-triplet-scaffold 2）此前均为悬空引用。实测依据：SpecWeave 主仓工作区长期共存他人未提交的两个 dirty 子模块（projects/awesome-okf-xs、projects/xuanspace）与未跟踪 index.rst（LastWriteTime 2026-11-24 15:26:37），同期本会话按路径写入并核对、未提交。本包不含 scripts：守恒判定是固定命令序列与集合比对，脚本维护成本高于收益。 |
