---
name: user-skill-sovereign-migration
version: 1.3.0
description: 把用户级 Skill 迁入 SpecWeave 主权区 .agents/skills。当用户说「迁入 .agents/skills」「用户级 Skill 入库」「原生迁移」「移入主权区」「为什么没放在 .agents/skills」，或迁入预检发现源不存在时，必须使用此技能。先核实推荐位置冲突与双根状态；有源才保真复制，两根均无副本则携带已有设计和本轮批准交接 skill-creator，迁移比较记不适用。保留有源质量分差归因，登记、联接、源清理与 Git 操作分别授权。不用于外部镜像、从零设计或质量门修复。
argument-hint: "<skill-name 或用户级目录> [仓库根]"
user-invocable: true
disable-model-invocation: false
paths:
  - ".agents/skills/**/SKILL.md"
  - ".agents/skills/README.md"
  - ".agents/skills/CHANGELOG.md"
  - ".agents/contract/capability-registry/02-skills.md"
title: "用户级 Skill 主权区原生迁移"
x-toml-ref: "../../../.meta/toml/.agents/skills/user-skill-sovereign-migration/SKILL.toml"
metadata:
  source: "会话 0b5028ae-4c67-46da-8e99-0c2b68ae9c3a、82aa536e-ed72-4370-bd04-6f0ef014f959、511919f2-09d9-46aa-b6bb-a423d6f9e91d、bfa02b57-7776-4a9f-8c9f-95b325d6bbdb；declared-consistency-fix 迁移 + 零源改根 + ci-gate 迁移质量门分差 + 缺源创建交接实测"
writes-state: false
---

# 用户级 Skill 主权区原生迁移

把已经可用、但仍放在 `~/.qoder/skills/` 的 Skill 迁入 SpecWeave 仓库的 `.agents/skills/`，并让它像原生 Skill 一样被发现、被索引、被质量门约束。若用户只说「迁入」、双根预检却均无副本，则走 §4.0A 向 `skill-creator` 交接创建，不执行复制或迁移比较。

## 1. Why

用户级目录与仓库主权区是两套发现体系。放在 `~/.qoder/skills/`，Skill 只对当前用户可见，不进入 README 索引、capability-registry、TOML 镜像和 CHANGELOG，也不受仓库质量门约束；放在 `.agents/skills/`，它才成为团队资产，能被链接门、质量门、docgen 和后续复用者找到。

但“复制过去”不等于迁移完成。三条轨道必须分清：

| 轨道 | 适用 | 登记与收尾 |
|---|---|---|
| 外部镜像 `skill-mirror-archive` | 外部平台/IDE 技能，要求原貌保真 | README + CHANGELOG 两处，不建 TOML |
| 原生迁移（本技能前半段） | 本地编写、需要按五要素治理 | 本技能负责迁入与内容验证；登记、联接分别获批后交接 `native-skill-surface-registration` |
| 从零创建 `skill-creator` | 双根均无副本的 Skill | 承接已有设计与本轮批准，缺设计才补设计；创建验收后登记另行授权 |

> **为什么位置决策必须前置？** 来源会话里，Skill 先在用户级目录创建，随后被连续纠正两次——“为何没有放在 `.agents/skills`?”与“移入 `.agents/skills` 目录”。返工成本不在复制，而在事后补位置判断、补登记、补质量门。先判断该不该迁，再动手。

> **为什么必须区分复制与联接？** 用户级与主权区各留一份实体内容，必然产生两份真相：后续修改只会落在其中一份，另一份继续漂移。当前约定是主权区保存权威副本，用户级用目录联接指回；本技能只负责把内容安全搬入主权区，联接与删除实体源目录交由 `native-skill-surface-registration` 按确认门执行。

> **为什么「迁入」不能直接当迁移执行？** 用户说「迁入 .agents/skills」时，源可能根本不存在。缺失探测的 `ENOENT` 是有效预检结果，不是迁移失败；只有误走读源、复制或比较步骤才会制造假失败。先判定双根状态，无源时交接创建，不造空源；当前不存在也不能单独证明历史上「从未写入」。

## 2. 适用边界

适用：

