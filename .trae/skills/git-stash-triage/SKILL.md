---
name: git-stash-triage
description: 对 git stash 与本地备份 ref 做证据化分诊处置——机械归一化比对判定 stash 是否仅含格式损坏、可达性与 gc 剪枝窗口取证、备份 ref 后删除并输出守恒证据链。当用户要求清理 stash、处理工作区遗留暂存、删除备份分支或做 git 卫生清理时使用；本会话自产变更的提交走 atomic-commit-cmd，不适用本技能。
---

# Git Stash 证据化分诊与安全清理

## 1. 定位与边界

本技能解决「工作区里遗留的 stash、备份分支怎么判定价值与如何安全销毁」，与 [atomic-commit-cmd](../../../.agents/skills/atomic-commit-cmd/SKILL.md) 的分工是：后者管「怎么提交」，本技能管「不准备提交的历史暂存怎么处置」。

两条铁律：

1. **只动 git 引用**（stash ref、branch ref），不 checkout、不 reset、不碰任何工作区文件；
2. **销毁前必须给出可核对的证据链**，并显式告知是否还能恢复、恢复窗口多长——禁止只报「已删除」。

## 2. 触发与不触发

**触发**：清理 stash / 处理遗留暂存 / 删除备份分支 / git 卫生清理 / 判断 stash 里疑似被工具破坏的内容有没有保留价值。

**不触发**：本会话自产变更的提交（走 atomic-commit-cmd）；冲突场景下的 `git stash apply/pop`；远端分支删除与共享分支合并（走 shared-branch-merge-push-gate 类流程）。

## 3. 五步流程

### 步骤 1：盘点取证（全程只读）

```powershell
git stash list
git status --short --untracked-files=all
git branch --merged main          # 已合入分支可安全 -d，未合入的删除需 -D
git log --oneline origin/main..HEAD
git stash show --stat 'stash@{0}' # PowerShell 必须单引号，花括号否则被当 ScriptBlock 解析
git rev-list --parents -n 1 'stash@{0}'  # 两父=普通 stash；三父=git stash -u，含未跟踪文件
```

记录基线：stash 数量与创建信息、涉及文件清单、当前 HEAD 哈希、工作树是否干净。子模块场景加跑 `git submodule status` 留底。

### 步骤 2：机械比对判定 stash 价值（核心，禁止肉眼下结论）

不能凭 diff 行数判断价值——本仓实测 48 增 44 删的补丁归一化后零语义差异。按两层归一化比对 add/del 集合：

1. **转义归一**：`\---` → `---`、`\-` → `-`（格式化工具破坏 frontmatter 定界符与列表符的典型形态）；
2. **全空白归一**：连续空白压成单空格并 strip（消除行尾硬换行双空格、表格列宽填充差异）。

```powershell
git -C <repo> stash show -p 'stash@{0}' | python -c "
import sys, re
raw = sys.stdin.read().splitlines()
adds = [l[1:] for l in raw if l.startswith('+') and not l.startswith('+++')]
dels = [l[1:] for l in raw if l.startswith('-') and not l.startswith('---')]
def norm(s):
    s = s.replace(chr(92)+'---','---').replace(chr(92)+'-','-')
    return re.sub(r'\s+', ' ', s).strip()
na = sorted(norm(x) for x in adds if norm(x))
nd = sorted(norm(x) for x in dels if norm(x))
print('normalized adds=%d dels=%d' % (len(na), len(nd)))
print('identical sets:', na == nd)
if na != nd:
    sa, sd = set(na), set(nd)
    print('only in stash:', list(sa - sd)[:10])
    print('only in HEAD :', list(sd - sa)[:10])
"
```

判定矩阵：

| 比对结果 | 结论 | 动作 |
|---|---|---|
| 两层归一后集合相等 | 纯格式损坏，HEAD 即修复态 | 进入步骤 3 取证后可清理 |
| 仍有语义差异 | stash 含独有内容 | 停下报告差异行交用户决定，禁止自行合并或丢弃 |
| 三父 stash（`-u` 产物） | 补丁不含未跟踪文件部分 | 额外核对第三父 tree，不能只比对补丁 |
| 涉及多文件 | 混杂风险 | 逐文件分别归一化比对 |

同时抽查 HEAD 侧同名文件确认其 frontmatter 干净有效，并用 `git log --oneline -- <文件>` 证明损坏版本从未入库（文件仅有正常建包提交时，stash 才是唯一损坏副本）。

### 步骤 3：可达性与剪枝窗口取证

销毁前必须回答「删了还能不能找回」：

