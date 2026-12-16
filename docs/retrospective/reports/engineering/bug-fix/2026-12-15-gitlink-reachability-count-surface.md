---
id: "retro-20261215-gitlink-reachability-count-surface"
title: "并发会话下的计数面一致性与子模块指针可达性修复复盘"
date: "2026-12-15"
scope: "problem"
type: "retrospective-report"
source: "事件：2026-12-15 本会话在 projects/awesome-okf-xs 落盘知识包 miaowu-cloud-readiness 期间，另一会话在同一工作树并发写入索引面与多个 bundle；交付后发现两处「只在本地成立」的一致性——计数面只在脏工作树自证、父仓 gitlink 指向子仓远端不存在的提交。任务：取证并修复计数面口径与指针可达性。"
tags: ["seven-concepts", "git-submodule", "gitlink", "count-surface", "concurrent-session", "clean-checkout", "gate", "supply-chain-pointer"]
---

# 并发会话下的计数面一致性与子模块指针可达性修复复盘

> **分析对象**：`projects/awesome-okf-xs`（git submodule，远端 GitHub `awesome-flexloop/awesome-okf`）与其父仓 `SpecWeave`（远端 GitCode `daoCollective/SpecWeave`）
> **触发方式**：本会话在收尾汇报时把「并发会话的计数面风险」列为待决策项，用户要求先行解决
> **方法论**：七概念 `R→I→E→V→C`（问题解决链路 `I→F→V→C` 变体：以取证代替假设，先判口径再动手）
> **数据时点**：2026-12-15 现跑快照；CI 结论已于 2026-12-16 回填（见 §7、§8 A-4）

---

## 1. 执行摘要

用户提出的原始问题是「并发会话的计数面风险」。取证后结论分两层：

1. **该风险在取证时已自行解除**——并发会话最终把 bundle 目录与计数面同批提交，工作树归零、子仓四道门在**干净检出**上全绿。本会话上一轮把「解决」指向了一个已被对方关闭的问题，这一点在本报告 §5 V-2 中如实记账。
2. **但同一族的另一层仍在暴露**——父仓 HEAD 的 gitlink 指向子仓提交 `bacd5708`，而该提交在子仓远端不存在（子仓 5 个提交未推、且处于 detached HEAD）。父仓一旦推送，干净检出做 `submodule update` 会因「找不到提交」失败，且失败信号指向父仓、真实根因在子仓。

修复动作共 7 步，最终达成**四方指针一致**：父仓 gitlink = 子仓 HEAD = 子仓本地 `main` = 子仓远端 `main` = `bacd5708`；父仓本地 HEAD = 父仓远端 `main` = `64ea9bdd3`；两个仓库 `git status` 均为 `## main...origin/main`（无 ahead/behind），工作树 0 变更。

> **一句话可迁移结论**：一致性断言不能取「我眼前的状态」，只能取「别人克隆到的状态」——计数面要用干净检出验，指针要用 `ls-remote` 验。

---

## 2. R 阶段：客观事实

### 2.1 起始状态

| 项 | 值 |
|---|---|
| 子仓 HEAD | `c0f31cbf`（detached HEAD） |
| 子仓远端 `main` | `c0f31cbf` |
| 总索引 `total_bundles` | 771（9 域 / 65 组） |
| 父仓 HEAD | `9237c6fa9`（与远端一致） |

### 2.2 本会话产出（后来由并发会话的提交一并纳入）

| 产物 | 规模 | 门禁 |
|---|---|---|
| 知识包 `miaowu-cloud-readiness` | 15 个 .md，48 条编号事实，16 项 P0 核验，6 条四元组洞察，24 条构造物 | 干净检出四道具 exit 0 |
| 原生 Skill `ai-app-cloud-readiness` v1.0.0 | `SKILL.md` + `references/checklist-24.md` | 质量门 32 项全过 / 100 分；链接门 0 断链 |

### 2.3 并发写入（同一工作树）

| 类别 | 内容 |
|---|---|
| bundle（4 个） | `miaowu-miniprogram-launch-case`、`miaowu-dual-miniprogram`、`miaowu-miniprogram-publish-guide`、`miaowu-ai-support` |
| Skill（3 个） | `ai-builder-launch-gate`（新增后升至 v1.1.0）、`dual-channel-miniprogram-parity`、`support-ticket-triage` |
| 子仓提交（5 个） | `8bfc6371` → `d00b4621` → `089c6e3b` → `35b85011` → `bacd5708` |
| 父仓提交（17 个） | `27d2bfea3` … → `64ea9bdd3`，其中 `64ea9bdd3` 一并纳入本会话的技能与两篇报告 |