- 用户级 Skill 已能工作，但需要纳入 SpecWeave 的发现与治理体系
- 用户质疑“为什么没放在 `.agents/skills`”，要求迁入
- 需要为用户级 Skill 补 `version/title/x-toml-ref/paths` 等原生字段
- 需要把用户级 Skill 的正文、`references/`、`scripts/` 原样搬入仓库并验证保真
- 用户口头说「迁入」但双根均无副本 → 零源改根分支：不复制、不做迁移比较，携带设计与本轮批准交接 `skill-creator`

不适用：

| 场景 | 改用什么 |
|---|---|
| 外部平台/IDE 技能原貌归档 | `skill-mirror-archive` |
| 从零创建或大改内容 | `skill-creator` |
| 质量门掉分修复 | `skill-quality-gate-remediation` |
| 四处登记、双门验收、用户级 Junction | `native-skill-surface-registration` |
| Skill 已在仓库内，只想换目录 | `skill-migration-position-governance` 模式文档 |
| 方案已批准后仅更换目标根、且无源可迁 | `skill-target-root-switch-replan` 负责重规划；本技能判定无源并交接 `skill-creator` 创建 |
| 与 SpecWeave 无关、只服务个人跨项目 | 保留在 `~/.qoder/skills`，不迁移 |

## 3. 位置决策树

先比较推荐路径与项目主权区约定。推荐用户根但本仓约定优先 `.agents/skills` 时，明确说明冲突并确认最终路径，不默认采纳推荐，也不静默改根。用户后续明确选择用户根则服从该指令并退出本技能的迁入轨道；位置选择不自动批准内容、登记或联接。

```
这个 Skill 应该放在哪里？
├─ 任一根是联接、半套副本或探测错误？ → 先分类核实，不写入
├─ 主权区已有同名副本？ → 显式 Update 或冲突裁决，不覆盖、不同时更新两根
├─ 用户说「迁入」但两根均无副本？ → §4.0A 交接 skill-creator
├─ 有实体源，依赖 SpecWeave 的脚本/规则/索引？ → 原生迁移到 .agents/skills（本技能）
├─ 来自外部平台，要求原貌与来源追溯？ → skill-mirror-archive（镜像轨）
├─ 还不存在，需要设计新 Skill？ → skill-creator
├─ 已在 .agents/skills，只需换目录？ → skill-migration-position-governance
└─ 纯个人、与仓库无关？ → 保留用户级，不迁移
```

本技能的主权区目标为 `<repo-root>/.agents/skills/<skill-name>`，目录名与 frontmatter `name` 必须一致；最终根以本轮明确确认的位置为准。

## 4. 工作流

### 4.0 分流预检（零写入）

同时探测用户根与主权区同名目录的存在性、类型和联接信息，再选轨道；只读探测命令见操作规程 §1.1。用 `lstat` 或 Windows `Get-Item` 保留悬空联接信息，不把权限错误吞成缺失。

| 双根状态（联接或错误优先处理） | 轨道 |
|---|---|
| 任一根为联接，含悬空联接 | 停止，核实目标，不重复迁移或创建 |
| 权限错误、特殊文件、空目录或缺 `SKILL.md` 的半套副本 | 停止并分类，不当作不存在 |
| 目标已存在 | 核实权威副本与差异，走显式 Update 或冲突裁决；不以 Create 覆盖 |
| 源为含 `SKILL.md` 的实体目录，目标不存在 | §4.0B 有源迁移 |
| 两根均不存在，且不是联接 | §4.0A 无源交接 |

### 4.0A 零源改根分支（无源可迁）

触发：用户说「迁入」，但双根预检均无副本；这是创建交接，不是迁移执行。

1. 复述 delta：推荐根 → 本轮确认根；当前缺失不等于历史从未写入，有历史证据才作后者声明
2. 补查 `~/.agents/skills`、仓库同名登记与 TOML；若出现空壳、半套副本、联接或探测错误，停止并分类，不制造或清理源
3. 重读新根 frontmatter、登记、质量门与链接门约定，检查仓库与并发登记面状态
4. 向 `skill-creator` 交接已有设计、资源清单、双根探测事实、最终目标、当前设计批准状态、本轮批准的文件与内容范围，以及明确排除的操作；精确载荷见操作规程 §10
5. 已有本轮批准完整覆盖新根、Create 与内容时承接执行，不重复设计；只批准旧根或内容仍待确认时先补确认。历史会话授权不能代替本轮批准
6. `skill-creator` 负责创建前再次查重、按新根契约写入并验收；本技能不另写创建算法。目标若已出现则停止 Create，转 Update 或冲突裁决
7. 不读源全文、不复制；源目标哈希、正文保真、源侧质量门和质量分差全部记「不适用（无源）」，只记录目标检查的实测结果与退出码
8. 通过后报告「已在主权区新建，无源可迁」，不声称 move 或零漂移；登记、Junction、源清理、暂存、提交、推送分别授权，并发登记面脏时说明「登记延后」

