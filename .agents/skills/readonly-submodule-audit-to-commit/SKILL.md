---
name: readonly-submodule-audit-to-commit
version: 1.0.0
description: 在决定提交子模块指针之前，用只读命令把每个子模块的状态判成六态（未初始化/干净/内容脏/指针已移动/detached/锁占用），并对每处 gitlink 增量做方向与远端可达性审计，输出可复核的审计台账与判定（可提交/需先推子仓/疑似回退/已分叉/仅审计）；只有取得明确授权才把提交动作移交 scoped-submodule-commit。当用户提到「子模块只读审计」「gitlink 漂移」「子模块状态体检」「指针指向哪」「旧版还是新版」「能不能提交这个指针」「submodule status 的加号/减号」「lock 残留」时，必须使用此技能。不用于真正执行指针提交与分层推送（用 scoped-submodule-commit）、共享工作树暂存隔离（用 scoped-commit-shared-worktree）或共享分支合并推送门（用 shared-branch-merge-push-gate）。
argument-hint: "[--repo <parent>] [--path <submodule>] [--recursive]"
user-invocable: true
paths:
  - ".agents/skills/readonly-submodule-audit-to-commit/**"
title: "子模块只读审计与提交判定"
x-toml-ref: "../../../.meta/toml/.agents/skills/readonly-submodule-audit-to-commit/SKILL.toml"
metadata:
  source: "本会话（2026-11-26）SpecWeave 主仓实测：两个 dirty 子模块（projects/awesome-okf-xs、projects/xuanspace）在他人在场的工作区中长期共存，需在不改变其状态的前提下判定 gitlink 是否可提交"
writes-state: true
---

# 子模块只读审计与提交判定

提交子模块指针之前，真正需要回答的不是「怎么提交」，而是**「这个指针现在指向什么、该不该动」**。本技能把这个判断做成一次零写入的体检，产出一份逐个子模块可复核的审计台账；提交动作不在本技能内发生。

## 1. 这个技能解决什么

| 事故 | 现场 |
|---|---|
| 提交了不可达指针 | 父仓 gitlink 指向子仓一个只在本地存在、尚未推送的提交，协作者拉取后报 `did not contain` |
| 把回退误当更新 | 子模块 HEAD 落后于索引记录，`git add` 后父仓指针「前移」到了更旧的历史 |
| 体检本身改了状态 | 用 `submodule update --init`、`checkout`、`stash` 去看状态，把别人的调试现场弄没了 |

第三类最讽刺：为了判断能不能提交，先破坏了工作区。

> **为什么审计必须是零写入的？** 子模块的最有价值信息就是「它现在是什么样」——谁把它停在了哪个提交、哪块内容还没提交、有没有锁。任何 `checkout`、`update`、`stash`、`reset` 都会覆盖这份信息，且不可逆。审计一旦写入，就不再有第二份原始现场可供核对。

## 2. 适用与不适用

### 2.1 决策树

```text
需要判断子模块指针现在能不能提交？
├─ 只想看清楚现状（不打算动仓库）
│  └─ 用本技能 S1~S4，输出审计台账后结束（默认路径）
├─ 已看清楚，用户明确授权提交/推送
│  └─ 本技能产出判定通过，移交 scoped-submodule-commit 执行
├─ 判定为「需先推子仓」且子仓提交尚未存在
│  └─ 先在子仓完成提交与推送（scoped-submodule-commit），再回本技能复审计
├─ 判定为「疑似回退」或「已分叉」
│  └─ 停止，输出证据交用户决定；禁止自行 checkout 到「看起来更新」的那个
├─ 子模块里还有未提交内容
│  └─ 报告内容归属不明即停止；确认属于本次改动后，先按 scoped-commit-shared-worktree 在子仓提交
└─ 审计对象其实是普通文件而非子模块
   └─ 转 atomic-commit-cmd（本技能只认 160000 gitlink）
```

### 2.2 移交边界