### 2.4 门禁在本会话期间的翻转

`check-bundles-index.py` 与 `check-asset-baseline.py` 在同一会话内出现多次红→绿→红→绿：每次对方新增 bundle 后，索引面短暂落后于目录树。最后一次翻转发生在 776 束对齐之前。

### 2.5 首次交付时的实际状态

| 项 | 值 |
|---|---|
| 子仓工作树 | 10 个已修改文件 + 3 个未跟踪目录 |
| 计数面读数 | 776 束（其中含 3 个未入库目录） |
| 父仓工作树 | 干净，17 个未推提交 |
| 子仓未推提交 | 5 个，落后基线 `c0f31cbf` |

### 2.6 干净检出复核（决定性证据）

用 `git worktree add --detach <临时目录> bacd5708` 拉出 HEAD 的干净检出（工作树 0 变更），四道具：

| 门 | 结果 |
|---|---|
| `check-bundles-index.py` | 9 域 / 65 组 / 776 束，五面一致，exit 0 |
| `check-toctrees.py` | 通过，exit 0 |
| `check-utf8.py` | 14005 文件有效，exit 0 |
| `check-asset-baseline.py` | 残差 +0，exit 0 |

> 干净检出 14005 文件 vs 工作树 14019 文件，差 14 个正是被忽略的 `.spec/` 目录——口径正确。

### 2.7 修复前指针状态（权威取数）

| 层 | 值 | 判定 |
|---|---|---|
| 子仓本地 HEAD | `bacd5708`（detached） | 不在任何远端分支上 |
| 子仓远端 `main`（`ls-remote`） | `c0f31cbf` | **不含** `bacd5708` |
| 父仓 gitlink（`ls-tree HEAD`） | `bacd5708` | **远端不可达** |
| 父仓本地 HEAD / 远端 `main` | `64ea9bdd3` / `9237c6fa9` | 领先 17 个提交 |

### 2.8 修复动作与结果

| # | 动作 | 取证结果 |
|:--:|---|---|
| 1 | `git fetch` 子仓与父仓取上游真值 | 子仓 0 behind / 5 ahead；父仓 0 behind / 17 ahead |
| 2 | `git merge-base --is-ancestor fa0506bc bacd5708` | exit 0，允许快进 |
| 3 | `git checkout main` + `git merge --ff-only bacd5708` | 子仓脱离 detached，`main` = `bacd5708` |
| 4 | `git push https-origin main:main` | `c0f31cbf..bacd5708` |
| 5 | `git ls-remote https-origin refs/heads/main` | `bacd5708` ✓ |
| 6 | `git push origin main:main`（父仓） | `9237c6fa9..64ea9bdd3`，服务端钩子 PASSED |
| 7 | 双向 `ls-remote` + `ls-tree` + `rev-parse` 复验 | 四方指针一致，两仓 status 无 ahead/behind |

### 2.9 修复过程中发现的双远端假象

子仓配置了**两个远端指向同一个 GitHub 仓库**：`origin`（SSH）与 `https-origin`（HTTPS）。推送走 `https-origin` 后，`origin/main` 的 remote-tracking ref 仍是旧值，`git status` 显示 `## main...origin/main [ahead 5]`——**实际已同步**。执行 `git fetch origin main` 刷新后，显示变为 `## main...origin/main`。

---

## 3. I 阶段：四条洞察

### I-1 一致性口径必须落在「别人克隆到的状态」上

| 项 | 内容 |
|---|---|
| **陈述** | 本地绿/本地一致都不构成交付证据。计数面要在 HEAD 的干净检出上验，指针要在远端 `ls-remote` 上验。 |
| **证据** | §2.4 门禁多次翻转；§2.6 脏工作树与干净检出是两个不同事实；§2.7 gitlink 本地一致但远端不可达 |
| **反常识** | 直觉把「我刚跑过、绿了」当成结论。实际它只证明**此刻这台机器**的状态；CI 与协作者看到的是另一次检出。 |
| **行动** | 任何一致性断言附一句「在哪个检出上成立」。计数类用 `git worktree add --detach` 复核，指针类用 `ls-remote` 复核。 |

