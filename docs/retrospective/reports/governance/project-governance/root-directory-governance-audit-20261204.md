---
id: "root-directory-governance-audit-20261204"
title: "仓库根目录治理全面复盘：白名单式区域表下的 46 个目录与 14 个无归属入库槽位"
created: 2026-12-04
source: 仓库根目录只读实测（46 个非 .git 目录 = 19 入库 / 25 忽略 / 2 未忽略未跟踪；26 个根文件 = 21 入库 / 5 忽略）+ git check-ignore -v 逐条归属核验 + 目录体积递归盘点（.chaos 221129.1 MB / 2014966 文件，.git 1397.7 MB，docs 7942.7 MB）+ git grep 引用计数 + AGENTS.md 区域表覆盖比对
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/governance/project-governance/root-directory-governance-audit-20261204.toml"
tags: [root-directory, workspace-governance, region-routing, template-drift, ignore-rules, hygiene-check]
---

# 仓库根目录治理全面复盘：白名单式区域表下的 46 个目录与 14 个无归属入库槽位

> **口径要点**：本报告只回答一件事——**根目录为什么持续长出不该在这里的条目，以及按什么顺序收口**。
> 全部数字来自 2026-12-03 在本仓库的**只读实测**，复跑命令见「附录 A」，事实台账见「§3」（F-01 – F-24）。
> 本轮**只新增一份报告与三处登记**，不移动、不删除、不重命名任何根层条目：方案部分全部为**待批准的提案**（§6），其中 P1 五项需逐项裁决。

> **执行更新（2026-12-04，用户裁决后单独授权）**：P1 三项已落地——**B1** `count_wikis.py` → `.agents/scripts/archive/`（含自定位回溯修正与引用更新）；**B2** `research/agent-frameworks-comparison/` → `docs/retrospective/reports/competitive-analysis/`（补 frontmatter、建 index.md、入 toctree 与 README 表）；**B3** `history-map-courseware/` → `apps/history-map-courseware/`（登记 apps 应用路由表根级行）。根层目录 **46 → 44**、根层文件 **26 → 25**、入库根目录 **19 → 17**（`research/` 与 `history-map-courseware/` 两条同时移出根层，后者在 `apps/` 内转为应用）。**B4（模板废止路径）已于同日执行**：`templates/agent-workspace-hub/.agents/docs/**` 迁至根 `docs/` 布局（`docs/{README,tech/references/development-standards,knowledge/README,retrospective/README,retrospective/patterns/README}`），模板 AGENTS.md 补「文档边界」条款并把 3 处 `../../docs/` 改为 `docs/`（复制到新项目后仍可解析），`.agents/README.md` 移除 docs 子树并加废止说明。**B5（双桥归位）已于同日执行（裁决选①）**：`specweave-bridge-skeleton/` → `specweave-bridges/hermes/`、`specweave-dsh-bridge/` → `specweave-bridges/dsh/`（25 个文件经 `git mv` 迁移，Git 识别为重命名），新增命名空间入口 `specweave-bridges/README.md`（归位判定树 + 新增宿主桥契约），`AGENTS.md` 核心规范入口表的桥行改为命名空间行（Hermes 桥此前在 `AGENTS.md` 与 `.agents/context-routing.md` 均无登记）。根层目录 **44 → 43**、入库根目录 **17 → 16**，F-02 所列无归属入库目录 **14 → 10**。**P0-A1、P0-A2 与 P2 三项（C1–C3）已于同日执行**，结果见 §6 各行与段末。**frontmatter 归属于同日裁决并执行（纳入分层）**：该义务只是 `check-frontmatter.py` 的判定口径（带 frontmatter 即须有 `id` 与 `x-toml-ref`，镜像路径机械得出、无根目录白名单），未接入任何自动门禁；`specweave-bridges/` 下 4 个带 frontmatter 的文件已补全并建镜像，规则写入 `.meta/README.md`；同时修正 B5 提交遗留的一处错误——`dsh/ACCESS.md` 的 `source` 路径多写一级（该字段为散文式写法，链接门不按路径校验，故 B5 验收时未报出）。镜像范围之外的其余入库目录仍有 **16 个入库文件**属同类情况（`templates/` 8、`work/` 3、`.github/` 2、`.meta/` 2、`promotion/` 1），未处理。**P0-A1、P0-A2 与 P2 三项的执行结果（2026-12-04，用户逐项裁决后）**：A1——`.gitignore` 新增 `/.ruff_cache/` 与 `/.screenshots/`，各带一行用途注释，`git check-ignore -v` 均命中。A2——删除 4 个空目录（`.benchmarks`、`.uploads`、`.screenshots`、`Claw`），清空 2 个回收站目录（7 个文件 / 0.08 MB）；复核更正：`.claude` **不是空目录**（含指向 `.agents/commands` 的目录联接与 `skills/`），不在删除范围；`.benchmarks` 与 `.screenshots` 在数小时内被各自工具**重建为空目录**，说明这类目录由工具管理、忽略规则才是有效处理，删除只是暂时；根层目录 **43 → 41**（删 4 个、重建 2 个）。C1——`AGENTS.md` 新增「根目录准入规则」一节。C2——新增 `.agents/scripts/git-repo/check-root-hygiene.py` 与配套测试（24 项通过，覆盖率 98%），以 `--warn-only` 接入 `ci-check.ps1` 第 23 步；白名单覆盖当前 16 个入库根目录与 20 个入库根文件，自扫描结果为未登记 0、未忽略未跟踪 0、空目录 4。C3——`development-standards.md` 新增「根目录命名约定」一节。**仍开放**：F-02 所列 10 个无归属入库目录尚未进入 `AGENTS.md` 的两张表，目前只是列入检查脚本的白名单并注明登记处；完整的 23 步 CI 流水线未在共用工作树内跑通验证（文档生成类步骤会改写他人文件），留待提交前或 CI 执行。