| 任务 | 交给 |
|---|---|
| 执行 gitlink 提交、路径级 commit、分层推送 | `scoped-submodule-commit` |
| 子仓内部有自己的未提交改动需要隔离提交 | `scoped-commit-shared-worktree` |
| 父仓工作区里混着他人改动 | `scoped-commit-shared-worktree` |
| 共享分支落后/分叉的合并推送门 | `shared-branch-merge-push-gate` |
| 不碰真实仓库的沙箱预演 | `git-sandbox-rehearsal` |

**不适用**：任何「顺手把子模块更新到最新」的诉求。`submodule update --remote` 会改写工作树 HEAD 与父仓指针，属于写操作，且方向不可控。

## 3. 六态字典（判定的共同语言）

`git submodule status` 的首字符是最快的入口，但它只说了一部分：

| 首字符 | 含义 | 还要查什么 |
|---|---|---|
| 空格 | 工作树 HEAD == 索引记录的 SHA | 是否内容脏（`status` 内有改动） |
| `+` | 工作树 HEAD ≠ 索引记录的 SHA | 差在哪个方向、目标是否可达 |
| `-` | 子模块未初始化（目录空或不存在） | 父仓索引是否仍有 gitlink；是否需要，取决于任务 |
| `U` | 存在未合并冲突 | 立即停止，转 rebase/merge 门禁 |

完整六态（本技能的分类口径）：

| 态 | 判据 | 是否可提交 |
|---|---|---|
| A 未初始化 | `submodule status` 以 `-` 开头 | 否（无内容可提交；父仓指针变更需单独讨论） |
| B 干净 | HEAD == 索引 SHA，且子仓 `status --porcelain` 为空 | 否（没有变化，无需提交） |
| C 内容脏 | HEAD == 索引 SHA，但子仓有未提交改动 | 否（父仓指针不变，脏内容不进 gitlink） |
| D 指针已移动 | HEAD ≠ 索引 SHA，且子仓工作区干净 | 是，需先过方向与可达性审计 |
| E detached 且无分支引用 | 有提交，但无本地分支指向、远端也未必有 | 谨慎：提交可能无处可寻 |
| F 锁占用/中间态 | `index.lock` 存在，或有 rebase/merge 目录 | 否（停止，等持有者结束） |

> **为什么不能只看 `submodule status` 一行？** 它把「指针移动」和「内容脏」压成同一个 `+`/`*` 视觉信号，而这两者的提交语义完全相反：指针移动会改父仓，内容脏不会。用一行输出做提交决定，等于把两种相反的处置混成一个。

## 4. 输入

| 变量 | 含义 | 缺失时 |
|---|---|---|
| `PARENT` | 父仓根 | `git rev-parse --show-toplevel` |
| `TARGETS` | 要审计的子模块路径；空表示全部 | 从 `git ls-files -s` 的 160000 条目现取 |
| `RECURSIVE` | 是否下钻嵌套子模块 | 默认 false；父仓含子模块内子模块时置 true |
| `MODE` | `audit`（默认，零写入）或 `handoff`（授权后移交） | 默认 `audit` |

## 5. S1 枚举（只读）

```powershell
$PARENT = git rev-parse --show-toplevel

# 1) 已配置的子模块及其路径
git -C $PARENT config -f .gitmodules --get-regexp '^submodule\..*\.path$'

# 2) 索引里记录的 gitlink（这是「父仓认为」的 SHA）
git -C $PARENT ls-files -s | Select-String '^160000'

# 3) 状态一行摘要（含 +/-/U 前缀）
git -C $PARENT submodule status          # 嵌套时加 --recursive

# 4) 每个目标子模块：工作树 HEAD、分支、内容状态
git -C $sub rev-parse HEAD
git -C $sub symbolic-ref --short -q HEAD            # 空=detached
git -C $sub status --porcelain
```

两组 SHA 的语义必须分开记：