### I-2 并发写入的真风险不是冲突，是「半成品被当成品提交」

| 项 | 内容 |
|---|---|
| **陈述** | 多人同工作树时，门禁短暂变红是正常中间态；真正会造成远端损坏的是**部分提交**——目录与计数面不同批入库。 |
| **证据** | §2.3 五个子仓提交逐步推进；§2.4 门禁红绿翻转；§2.5 交付时仍有 3 个未跟踪目录 |
| **反常识** | 直觉盯「现在门禁绿不绿」。该指标在并发下几乎没有信息量——它反映的是最后一次落盘的时刻，不是提交的完整性。 |
| **行动** | 判据换成「待提交集合里，目录与计数面是否同批」。绿不绿只是副产品。 |

### I-3 remote-tracking ref 不等于远端

| 项 | 内容 |
|---|---|
| **陈述** | `git status` 的 ahead/behind、`git branch -r --contains` 都读本地缓存；判断提交是否在远端只有 `ls-remote` 可信。 |
| **证据** | §2.9 推送成功后 `origin/main` 仍陈旧，status 假报 ahead 5；刷新后消失 |
| **反常识** | 同一个 GitHub 仓库挂了两个别名远端时，任一次推送只更新其一的 tracking ref，另一别名的状态变成「看似落后」。 |
| **行动** | 推送后固定三步：`ls-remote` 权威取值 → 刷新另一别名 tracking ref → 再读 status。 |

### I-4「先子仓、后父仓」是可解性条件，不是顺序偏好

| 项 | 内容 |
|---|---|
| **陈述** | 父仓只记录 gitlink 的**哈希**，不记录其内容。子仓提交未推时，父仓推送即留下一个**远端不可解析的指针**。 |
| **证据** | §2.7 gitlink = `bacd5708`，子仓远端 = `c0f31cbf`；§2.8 第 4 步必须在第 6 步之前 |
| **反常识** | 失败信号会出现在父仓（`submodule update` 报找不到对象），根因却完全在子仓的推送缺口上——排查方向天然错位。 |
| **行动** | 推送前先问一句「gitlink 的目标提交在子仓远端可达吗」，不可达就先推子仓。 |

---

## 4. E 阶段：可复用判据与动作序列

### 4.1 四层一致性检查表

| 层 | 判据 | 权威取数方式 |
|---|---|---|
| ① 目录树 | 束数与目录真值一致（递归口径、锚点组计 1） | 门禁扫工作树 / 干净检出 |
| ② 计数面 | frontmatter / 计数行 / 节标题 / 分组表 / toctree 五面一致 | 同上 |
| ③ gitlink | 父仓 `ls-tree HEAD <submodule>` == 子仓 `rev-parse HEAD` | `git ls-tree` + `git rev-parse` |
| ④ 远端可达 | 子仓远端分支**包含**该提交 | `git ls-remote <remote> refs/heads/<branch>` |

> ① ② 只在脏工作树通过 = 未通过；③ 通过而 ④ 未通过 = 未通过。**四层全过才叫「一致」。**

### 4.2 七步动作序列

```text
1. git worktree add --detach <tmp> <HEAD>      # 干净检出复核 ①②
2. 判定「目录与计数面是否同批入库」             # 区分中间态与半成品
3. git fetch <sub-remote> ; git ls-remote ...  # 取上游真值，不用缓存
4. git merge-base --is-ancestor <old-main> <HEAD>   # 快进前置校验
5. git checkout <branch> && git merge --ff-only <HEAD>  # 脱离 detached
6. git push <sub-remote> <branch>:<branch>     # 先子仓
7. git ls-remote 复验 + 刷新别名 tracking ref → git push <parent-remote>  # 后父仓
```

### 4.3 本次未新建 Skill 的理由

既有三个技能已覆盖大部分动作面，再建会造成第三处并存：

| 既有技能 | 覆盖 |
|---|---|
| `shared-branch-merge-push-gate` | 共享分支合并/推送前的分歧度预检与推送后复验 |
| `readonly-submodule-audit-to-commit` | 子模块六态判定与 gitlink 增量方向审计 |
| `scoped-submodule-commit` | 作用域钉死的 gitlink 提交与「最内层先推」的分层推送 |

本报告的新增信息是**第 ① ② 层（计数面）与 ③ ④ 层（指针）的联合判定**，已在 §4.1 表格化；是否值得并入上述技能，留待第二次同类事件再判（单案例不入库）。