## 结论速览

| 问题 | 结论 |
|---|---|
| 根目录有多少条目？ | **73**（46 个目录 + 26 个文件 + `.git`） |
| 区域契约覆盖多少？ | **8 / 46 个目录**（`.agents`/`apps`/`projects`/`vendor`/`docs`/`.temp`/`.chaos`/`.tools`），覆盖率 **17%**（F-01） |
| 入库目录里有多少没有归属声明？ | **19 个入库根目录中 14 个**既不在四大区域表、也不在本地工作区表（F-02） |
| 制度文本与可复制样例一致吗？ | **不一致。** `templates/agent-workspace-hub/` 仍在分发 `.agents/docs/` 路径，而 `AGENTS.md` 已宣告该路径 2026-08-31 废止（F-12） |
| 内容类目录落在哪？ | `research/`（4 文件，**引用数 0**）、`promotion/`（8 文件）、`history-map-courseware/`（28 文件）在根，而 `docs/` 有对应主题目录（F-09、F-10） |
| 根层有检查器吗？ | **没有。** `.temp/` 有 `check-temp-lifecycle.py`，根目录侧无等价检查器（F-20） |
| 体量在哪？ | 忽略区 `.chaos/` **221129.1 MB / 2014966 文件**，是本仓最大单点；根目录整洁与磁盘瘦身不是同一件事（F-23） |

**一句话判断**：根目录的问题不是"文件太多"，而是**区域表只写了白名单、没写兜底规则，也没有根层盘点器**——未声明的目录既没被禁止、也没被登记，于是每个新工具、每次并行会话都在根层开一个新槽位；制度文本改了，可复制样例没改，废止路径还在被批量分发。

---

## 1. 目标与边界