> **为什么无源时必须换轨？** 复制与比较的前提是「源存在」。`ENOENT` 只是缺失预检，不需要编造替代迁移命令；无源交接应保留已有设计，改用创建流程。单产物 SHA256 只标识该产物，不能写成源目标哈希一致；没有比较对象的项目写「不适用」，不写 PASS。

> **与 `skill-target-root-switch-replan` 的分工：** 后者的 R1–R6 负责「方案批准后改根」的重规划；本技能负责双根判定与交接，`skill-creator` 负责获准后的创建和目标验证。只改根、不涉迁移时优先走前者。

### 4.0B 有源迁移预检（零写入）

1. 读取源 Skill 全文，列出 `references/`、`scripts/`、`assets/`、`evals/` 实际文件
2. 判断源路径是实体目录还是联接：
   - PowerShell：`Get-Item <path> | Select-Object LinkType, Target`
   - 已是联接说明它已指向某处，停止并核实，不要重复迁移
3. 确认目标目录不存在；若存在，停止并进入冲突裁决（覆盖/改名/放弃）
4. 确认仓库根：`git rev-parse --show-toplevel`，并判断是否在 submodule 内
5. `git status --short` 记录无关脏文件，后续不 stage、不 stash、不清理
6. 探测四个登记面是否已有同名条目，判断这是首次迁移还是重入

> **为什么先读全文再迁移？** 只按文件名复制会漏掉正文里写死的相对路径、资源引用和 frontmatter 依赖；用户级与项目级的元数据契约也不同，先读才能判断哪些字段要补、哪些正文要改。

### 4.1 提案与批准（零写入）

输出一张清单，至少包含：

| 项目 | 内容 |
|---|---|
| 源路径 | `~/.qoder/skills/<name>`（实体目录/联接） |
| 目标路径 | `<repo>/.agents/skills/<name>` |
| frontmatter 变更 | 新增/保留哪些字段 |
| 正文变更 | 只做原生化必要修改，列明章节 |
| 资源清单 | 将复制的 `references/`、`scripts/`、`assets/` |
| 交接事项 | 四处登记、质量门/链接门、Junction 收尾 |
| 收尾语义 | 仅迁入（保留源）还是迁入后联接（需单独确认） |
| 独立授权 | 分别列明登记、Junction、源移动或删除、暂存、提交、推送是否获批 |

等待用户确认后再写入。批准范围外的扩展回到本阶段补充；批准位置或内容不等于批准登记、联接、源清理或 Git 写操作。

### 4.2 原生化 frontmatter

在保留原有有效字段的前提下补齐：

```yaml
name: <skill-name>
version: <语义化版本>
description: <单行，未加引号，含触发场景与强制使用措辞>
argument-hint: "<...>"
user-invocable: true
disable-model-invocation: false
paths:
  - ".agents/skills/<skill-name>/**"
title: "<Skill 标题>"
metadata:
  source: "<会话与案例溯源，不写本机绝对路径>"
# 仅当 .meta/toml 镜像已创建时写：
x-toml-ref: "../../../.meta/toml/.agents/skills/<skill-name>/SKILL.toml"
```

`x-toml-ref` 的层数必须按文件实际位置推算：`.agents/skills/<name>/SKILL.md` 到仓库根是三级，因此是 `../../../`；不要照抄模板文件在 `.agents/skills/` 根目录时的 `../../`。