- **索引 SHA**（`ls-files -s` 的第二列）= 父仓当前提交/暂存区将要记录的指针；
- **工作树 SHA**（`rev-parse HEAD`）= 子模块实际检出的提交。

`git add -- <sub>` 做的事，就是把工作树 SHA 写进索引。审计的全部意义，是在这之前确认「这个 SHA 值不值得被写进去」。

## 6. S2 六态判定

对每个目标子模块按下表填一格，并在报告中写明依据命令：

| 步骤 | 命令 | 结论 |
|---|---|---|
| 是否初始化 | `Test-Path <sub>\.git` 或 `git -C <sub> rev-parse --git-dir` | 不成立 → 态 A |
| 是否冲突 | `git -C <PARENT> ls-files -u -- <sub>` | 非空 → 态 F |
| 是否中间态 | `Test-Path <PARENT>\.git\rebase-merge` 等 | 存在 → 态 F |
| 是否锁占用 | `Test-Path (Join-Path (git -C <sub> rev-parse --absolute-git-dir) 'index.lock')` | 存在 → 态 F |
| 内容是否脏 | `git -C <sub> status --porcelain` | 非空 → 态 C（若同时指针移动，记 D+C） |
| 指针是否移动 | 索引 SHA vs 工作树 SHA | 不等 → 态 D |
| 是否 detached | `symbolic-ref -q HEAD` 退出非零 | → 记 E 标记 |

态 F 命中任意一条即停止后续判定：锁或中间态下读到的状态随时会变，基于它做的提交判定不可信。

## 7. S3 指针增量审计（态 D 的核心）

对每个指针移动的子模块，回答三个问题：

### 7.1 方向

```powershell
$old = <索引 SHA>
$new = <工作树 HEAD SHA>

git -C $sub merge-base --is-ancestor $old $new   # 退出 0：前进（fast-forward）
git -C $sub merge-base --is-ancestor $new $old   # 退出 0：回退
# 两者都非 0：已分叉
```

两个 `--is-ancestor` 必须都跑。只跑前一个时「回退」与「分叉」都表现为非 0，会被误读成同一类。

### 7.2 增量内容规模

```powershell
git -C $sub log --oneline --no-decorate "$old..$new" | Measure-Object -Line
git -C $sub diff --stat $old $new
```

前进但增量为 0（`old == new` 已排除）或只有 merge commit 时，在报告中标注「空增量/仅合并」，不要当作实质更新。

### 7.3 远端可达性（决定「能不能直接提交父仓」）

```powershell
git -C $sub fetch --quiet origin
git -C $sub branch -r --contains $new      # 有输出：某个远端跟踪分支已包含
git -C $sub cat-file -e "$new^{commit}"    # 本地对象是否存在
```

判据与边界要说清楚：

- `branch -r --contains` 有输出 → 远端已有该提交（在已 fetch 的引用范围内），父仓指针可安全提交；
- 只有 `git ls-remote origin` 的某个分支 tip 恰好等于 `$new` → 也算可达，但**只能证明它是某个 tip**，不能证明更深的祖先可达；
- 两者都无、但 `cat-file -e` 成立 → 该提交只存在于本地 → 直接提交父仓会制造不可达指针。

> **为什么「本地有对象」不等于「远端可达」？** gitlink 只记录一个 40 位 SHA，父仓远端不会连带传输子仓对象。协作者拉到父仓后，会去子仓远端找这个 SHA；子仓远端没有，就断在那里。判断依据只能来自子仓远端的引用事实，不能来自本地对象库。

## 8. S4 判定矩阵与审计台账