| 项 | 内容 |
|---|---|
| 复盘对象 | 仓库根目录 `D:\spaces\SpecWeave\`（仅根层条目，不含四大区域内部） |
| 观测方式 | 全部**只读**：目录枚举、`git check-ignore -v` 逐条归属、`git ls-files` 跟踪核验、目录递归体积统计、`git grep` 引用计数 |
| 允许动作 | 新增本报告、`index.md`/`README.md` 两处登记、`.meta/toml` 镜像一份 |
| **禁止动作** | 删除/移动/重命名任何根层条目；`git clean`；修改 `.gitignore`（P0 提案待批）；提交与推送 |
| 可回滚性 | 本轮改动仅为新增文件，`git status` 可完整核对 |

## 2. 基线（同一口径，可复跑）

```
$root='D:\spaces\SpecWeave'
Get-ChildItem $root -Force                              # 根层条目枚举
git -C $root check-ignore -v -- <name>                  # 逐条命中哪一条忽略规则
git -C $root ls-files | %{ ($_ -split '/')[0] } | Group-Object   # 每个根目录的跟踪文件数
git -C $root grep -F -- <name>                          # 引用计数
```

| 指标 | 实测值 |
|---|---|
| 根层目录（含 `.git`） | 47 |
| 其中**入库** | **19** |
| 其中**被忽略** | **25** |
| 其中**未忽略且未跟踪** | **2**（`.ruff_cache`、`.screenshots`） |
| 根层文件 | 26（**21 入库** + 5 忽略：`.coverage`、`.env`、3 个 `.wbapp_*.genie`） |
| 完全空目录 | **5**（`.benchmarks`、`.claude`、`.screenshots`、`.uploads`、`Claw`） |
| 回收站目录 | 2（`.Trash-0`、`.Trash-1001`） |
| `AGENTS.md` 区域表覆盖的根目录 | **8** |

## 3. 事实台账（F-01 – F-24）

> G1 口径：本节只陈述观测结果，不做因果推断；推断集中在 §4。

### 3.1 契约覆盖

| ID | 事实 |
|---|---|
| F-01 | `AGENTS.md` 的「四大顶层区域」表登记 4 个目录，「本地非版本控制工作区」表登记 5 个目录（其中 `external/`、`playground/` 在磁盘上**不存在**），合计登记 9 条、实际存在并有契约的 **8** 条 |
| F-02 | 19 个入库根目录中，**14 个**不在任何区域表内：`.meta`、`.trae`、`.github`、`.gitcode`、`.githooks`、`.vscode`、`work`、`templates`、`promotion`、`research`、`history-map-courseware`、`scripts`、`specweave-dsh-bridge`、`specweave-bridge-skeleton` |
| F-03 | 25 个被忽略根目录中，`.temp`/`.chaos`/`.tools` 3 条有契约；`.cache`、`.cowork-temp`、`.uploads`、`.uvcache`、`.venv-support-agent`、`.arts`、`.codeartsdoer`、`.codebuddy`、`.listenhub`、`.workbuddy`、`.workbuddy-ai`、`.cloudbase`、`.security`、`.creative-design`、`.trae-html-share-packages`、`.Trash-*` 等 **22 条**只在 `.gitignore` 里有注释、无独立契约入口 |

### 3.2 内容类目录（本应在 `docs/`）

| ID | 事实 |
|---|---|
| F-09 | `research/agent-frameworks-comparison/` 含 2 篇 Markdown（`comparison.md`、`milestone-review.md`）+ 2 个 `.artifact.json`，全仓**引用数 0**；`AGENTS.md` 已明示技术选型/对比报告的位置是 `docs/retrospective/reports/competitive-analysis/` |
| F-10 | `history-map-courseware/` 28 文件 / 5.3 MB，入库 18 个文件，全仓引用 **2 处**（其一为自身 README）；2026-11-11 的 `link-gate-frontmatter-and-ci-hardening-20261111.md#L352` 已把它登记为「需人裁决是否迁移；本工作线未触碰」 |
| F-11 | `promotion/` 8 文件（知乎稿 + 方法论稿 + 妙屋大使素材含 2 张 PNG），入库 8 个文件，全仓引用 33 处 |

### 3.3 制度与样例漂移