`x-toml-ref` 是条件字段，不是模板常量：`check-links.py --check-frontmatter-paths` 默认校验 `source` 与 `x-toml-ref`（`check-links.py:477`），`.meta/toml` 镜像尚未创建时写入必然报「文件不存在」，等于自造一条链接门断链。若本轮登记延后，`source`/`x-toml-ref` 一并延后；`metadata.source` 用会话 ID 等非路径文本。

> **为什么条件字段不能照抄模板？** 模板默认所有原生字段都已就位；实际迁移常常先交付内容、后补登记。镜像未建时写回指字段，链接门会立刻变红，而失败原因不是内容缺陷，而是模板假设与本轮范围不一致。

### 4.3 保真复制（仅有源轨）

- 正文与资源用文件复制完成，禁止手抄
- 复制前确认目标不存在，避免 `Copy-Item`/`cp` 变成嵌套目录
- 排除 `__pycache__`、`*.pyc`、`.DS_Store` 等运行残留
- 保留 `references/`、`scripts/` 的相对路径与兄弟依赖

### 4.4 内容级验证

有源迁移完成五项；无源新建只执行第 3–5 项及目标门禁，迁移比较一律不适用：

1. （仅有源）资源逐文件 SHA256 与源一致
2. （仅有源）`SKILL.md` 去掉 frontmatter 后，正文与源一致（除非提案列明了正文修改）
3. 全文无 `file:///`
4. `references/`、`scripts/` 中被正文引用的路径真实存在
5. 内部 Markdown 链接可达

有源质量门必须做**两侧对照**，而不是只看目标分数；无源不得运行源侧评分或计算分差：

1. 在目标目录与源目录用同一命令各跑一次（`check-skill-quality.py --path <dir> --json`），记录分数、错误/警告清单与退出码。
2. 计算分差并逐项归因：目标分差应只来自已批准的 frontmatter 变更；其余警告须能在源侧逐条找到对应项，才可判定「零漂移」。来源会话实测：源 65 分/7 warn → 目标 70 分/6 warn，+5 恰好是新增 `paths` 消掉的一条，残余 6 项在源侧逐条存在。
3. 目标 <100 时按批准范围分流：
   - 批准范围允许正文修改 → 转 `skill-quality-gate-remediation`，修完复跑 `--score --threshold 100` 再交接。
   - 批准范围明确排除正文（如「只迁入内容 + 验收」「正文不动」）→ **不得改正文凑分**；把未达标项、残余警告清单、两侧分差写入交付报告与交接载荷，标注「质量门未达标，修复待下一轮单独授权」。本轮不得把登记/联接表述为「已达标」。

> **为什么质量门要两侧对照？** 目标分数低不一定是迁入造成的：用户级与原生轨的元数据契约不同，有些警告在源侧本来就存在。只有同一命令在源与目标各跑一次、把分差逐项归因，才能区分「迁入漂移」与「既有内容特征」。

> **为什么批准范围排除正文时不能转修复？** `skill-quality-gate-remediation` 会改正文；当用户只批准「迁入内容 + 验收」且明示「正文不动」时，转修复即越权。正确动作是停止修复、把未达标项如实上报，把修复留给下一轮单独授权。

无源新建只报告目标质量门、链接门、格式与资源检查，记录真实退出码；源侧分数与分差均记「不适用」，不套用有源案例的数值。两轨满分验收均用 `--score --threshold 100`，不能只凭 `--verbose` 退出 0 宣称通过；目标失败时只在当前批准范围内修复。

### 4.5 移交登记与收尾

目标目录验证通过且本轮登记已获批后，才交接 `native-skill-surface-registration`，并附上事实：

- 操作类型 create / migrate、源与目标路径（无源注明不存在）
- frontmatter 与已批准正文变更摘要
- 有源哈希、正文与两侧质量分差的实测结果；无源各项填「不适用」
- 源目录当前是实体目录、联接还是不存在
- 登记、Junction、源移动或删除、暂存、提交、推送各自的本轮授权状态

登记、双门复验与 Junction 实现由该技能负责，但只能执行已授权部分；未获批或并发登记面被占用则如实报告待办，不覆盖他人改动。不要在本技能内另写一套登记模板，避免两处格式漂移。

### 4.6 移入收尾与报告

仅有源轨涉及实体源清理，且须同时满足：