| 判定 | 条件 | 动作 |
|---|---|---|
| `SAFE_TO_COMMIT` | 态 D，方向前进，远端可达 | 可移交 `scoped-submodule-commit` |
| `PUSH_SUBMODULE_FIRST` | 态 D，方向前进，仅本地存在 | 先在子仓提交并推送，再回本技能复审计 |
| `DOWNGRADE_REVIEW` | 态 D，方向回退 | 停止，输出 `old..new` 与反向 `new..old` 日志交用户判断 |
| `DIVERGED_STOP` | 态 D，双向均非祖先 | 停止，交用户决定分支策略 |
| `DIRTY_NO_COMMIT` | 态 C | 父仓无变化可提交；脏内容归属明确后先在子仓提交 |
| `UNINITIALIZED_NO_OP` | 态 A | 本任务不涉及；需要时另行讨论初始化 |
| `LOCKED_OR_MIDSTATE_STOP` | 态 F | 停止，等待持有者结束，禁止删 lock |
| `NO_CHANGE` | 态 B | 无需提交 |

审计台账模板（报告必须逐行填，禁止只给结论）：

```text
| submodule | index SHA | worktree HEAD | state | delta(old..new) | direction | remote-reachable | verdict |
```

台账之外还要记录三项元信息：审计时间、父仓 HEAD、执行过的命令清单。没有命令清单的结论无法被复核。

## 9. S5 授权边界与移交

本技能默认 `MODE=audit`：**零写入**，不改索引、不动工作树、不切换子模块 HEAD。

只有同时满足三条才进入移交：

1. 台账里所有待动条目判定为 `SAFE_TO_COMMIT`；
2. 用户明确授权提交（说清是本轮授权，不是历史授权）；
3. 移交对象明确为 `scoped-submodule-commit`，由它执行指名暂存、路径级提交、钩子分诊与验收。

移交时必须一并交出：`MINE` 路径集合、每个路径的 `old → new` SHA、台账判定。对方不需要重新审计，但必须自己重跑一遍写前预检——审计结论有保鲜期。

## 10. 只读白名单与禁止清单

允许（全部只读）：

```text
status / diff / ls-files / rev-parse / symbolic-ref / config --get*
submodule status / log / show / cat-file / merge-base / branch -r / ls-remote / fetch
```

`fetch` 是唯一会写 `.git` 的允许项（只更新远端跟踪引用，不改工作树与索引），且必须在报告中声明执行过。

禁止（任何一条都会破坏审计现场）：

```text
git submodule update --init / --remote
git checkout / switch / restore（在子模块内）
git reset（任何模式）
git stash（任何形式）
git clean
git add（审计阶段）
删除 .git/index.lock
```

## 11. 失败处理矩阵

| 现象 | 原因 | 处置 |
|---|---|---|
| `submodule status` 输出为空 | 无子模块，或 `.gitmodules` 缺失但索引有 gitlink | 用 `ls-files -s` 的 160000 条目复核，二者不一致时报告 |
| 子模块目录存在但 `rev-parse` 失败 | 未初始化或 `.git` 文件损坏 | 判态 A，不执行 `update --init` |
| `merge-base` 报 `Not a valid object` | 索引 SHA 在本地对象库缺失 | 先 `fetch` 子仓后再判；仍缺失则标 `UNKNOWN`，禁止猜方向 |
| `branch -r --contains` 为空但用户坚称已推 | 未 fetch 或远端分支名不在跟踪范围 | 重新 fetch + `ls-remote` 交叉核对，两者都说没有才判不可达 |
| 索引 SHA 与工作树 SHA 相同却仍显示 `+` | 索引与实际检出之间存在未刷新缓存 | 用 `ls-files -s` 与 `rev-parse HEAD` 逐字符比对，以机械值为准 |
| 审计过程中状态变化 | 有并发写入 | 记录两次快照差异，判 `LOCKED_OR_MIDSTATE_STOP`，不复用第一次结论 |
| `index.lock` 存在 | 有进程正在写 | 等待；报告 lock 路径；禁止删除 |

## 12. Gotchas