| ID | 事实 |
|---|---|
| F-12 | `templates/agent-workspace-hub/.agents/docs/` 下存在 5 个文件（`README.md`、`development-standards.md`、`knowledge/README.md`、`retrospective/README.md`、`retrospective/patterns/README.md`），路径形态即 `.agents/docs/` 子树；`AGENTS.md` 文档边界条款第 ④ 项声明该路径 2026-08-31 整体迁移后**已废止**，禁止新建或写入 |
| F-13 | `templates/agent-workspace-hub/` 被 `.agents/skills/workspace-triplet-scaffold/SKILL.md#L112` 登记为「根工作区模板」，即它是**会被复制**的样例，不是历史残留 |

### 3.4 并列与退役槽位

| ID | 事实 |
|---|---|
| F-14 | 两个宿主入口桥并列根层：`specweave-bridge-skeleton/`（Python 骨架，入库 8 文件，被 `.agents/scripts/tests/specs/test_specweave_bridge_detector.py` 直接被测）与 `specweave-dsh-bridge/`（Cordis 插件，入库 17 文件，`AGENTS.md#L100` 有专表行） |
| F-15 | `.trae/specs/standards-tools/add-dsh-specweave-bridge/spec.md#L140` 已登记「根级目录的 frontmatter 义务未定：`.meta/toml/` 只镜像 `.agents`/`.trae`/`apps`/`docs`/`projects`，根级目录无 TOML 归属」 |
| F-16 | 根层 `count_wikis.py` 文档字符串自述「一次性迁移辅助脚本，**已退役**」，全仓引用 7 处；根层 `check_mermaid.py` 是**有契约的兼容包装**（`CLAUDE.md` 常用命令段直接列出 `python check_mermaid.py`），实际逻辑转发到 `.agents/scripts/git-repo/repo-check.py mermaid` |
| F-17 | 根层 `scripts/` 只有 2 个文件（`visual-verify/README.md`、`visual-verify/visual-verify.mjs`）；脚本主目录是 `.agents/scripts/`（入库 5000+ 文件） |
| F-18 | 根层 `templates/` 与本仓 `.agents/templates/`（模板规范容器）同名不同职责，`AGENTS.md` 只登记后者 |

### 3.5 忽略规则与本机产物

| ID | 事实 |
|---|---|
| F-19 | `.ruff_cache/` **未被 `.gitignore` 覆盖**，其自带的 `.gitignore`（内容为 `*`）使其不出现在 `git status`；`.screenshots/` 未忽略且为空目录，`git status` 同样不显示空目录 |
| F-20 | 根目录侧无检查器：`.temp/` 有 `check-temp-lifecycle.py` + CI 门禁，`.chaos/` 有操练场协议，根目录没有等价的「条目 ⊆ 白名单」检查 |
| F-21 | `.gitignore` 共 257 行、约 40 条与本机工作产物相关的规则逐条带注释；本报告新增条目需遵循同一「注释说明用途」写法 |
| F-22 | 根层 5 个忽略文件为 `.coverage`（53 KB）、`.env`（36 B，含密钥类内容，规则命中 `.gitignore#L58`）、3 个 `.wbapp_*.genie`（各约 150 B，规则命中 `#L178`） |

### 3.6 体量

| ID | 事实 |
|---|---|
| F-23 | 目录递归盘点（MB / 文件数）：`.chaos` **221129.1 / 2014966**、`projects` 25757.6 / 659049、`apps` 13746.3 / 15656、`docs` 7942.7 / 48890、`.temp` 3497.9 / 151183、`.cache` 2714.0 / 89、`.git` 1397.7 / 6526、`work` 810.2 / 280、`.cowork-temp` 689.0 / 20308 |
| F-24 | 根层文件总字节数约 150 KB（26 个文件，最大 `AGENTS.md` 25056 B、`build.sh` 20561 B），相对 F-23 的目录体量可忽略 |

## 4. 洞察（G2：现象 + 根因 + 影响 + 建议）