---

## 5. V 阶段：对抗审查

| # | 视角 | 攻击点 | 处置 |
|:--:|---|---|---|
| V-1 | 魔鬼代言人 | 这次「修复」的主体其实是并发会话的提交 + 推送，把它写成本会话成果是抢功 | **采纳**：§2.2、§2.3 逐项标注归属；本会话产出由 `64ea9bdd3` 一并纳入，本报告只主张「复核 + 指针修复」 |
| V-2 | 魔鬼代言人 | 上一轮把「解决计数面风险」当任务，是否在解决一个已被对方关闭的问题 | **采纳**：§1 第 1 条与本节显式记账；并据此把行动重心改到真正的暴露面（远端不可达） |
| V-3 | 新人 | 「776 束」是什么口径，凭什么信 | **采纳**：§2.6 补干净检出文件数差 14 的解释，§4.1 补四层判据 |
| V-4 | 老板 | 为一次 git 状态整理写一份报告是否过重 | **部分采纳**：压到可一页读完；删去过程叙述，只留判据、动作、证据 |
| V-5 | 未来 | 若并发常态化，每次都靠事后取证不可持续 | **留作未闭环**：登记行动项 A-1（缺「目录与计数面同批」的提交前门禁） |
| V-6 | 未来 | 成文时 CI 尚未出结论，将来结论可能与本报告相反 | **已闭环**：2026-12-16 回填 `bacd5708` = success（run `49529533977`），见 §7 第 2 条 |

---

## 6. C 阶段：交付清单

| 交付物 | 状态 |
|---|---|
| 本报告 | 落盘 `docs/retrospective/reports/engineering/bug-fix/`，已登记该目录 toctree |
| 指针修复 | 已完成并双向复验（四方指针一致） |
| 干净检出复核证据 | 已完成（四道具 exit 0），临时 worktree 已 `remove` + `prune` |
| Git 提交 | **未执行**（用户明确要求「先别提交」） |
| TOML 镜像 | 未建（该目录单文件报告无 TOML 镜像先例，§7 说明） |

---

## 7. 未做与边界

1. **未提交**：本报告只落盘与登记，未执行任何 git 提交（用户明确要求）。
2. **CI 结论已回填（2026-12-16）**：父仓推送触发 GitCode 钩子 PASSED；子仓 `bacd5708` 的 GitHub Actions「Deploy docs to GitHub Pages」结论为 **success**（run `49529533977`，耗时 19m20s，2026-12-15T11:28:16Z 触发）。同批证据：回填时子仓远端 `main` 已推进到 `3ee4da81`，其部署 run `49677727589` 仍为 `in_progress`；中间的 `509636b3` 对应 run `49674093202` 为 `cancelled`（并发推送触发 cancel-in-progress，非内容失败）。本报告仍不以本地干净检出代替 CI 结论——此处引用的是运行记录本身。
3. **未建 TOML 镜像**：`engineering/bug-fix/` 下既有的单文件报告（如 `2026-10-09-caffe-pool-ceil-shape-inference-retro.md`）无 TOML 镜像，本次沿用该目录现状。
4. **未修复结构性缺口**：即 A-1 所指——目前没有任何门禁在提交前比对「待提交目录集合」与「计数面声明」，本次问题可复发。
5. **另一份报告的过期陈述未回改**：知识沉淀报告 `retrospective-meoo-cloud-readiness-20261215.md` §6 第 2 条仍写着「未执行任何 git 提交」并附「部分提交风险」警告，该警告已随本轮闭环失效（见 A-2）。

---

## 8. 后续行动项

| # | 行动项 | 现状 | 验收判据 |
|:--:|---|---|---|
| A-1 | 为「目录与计数面同批入库」加提交前门禁 | 未做 | 构造夹具：单独提交计数面应被阻断；同批提交应放行 |
| A-2 | 回改知识沉淀报告 §6 第 2 条为最终状态 | 未做 | 该条不再含过期警告，且与 HEAD 事实一致 |
| A-3 | 收敛子仓双远端（`origin` SSH / `https-origin` HTTPS）或配 `pushInsteadOf` | 未做 | 任一别名推送后，另一别名 status 不出现假 ahead |
| A-4 | 回填子仓 CI 结论 | 已完成（2026-12-16）：`bacd5708` = success（run `49529533977`） | `gh run list` 中 `bacd5708` 结论为 success |