1. `submodule status` 的 `+` 只表示「工作树 HEAD ≠ 索引 SHA」，不表示「更新」；回退也是 `+`。
2. 只跑一次 `merge-base --is-ancestor` 无法区分回退与分叉，必须双向跑。
3. `ls-remote` 输出只是引用 tip 列表，能证明某 SHA 是 tip，不能证明它是某个 tip 的祖先；祖先可达要用 fetch 后的 `branch -r --contains`。
4. `cat-file -e` 成功只说明本地有对象，与远端是否可达无关。
5. 子模块「内容脏」不会改变父仓 gitlink；两者是不同的提交对象，别一起处理。
6. 未初始化（`-`）不等于可以删除 gitlink；是否移除是父仓的独立决策。
7. `submodule update --init` 看起来像「只是初始化」，实际会检出索引记录的 SHA，覆盖当前 HEAD。
8. `fetch` 会写 `.git`；审计报告必须声明，否则「零写入」的承诺不成立。
9. detached HEAD 在有远端分支包含该提交时是安全的，反之提交可能无处可寻；判定要看引用而非 HEAD 状态本身。
10. 嵌套子模块必须加 `--recursive`，否则内层指针漂移完全不可见。
11. 审计结论有保鲜期：从取快照到真正提交之间若有并发写入，必须重跑预检，不能直接沿用台账。

## 13. 安全检查清单

- [ ] 已确认本次为 `MODE=audit`，全程只使用只读白名单命令，未改索引、未改工作树、未切换子模块 HEAD。
- [ ] 已确认若执行过 `fetch`（唯一允许的写 `.git` 操作），已在报告中声明。
- [ ] 已检查索引 SHA（`ls-files -s` 160000 条目）与工作树 SHA（`rev-parse HEAD`）分别记录，未混用。
- [ ] 已验证每个态 D 条目双向执行 `merge-base --is-ancestor`，方向判定为前进/回退/分叉之一，无「未知」遗留。
- [ ] 已验证远端可达性经 `fetch` + `branch -r --contains` 判定，未以本地 `cat-file -e` 成功代替远端证据。
- [ ] 已确认审计台账逐行填写 index SHA、worktree HEAD、state、direction、reachable、verdict，且附执行命令清单。
- [ ] 已检查 `.git/index.lock` 与 rebase/merge/cherry-pick 中间态，命中即判态 F 并停止，未删除任何 lock 文件。
- [ ] 已确认全程未执行 `submodule update --init/--remote`、`checkout`、`reset`、`stash`、`clean`、审计阶段 `git add`。
- [ ] 已确认判定为 `DOWNGRADE_REVIEW`、`DIVERGED_STOP` 或 `LOCKED_OR_MIDSTATE_STOP` 的条目未被推进到提交。
- [ ] 已确认移交前取得用户本轮明确授权，且移交对象为 `scoped-submodule-commit`，一并交出路径集合与 SHA 对。
- [ ] 收尾验证：报告中每条结论均引用命令实测输出，`UNKNOWN` 与未覆盖项明确标注，无残留的「应该没问题」式判断。

## 14. 相邻技能与变更记录

### 14.1 相邻技能

- `scoped-submodule-commit`：审计通过后的执行面，负责指名暂存、路径级提交、钩子分诊与分层推送验收。
- `scoped-commit-shared-worktree`：子仓内部或父仓工作区存在他人改动时的暂存隔离与守恒验证。
- `shared-branch-merge-push-gate`：推送前的分支合并、并发保护与分歧度门禁。
- `git-sandbox-rehearsal`：需要先验证整条链路而不碰真实仓库时的预演面。

### 14.2 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0.0 | 2026-11-26 | 首次创建。定位来自 `shared-branch-merge-push-gate`（第 39 行「子模块只读审计、授权后提交」）与 `shared-worktree-rebase-write-guard`（第 40 行「子模块内部审计、lock 处理、gitlink 提交」）两处既有移交引用，此前均为悬空引用。实测依据：SpecWeave 主仓 `projects/awesome-okf-xs` 与 `projects/xuanspace` 两个子模块处于他人未提交的 dirty 状态并长期共存，审计必须在不改变其状态的前提下完成。本包不含 scripts：判定是固定命令序列加一张矩阵，脚本维护成本高于收益。 |