**I-01｜白名单区域表，无兜底规则**
- 现象：F-01、F-02——登记 8 条，实存 46 个目录，14 个入库目录无归属。
- 根因：`AGENTS.md` 的区域表是**白名单**（写清"谁在里面"），缺少反向规则（"不在表内的目录该落到哪里"）。新增区域有完整 SOP（`context-routing.md` 的对称检查表），但**新增一个不入表的目录零成本**。
- 影响：新工具/新会话默认在根层开槽位（`.arts`、`.codeartsdoer`、`.codebuddy`、`.listenhub`、`.workbuddy*` 五条 IDE 产物各占一个根级隐藏目录）；读者无法从根目录判断哪些是仓库资产。
- 建议：P2-C1 增加「准入 + 兜底」条款；P2-C2 增加根层检查器把"未登记"变成可观测项。

**I-02｜模板是制度的执行端，制度改了模板没改**
- 现象：F-12、F-13——`templates/agent-workspace-hub/.agents/docs/` 仍在分发已废止路径，且被 Skill 登记为"根工作区模板"。
- 根因：2026-08-31 的 `.agents/docs/` → `docs/` 整体迁移改了**规范与主仓实物**，未覆盖**可复制样例**；样例不参与主仓断链检查（它指向自己的相对结构，永远"链接有效"）。
- 影响：每复制一次即批量复制废止路径，新工作区天然长出与主仓不一致的文档布局；错误不是一次性的，是**按复制次数复利**的。
- 建议：P1-B4 优先处置——这是唯一"改了就能阻止未来错误"的项。

**I-03｜根目录是默认落盘出口，`docs/` 的结构性约束不起作用**
- 现象：F-09、F-10、F-11——三处内容类目录落根，其中 `research/` 引用数 0。
- 根因：AGENTS.md 有"新增对外可读文档一律入 `docs/`"的规则，但**没有对应的落盘前判定工具**（`check-report-categorization.py` 只管 `docs/` 内部的分类），根层内容目录不触发任何告警。
- 影响：内容资产在 `docs/`（有 Sphinx toctree、断链门禁）与根层（无 toctree、无索引）两套体系里分裂；`research/` 这类 0 引用目录等于**事实上的孤岛**。
- 建议：P1-B2（`research/` 迁 `docs/retrospective/reports/competitive-analysis/`）、P1-B3（`history-map-courseware/` 按 F-10 挂账人裁决）。

**I-04｜"根级宿主集成"是一个未命名的区域**
- 现象：F-14、F-15——两个桥并列根层，根级目录无 TOML 归属。
- 根因：宿主入口桥天然要在根层（需被宿主发现），但三层路由体系只定义了四区域 + 5 个工作区，**没有第五类"根级集成包"**。
- 影响：同职责的两个包分占两个槽位，命名无层级（skeleton vs dsh 不在同一命名空间）；根级目录的元数据义务悬空（F-15 已挂账）。
- 建议：P1-B5 二选一——①收拢为 `specweave-bridges/{hermes,dsh}/`；②在 `AGENTS.md` 登记"根级宿主集成区"并给出 frontmatter 义务。二选一必须写入文档，否则下次仍是直觉决策。

**I-05｜退役与在职混放，根层缺乏状态标记**
- 现象：F-16、F-17、F-18。
- 根因：脚本"退役"只写在文档字符串里，没有目录级/文件级状态标记；根层 `scripts/`、`templates/` 与 `.agents/scripts/`、`.agents/templates/` 同名，靠人际记忆区分。
- 影响：读者需打开文件才能知道 `count_wikis.py` 已退役；同名目录造成"改错位置"的持续风险。
- 建议：P1-B1（退役脚本处置）+ 命名收敛（根层不再新增与 `.agents/` 同名的目录）。

**I-06｜本机产物绕过忽略规则，靠工具自忽略**
- 现象：F-19、F-22——`.ruff_cache` 靠自身 `.gitignore` 隐藏，`.screenshots` 空目录靠"git 不跟踪空目录"隐藏。
- 根因：`.gitignore` 按"已踩坑逐个补注释"演进（F-21），缺"未命中任何规则的新目录"的兜底检查。
- 影响：`git status` 干净被误读为"根目录干净"；一旦 ruff 停止写自忽略文件，缓存即出现在待提交区。
- 建议：P0-A1 补两行忽略规则；P2-C2 检查器把"未忽略未跟踪"作为 warn 输出。