- 目标目录校验全部通过
- 源与目标文件清单、哈希一致（frontmatter 差异已列明）
- 用户对源目录移动或删除给出单独明确授权，不能只凭“迁入”二字推定
- `native-skill-surface-registration` 已完成获批的 Junction 创建或明确报告联接状态

否则保留源目录；有源验收通过时写“已完成迁入，源目录保留”，未通过则报告未达标项。无源验收通过只写“已在主权区新建，无源可迁”，所有迁移比较均不适用；两者都不得虚称已 move。

## 5. 安全检查清单（逐项确认）

- [ ] 已说明推荐位置与主权区约定的冲突，并取得本轮最终路径选择，未静默改根
- [ ] 已判定双根存在性与联接类型，未把权限错误、空目录或半套副本当缺失
- [ ] 目标存在时已停止 Create，转显式 Update 或冲突裁决，未同时更新两根
- [ ] （无源）已携带已有设计、双根事实与本轮批准交接 `skill-creator`，未沿用历史权限
- [ ] （无源）读源、复制、源目标哈希、正文保真、源侧质量门及质量分差均标不适用，未声称 move 或零漂移
- [ ] （无源）已跨根查重并重读新根契约，创建前再次核实目标不存在
- [ ] （有源迁移）已读源 Skill 全文并盘点全部资源，目标目录不存在
- [ ] （有源迁移）已确认源路径是实体目录而非既有联接
- [ ] 已输出提案并取得本轮用户确认，批准前零写入
- [ ] 已确认仓库根与 submodule 状态，未触碰无关脏文件
- [ ] `x-toml-ref` 深度按文件实际位置推算，非照抄模板
- [ ] （有源迁移）复制采用文件复制并做 SHA256 比对，无手抄
- [ ] 已确认正文仅按提案列明的范围修改
- [ ] 已确认无 `file:///`、无运行残留、引用资源存在
- [ ] （有源迁移）质量门已在源与目标两侧用同一命令各跑一次，分差可逐项归因
- [ ] 质量门 <100 时已按批准范围分流：可改正文则转修复，不可改正文则如实上报未达标项
- [ ] `x-toml-ref` 仅在 `.meta/toml` 镜像已创建时写入；登记延后时 `source`/`x-toml-ref` 一并延后
- [ ] 四处登记与 Junction 各自获批才移交执行，否则已报告待授权或并发占用
- [ ] 源移动或删除前已获得单独且明确的授权
- [ ] 未暂存、未提交、未推送，除非用户对各项明确授权

## 6. Gotchas（陷阱与反直觉行为）

1. **源目录可能已经是联接**：直接复制会复制目标内容或形成环；先用 `Get-Item | Select LinkType, Target` 判断。
2. **`x-toml-ref` 层数会错**：模板在 `.agents/skills/` 根目录时是 `../../`，迁到子目录后必须多一层。按文件实际位置数，不按记忆。
3. **复制会嵌套**：目标已存在时 `Copy-Item -Recurse` 可能生成 `dst/<name>`；复制前必须确认目标不存在。
4. **copy 不等于 move**：删除实体源目录是独立授权，校验通过也不能自行推定。
5. **两份实体必然漂移**：用户级与主权区同时保留实体内容时，后续修改只会落在其中一份；最终状态应是一个权威副本加一个联接。
6. **表头计数可能本来就错**：登记面由 `native-skill-surface-registration` 按“表头数字 = 表体行数”校正；本技能不要顺手另改一套。
7. **`check-links` 对单文件可能假通过**：`--path` 传单个文件时可能按目录解析，扫 0 个文件也报通过；新增链接目标要用显式存在性检查兜底。
8. **`source` 字段断链不一定是本次引入**：frontmatter 路径按文件所在目录解析，仓库根相对写法天然报错；先与 HEAD 对照再定性。
9. **质量门 70 分不等于达标**：原生轨验收用 `--threshold 100` 且全项通过；65 分常见构成是一个 error 加四个 warn。
10. **`Edit` 零匹配先重读**：迁移中修改正文时，`old_string` 不匹配通常是文件已被前一步改动；重读后再编辑，不要反复盲试。
11. **`git add -A` 会混入他人变更**：共享工作区按路径精确暂存，提交前用 `git diff --cached --name-status` 复核。
12. **不要用 `rm -rf` 清理用户级目录**：空目录用 `rmdir`（非空即失败），非空目录是实体副本信号，先报告再处理。
13. **「迁入」是意图不是证据**：先探测双根存在性与联接类型；目标已有副本不能 Create 覆盖，旧根缺失也不能造源复制。
14. **`ls` 输出为空不等于从未写入**：空目录、联接与权限失败都可能表现为空；`ENOENT` 仅证明当前缺失，历史结论还需会话证据。
15. **无源时不要伪造“哈希一致”**：复制、源目标哈希、正文保真、源侧评分和质量分差均不适用；单产物哈希不能证明迁移保真，目标满分也不代表零漂移。
16. **方案批准后改根归 `skill-target-root-switch-replan`**：本技能只做双根分流与交接，`skill-creator` 承接已有设计和本轮批准完成创建，不另写重规划或创建流程。
17. **目标分数低不必然是迁入失败**：有源时必须与源侧同命令分差对照并逐项归因（如新增 `paths` 带来的 +5）；无源时只诊断目标，不能凭空构造源侧基线。
18. **批准范围排除正文时，「转修复」是越权**：`skill-quality-gate-remediation` 会改正文；范围只批「迁入 + 验收」时应停止修复、上报未达标项，把修复留给下一轮单独授权。
19. **`x-toml-ref` 不是无条件字段**：`check-links.py` 默认校验 `source` 与 `x-toml-ref`；`.meta/toml` 镜像未建时写入等于自造断链，登记延后则两个回指字段一并延后。
20. **位置纠正不等于全套授权**：推荐路径不能压过项目约定，项目默认也不能压过用户的新选择；登记、Junction、源清理及每项 Git 写操作仍需本轮独立授权。