```powershell
git branch --contains <sha>                 # 哪些分支引用该提交
git reflog show --all | Select-String <sha> # reflog 是否留痕（注意分支自身 reflog 会随分支删除）
git config gc.pruneExpire                   # 缺省 2 周；无输出即默认值
git fsck --no-reflogs --unreachable         # 删除前对照基线：提交可达时无输出
```

判定规则：

- 提交**仅被**目标 stash/备份分支引用、HEAD reflog 无记录 → 删除后无 reflog 兜底；
- 提交创建时间已超过 `gc.pruneExpire`（默认 2 周）且无其他引用 → 下次 `git gc`（含自动 gc）立即物理剪枝，**不可恢复**；
- 未超窗的对象删除后转为 unreachable，窗口期内仍可用 `git fsck` 找回 sha 后重建引用。

### 步骤 4：备份与删除（强制用户确认点）

需要保留可恢复点时，标准动作是新建备份分支指向该提交：

```powershell
git branch backup/<语义名>-<yyyyMMdd> <sha>
git rev-parse backup/<语义名>-<yyyyMMdd>   # 立即校验指向，必须等于 <sha>
```

向用户明确说明：该动作只新增一个引用，不 checkout、不 reset、不改变工作区任何文件。

删除决策必须用 AskUserQuestion 取得显式确认，风险文案包含三要素——是否唯一引用、有无 reflog 兜底、gc 后的可恢复性。选项至少覆盖：确认永久删除 / 改用 tag 保留（tag 无 upstream、普通 push 不传播）/ 取消。

```powershell
git branch -d <name>   # 已合入时使用；未合入 git 会拒绝，这是安全特性不是故障
git branch -D <name>   # 仅在用户知情确认后使用，stash 提交天然不可达于主线，通常走这条
git stash drop 'stash@{0}'  # 当场记录输出中的 sha，drop 后 stash reflog 立即消失
```

**禁止**：`git stash clear`（无差别批量销毁）、`reset --hard` 清场（会销毁并发会话在途工作）、未经确认的 `-D`。

### 步骤 5：删除后验证与证据链

输出最小可复述证据集合：

```powershell
git branch --list 'backup/*'   # 或 git stash list，确认目标已消失
git rev-parse HEAD             # 与步骤 1 基线逐字符一致
git status --short             # 为空，证明工作区零触碰
git fsck --no-reflogs --unreachable | Select-String <sha>  # 应出现 unreachable commit，证明引用已解除
```

子模块场景追加：`git submodule status` 前缀干净（无 `+`/`m`），父仓 `git status` 无 gitlink 漂移——纯 ref 操作不产生父仓提交。

若用户事后问恢复：gc 前用 `git fsck --unreachable` 找到 sha 再 `git branch <名> <sha>` 重建；gc 后如实告知不可恢复，不得假装能找回。

## 4. Gotchas

- **PowerShell 花括号陷阱**：`stash@{0}` 裸写会报「ScriptBlock 只能指定为 Command 参数的值」，必须单引号包裹。
- **diff 行数 ≠ 价值**：表格列宽填充、行尾双空格、转义符会制造大量行级差异，归一化后可能完全等价；反之真正的语义差异通常只剩寥寥几行，必须以归一化集合比对为准。
- **备份分支的双重身份**：它无 upstream、普通 push 不传播，但只要存在就会阻止 gc 剪枝——「保留恢复点」与「允许物理销毁」是同一个开关的两面，删除前要讲清。
- **stash 提交者可能是其他 agent**：先看 `git log -1 --format='%an %ci' 'stash@{0}'` 区分人工暂存与自动化代理暂存，处置口径在确认环节写明。
- **子模块 ref 操作不外溢**：子模块内建/删分支不改变父仓 gitlink；只有子模块 HEAD 移动才会让父仓出现 `M` 状态，不要为此制造多余的父仓提交。
- **备份语义纪律**（经验 949308）：「建备份分支指向某 commit」与「把工作区切换/回退到某 commit」是两件事，证据链中直接呈现哈希与指向关系，避免用户怀疑文件被回退或覆盖。

## 5. 来源

沉淀自 2026-11-21 会话（awesome-okf-xs 子模块 stash@{0} 全生命周期处置，实战对象 `cd967c84`）：机械归一化证实 94 行补丁为零语义差异的格式损坏稿 → 备份分支 `backup/stash-campaign-facts-20261024` → 可达性取证确认唯一引用且超 pruneExpire 窗口 → 用户知情后 `-D` 删除，HEAD 与工作区全程守恒。