**I-07｜根目录整洁 ≠ 磁盘瘦身**
- 现象：F-23、F-24——忽略区 `.chaos` 221 GB / 201 万文件，而根层文件总计 150 KB。
- 根因：根层条目问题与体量问题**不同源**：前者是治理归属，后者是保留期与配额。
- 影响：把两件事混为一谈会得出错误优先级（去删 150 KB 的根文件）。
- 建议：本报告只管归属（§6）；体量治理走 `.chaos` 操练场协议与 `.temp` 生命周期，单独立项。

## 5. 第一性原理：根目录应当承载什么

剥离"习惯放这里"的历史，根目录的唯一职责是——**让进入仓库的人在 10 秒内判断这是什么类型的仓库，并找到唯一的下一步**。据此三条约束：

1. **可判定**：每个根层条目必须能一句话回答"它属于哪一类、由谁治理"；回答不了的条目即治理负债。
2. **唯一落点**：同一种产出只有一个目录（内容→`docs/`、脚本→`.agents/scripts/`、模板→`.agents/templates/`、实验→`.chaos/`、临时→`.temp/`）。同名不同职责是许可缺陷，不是便利。
3. **入口优先**：根层只放**入口与契约**（`README.md`、`AGENTS.md`、`CLAUDE.md`、区域目录、必需配置文件），不放"某次任务的产物"。

由约束 1 推出白名单必须有兜底（I-01）；由约束 2 推出模板必须与制度同源（I-02）、内容不得落根（I-03）；由约束 3 推出宿主桥属"入口"可留根，但必须归到同一个命名空间（I-04）。

## 6. 整理方案（提案，待批准）

> G4 口径：每条为单一职责、可独立验证、可单独回滚的最小动作；**未经批准不执行任何 P1 项**。

### P0｜零风险，可当轮执行

| ID | 动作 | 验收 | 回滚 |
|---|---|---|---|
| A1 | `.gitignore` 增 `/.ruff_cache/` 与 `/.screenshots/`（带一行用途注释，遵循 F-21 写法） | `git check-ignore -v .ruff_cache .screenshots` **✅ 已执行（2026-12-04）**：两条规则各带一行用途注释；`git check-ignore -v` 均命中（`.gitignore` 第 27、132 行） | 删除两行 |
| A2 | 输出「空目录与回收站清单」供裁决：`.benchmarks`、`.claude`、`.screenshots`、`.uploads`、`Claw`、`.Trash-0`、`.Trash-1001` | **✅ 已裁决并执行（2026-12-04）**：删除 `.benchmarks`、`.uploads`、`.screenshots`、`Claw` 四个空目录，清空 `.Trash-0`、`.Trash-1001`（7 个文件 / 0.08 MB）；`.claude` 经复核**不是空目录**（含指向 `.agents/commands` 的目录联接与 `skills/`），不删；`.benchmarks` 与 `.screenshots` 随后被各自工具**重建为空目录** | 无需回滚（空目录由所属工具按需重建） |
| A3 | 本报告落盘 + `index.md` toctree + `README.md` 登记 + `.meta/toml` 镜像 | `check-links.py --path` 该目录 0 断链；toctree 条目可解析 | 删除 4 个新增文件 |

### P1｜需逐项裁决（一次一个原子提交）