## 参考

- 精确命令、哈希/正文比对脚本与交接载荷：[references/migration-procedure.md](references/migration-procedure.md)
- 已验证案例（declared-consistency-fix）：[references/case-declared-consistency-fix.md](references/case-declared-consistency-fix.md)
- 已验证案例（零源改根）：[references/case-zero-source-root-switch.md](references/case-zero-source-root-switch.md)
- 已验证案例（ci-gate-effectiveness-audit 迁移与质量门分差）：[references/case-ci-gate-migration.md](references/case-ci-gate-migration.md)

## Changelog

| 版本 | 日期 | 变更 |
|---|---|---|
| 1.3.0 | 2026-10-24 | 依据会话 `bfa02b57-7776-4a9f-8c9f-95b325d6bbdb`，增量修订无源分支：推荐位置冲突显式确认、双根预检与目标存在保护、携带已有设计及本轮批准交接 `skill-creator`；复制/源目标哈希/正文保真/源侧质量门/质量分差均按无源不适用；登记、Junction、源清理、暂存、提交、推送分别授权。保留有源保真与分差归因，同步操作规程和案例分工。 |
| 1.2.0 | 2026-10-24 | 补充三条实测分支。依据会话 `511919f2-09d9-46aa-b6bb-a423d6f9e91d` 的 ci-gate-effectiveness-audit 迁移：①质量门在源与目标两侧用同一命令各跑一次，用分差证明零漂移（源 65/7 warn → 目标 70/6 warn，+5 为新增 `paths`）；②批准范围排除正文时，<100 不得改正文凑分，应上报未达标项并留待下一轮授权；③`x-toml-ref` 仅在 `.meta/toml` 镜像已创建时写入，登记延后则 `source`/`x-toml-ref` 一并延后。 |
| 1.1.0 | 2026-10-24 | 新增零源改根分支。依据会话 `82aa536e-ed72-4370-bd04-6f0ef014f959`：用户说「迁入 .agents/skills」时旧根从未写入，复制与哈希不适用。工作流拆为 4.0 分流、4.0A 零源改根、4.0B 有源迁移；补充旧根存在/联接取证、无源不得伪造哈希结论，交接 `skill-target-root-switch-replan`；迁移入主权区并补齐原生 frontmatter。 |
| 1.0.0 | 2026-10-23 | 初始版本。基于会话 `0b5028ae-4c67-46da-8e99-0c2b68ae9c3a` 的 declared-consistency-fix 迁移，固化位置决策、原生化、保真复制、内容验证与登记/Junction 交接门。 |