| ID | 动作 | 影响面 | 验收 | 前置 |
|---|---|---|---|---|
| B1 | `count_wikis.py` 处置：迁入 `.agents/scripts/archive/` 或删除；若保留则在文件头加 `@deprecated` 与退役日期 | 7 处引用需同步 | `git grep count_wikis` 无悬空引用；`pytest` 全绿 | 确认无 CI 依赖 |
| B2 | `research/agent-frameworks-comparison/` → `docs/retrospective/reports/competitive-analysis/`，并登记该目录 `index.md` | 4 文件；引用数 0，迁移零断链风险 | 迁移后 0 断链；源目录消失；`research/` 清空后可删 | 确认两份报告可公开 |
| B3 | `history-map-courseware/`（28 文件 / 5.3 MB）→ `docs/knowledge/` 对应主题 或 `playground/` | 2 处引用需改 | 迁移后 0 断链 | **人裁决**（F-10 已挂账 23 天） |
| B4 | `templates/agent-workspace-hub/` 的 `.agents/docs/**` 改为根 `docs/` 布局；同步 `workspace-triplet-scaffold/SKILL.md#L112` 的模板说明 | 5 文件 + 1 处规范引用 | **✅ 已执行（2026-12-04）**：5 个骨架文件迁至 `docs/{README,tech/references/development-standards,knowledge/README,retrospective/README,retrospective/patterns/README}`；判据用**结构检查** `git ls-files templates/ \| grep -F '.agents/docs'` 为 0（目录已不存在），模板内仅保留 4 处「该布局已废止」的**说明性提及**作反向护栏 | 无 |
| B5 | 宿主桥归位：①`specweave-bridges/{hermes,dsh}/` 收拢；②或 `AGENTS.md` 登记「根级宿主集成区」+ frontmatter 义务 | 取决于选项：①原估「改测试常量与 10 处引用」，实测为**测试侧 3 处自定位** + **7 个文件 21 行活引用**（含 dsh 技能文件 frontmatter `source` 中的 3 条路径——按旧目录名搜索找不到，由链接门 `--check-frontmatter-paths` 报出）；②仅加表行 | **✅ 已执行（2026-12-04，选①）**：旧路径在 `git ls-files` 中零残留（结构判据）；`pytest .agents/scripts/tests/specs/test_specweave_bridge_detector.py` 30 项、`node tests/bridge.test.js` 48 项全绿；`AGENTS.md` 有命名空间表行且路径可达 | 已裁决 |

### P2｜制度层，防复发（建议独立立项）

| ID | 动作 | 要点 |
|---|---|---|
| C1 | `AGENTS.md` 增「根目录准入规则」：白名单 + 兜底——新根目录必须①在区域表/工作区表登记②给出契约入口③否则默认落 `.chaos/`（实验）或 `.temp/`（临时），内容类一律 `docs/` | 与现有「新增顶层区域 SOP」互补：SOP 管"已决定要加"，本条管"没登记的怎么办" **✅ 已执行（2026-12-04）**：`AGENTS.md` 工作区表之后新增「根目录准入规则」一节（落点表、登记义务、命名约束），登记义务指向 C2 的白名单 |
| C2 | 新增 `.agents/scripts/git-repo/check-root-hygiene.py`：根层条目 ⊆ 登记白名单，输出未登记项 / 未忽略未跟踪项 / 空目录 | **必须 warn-only 一个周期**再决定是否入 CI 硬门禁（见 §7-V3） **✅ 已执行（2026-12-04）**：脚本与 24 项测试（覆盖率 98%）就位，`ci-check.ps1` 第 23 步以 `--warn-only` 接入；自扫描结果为未登记 0、未忽略未跟踪 0、空目录 4 |
| C3 | 命名约定：根层不再新增与 `.agents/` 同名目录（`scripts/`、`templates/` 为存量）；宿主桥统一收进命名空间 | 写入 `development-standards.md` 路径约定节 **✅ 已执行（2026-12-04）**：`development-standards.md` 新增「根目录命名约定」一节（镜像版本 1.1 → 1.2） |

### 建议执行顺序

```
P0(A1→A2→A3)  →  B4（治本·阻断未来复制）  →  B1 → B2  →  人裁决 B3/B5  →  C1 → C2 → C3
```

## 7. 对抗审查（V：四视角攻击）

| 视角 | 攻击 | 处置 |
|---|---|---|
| 魔鬼代言人 | 「B2 把 `research/` 迁 `docs/` 只是制造第二次搬家，0 引用说明没人需要它」 | 采纳一半：迁移时**必须**登记 `competitive-analysis/index.md`，否则等于换个地方当孤岛；若裁决认为无用，删除优于静默保留 |
| 新人视角 | 「B5 给了两个选项，等于把决策成本推给下一个人」 | 采纳并已兑现（2026-12-04，B5 选①）：判定树为「根层同类集成包 ≥2 个 → 收拢命名空间；=1 → 单目录 + 表行」，写入与桥同处的 `specweave-bridges/README.md`「归位判定树」，新增宿主桥时不必回查本报告 |
| 约束极限 | 「根目录 73 个条目看着多，但 150 KB 而已，为什么值得立项」 | 采纳修正：本项价值在**可判定性**不在体量（I-07 已分线）；因此 P0/P1 全部为低成本动作，不主张大工程 |
| 未来视角 | 「C2 一旦硬失败，会复刻 `.temp/` 门禁死锁」 | 采纳并前置：C2 明确 warn-only 起步；参照 `temp-workspace-governance-audit-20261127.md` 的死锁教训（门禁按年龄硬阻断导致无关提交被拦） |

**自审缺口（不掩盖）**：本轮未做的事——① 未逐条核算 25 个忽略目录的内容与可回收性；② 未审计 `.meta/toml` 根级目录归属方案（F-15 仍挂账）——2026-12-04 补查并裁决：归属按文件是否带 frontmatter 判定、不按根目录，桥目录已补全，镜像范围之外其余 16 个同类入库文件待处理；③ 未统计根层条目近 90 天的创建来源（会话/工具/人），故 I-01 的"IDE 产物各占槽位"是枚举事实，不是定量归因。

## 8. 需人裁决项（5 项）

1. **B1** `count_wikis.py`：删除 / 归档 / 保留加标记？
2. **B2** `research/` 两份报告：迁 `docs/` 还是删除？
3. **B3** `history-map-courseware/`（28 文件 / 5.3 MB）：入 `docs/knowledge/`、迁 `playground/`、还是保持原样并登记为技术债？
4. **B4** 模板改造是否当轮执行（涉及 Skill 引用同步）？
5. **B5** 宿主桥：收拢命名空间 还是 登记为根级区域？

## 附录 A：复跑命令

```powershell
$root='D:\spaces\SpecWeave'
# 1) 根层条目与分类
Get-ChildItem $root -Force
git -C $root ls-files | ForEach-Object { ($_ -split '/')[0] } | Group-Object | Sort-Object Count -Descending
git -C $root check-ignore -v -- <name>
# 2) 体积（跳过 .chaos 以免长时扫描）
Get-ChildItem $root -Force -Directory | Where-Object Name -ne '.chaos' | ForEach-Object {
  $s = Get-ChildItem $_.FullName -Recurse -Force -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum
  [pscustomobject]@{ Name=$_.Name; MB=[math]::Round($s.Sum/1MB,1); Files=$s.Count }
} | Sort-Object MB -Descending
# 3) 引用计数
git -C $root grep -F -- 'history-map-courseware'
git -C $root grep -F -- 'agent-frameworks-comparison'
git -C $root grep -F -- 'specweave-bridge-skeleton'   # 2026-12-04 归位后仅剩历史记录、溯源字段、本报告事实台账与说明性注释中的纯文本提及
git -C $root grep -F -- 'specweave-bridges'           # 归位后的命名空间引用
# 4) 模板漂移核验
git -C $root grep -F -- '.agents/docs/' -- templates/
```

## 关联

- 同类治理基线：[.temp/ 治理全面复盘](temp-workspace-governance-audit-20261127.md)（门禁死锁教训，C2 的前置参照）
- 历史挂账：[链接门禁与 frontmatter 硬化](link-gate-frontmatter-and-ci-hardening-20261111.md)（`history-map-courseware/` 首次登记为人裁决项）
- 区域路由：[AGENTS.md](https://github.com/xinetzone/SpecWeave/blob/main/AGENTS.md) 四区域表 / 启动协议步骤 2.1
- 文档边界：`AGENTS.md` 开发规范「文档边界」条（`.agents/docs/` 废止依据，B4 裁定来源）
- 模板门面：[workspace-triplet-scaffold](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/workspace-triplet-scaffold/SKILL.md)（B4 同步点）
