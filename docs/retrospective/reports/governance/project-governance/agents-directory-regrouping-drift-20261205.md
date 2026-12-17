---
id: "agents-directory-regrouping-drift-20261205"
title: ".agents 分组重组跨期复测与安全闭环：32 项漂移台账、8 项新发现与物理迁移前置契约"
created: 2026-12-05
scenario: cross-period-retrospective-and-safe-regrouping
methodology: seven-concepts R→I→F/A→V；cross-period-retro-drift
session: sc-20261205-agents-regroup
scope: project
source: "2026-12-04 同路径复盘 F-01–F-32 与 GROUPING.md；2026-12-05 Path.rglob / git ls-files / check-links.py / 代码与宿主桥接 grep 复测；本轮已批准的零物理移动安全闭环"
x-toml-ref: "../../../../../.meta/toml/docs/retrospective/reports/governance/project-governance/agents-directory-regrouping-drift-20261205.toml"
tags: [agents-directory, regrouping, drift-audit, information-architecture, path-contract, seven-concepts]
---

# .agents 分组重组跨期复测与安全闭环

> **本轮范围**：用户在「安全闭环 / 分批物理迁移 / 仅复盘报告」中选择**安全闭环**。不移动、不重命名、不删除任何既有 `.agents` 一级目录；补齐入口、全量二级映射、可复跑守卫与跨期台账。
>
> **基线**：[2026-12-04 全面复盘](agents-directory-regrouping-review-20261204.md)的 F-01–F-32、§10 执行更新与 [GROUPING.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/GROUPING.md)。
>
> **计数时刻**：下文“复测值”主要取于本轮新增文件之前；“闭环后当前值”取于生成器、测试与索引落盘之后。两者不可混用。

## 结论速览

| 问题 | 本轮结论 |
|---|---|
| 昨晚方案是否已完成物理重组 | **没有**。完成的是 G1–G5 逻辑注册、口径订正与 7 条断链修复；B5 物理重排仍未执行 |
| 哪些缺口已闭环 | GAP-2 根入口指针、GAP-3 脚本索引指针、GAP-4 生成器、GAP-6 目录树长期守卫 |
| 哪些仍未闭环 | GAP-1 的 3 条 sunlogin 历史断链；GAP-5 物理重排 |
| 物理迁移的真正新增风险 | 不只是 Markdown 链接：CI、hooks、Python 路径判断、Hermes/DHS 路由、工作区双信号识别、TOML 镜像均含路径契约 |
| 本轮交付 | 1 个生成器 + 6 项测试 + 1 份全量映射 + README/registry/GROUPING/根 AGENTS 定点更新 + 本报告及索引 |
| 质量门 | 32 项基线全部落态；8 项新发现均有证据；G2 三条洞察；V 门 6 条具体攻击，采纳 6 条；未执行 Git 提交 |

## §1 链路与口径

[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261205-agents-regroup | msg=已有 32 项台账，按跨期复测增强 R 阶段；用户批准安全闭环 | ctx={"chain":"R-I-F/A-V-C","scope":"zero-physical-move","report":"F-01-F-32"}

| 口径 | 定义 |
|---|---|
| 物理文件 | `Path('.agents').rglob('*')` 中 `is_file()`，含缓存、`.coverage` 等被忽略项 |
| Git 跟踪 | `git ls-files .agents` 行数；与物理文件数不可互换 |
| 技能目录 | `skills/` 的一级子目录；不递归统计历史或归档目录 |
| 脚本根级条目 | `scripts/` 的一级文件；本轮生成器加入后由 198 变为 199 |
| 脚本 Python 数 | `scripts/` 递归 `*.py`；包含 `tests/` 中测试文件，不是根级脚本数 |
| 精确链接 | Markdown 内联链接目标中显式出现 `.agents/<dir>/` 的条数，不含 toctree |
| 五态 | 已闭环 / 未闭环 / 反向漂移 / 未复测 / 已消解；每项唯一落态 |

## §2 F-01–F-32 跨期漂移表

> “未闭环”表示原结构事实仍存在，不等于所有事实都是缺陷；“稳定”的规模事实按原台账判据落为未闭环。F-16/F-17 的口径勘误不篡改原值，另见 §2.1。

| 编号 | 原判据 / 基线值 | 本轮复测值 | 漂移态 | 证据与处置 |
|---|---|---|---|---|
| F-01 | 物理 7759；md 1575；py 953 | 复测 7760 / 1576 / 953；闭环后 7765+ / 1577+ / 955 | 反向漂移 | 新增映射、生成器与测试造成增量；已分时刻记录，不视为异常膨胀 |
| F-02 | 27 个顶层目录；10 个根文件 | 27 个目录；复测 11 个、闭环后 12 个根文件 | 未闭环 | 新增 `GROUPING-INVENTORY.md`；目录数未变 |
| F-03 | skills 4647 + scripts 2639 = 7286，占 93.9% | 复测仍为 4647 / 2639；生成器与测试使 scripts +2 | 未闭环 | 体量主体未变，顶层移动仍不能解决内部 discoverability |
| F-04 | 239 技能目录 / 238 SKILL.md / 3 根文件 | 同值 | 已闭环 | 全量映射已覆盖 239 个目录；无一级 SKILL.md 的目录仍显式标出 |
| F-05 | scripts 19 子目录、198 根文件、686 py、根级 152 py | 复测同值；闭环后 199 根文件、688 py、根级 153 py | 反向漂移 | 新增生成器与测试；属于本轮已解释增量，不是未授权增长 |
| F-06 | lib 1008、tests 742、__pycache__ 290、mdi 232 | 同值；tests 因新测试增加 1 个文件 | 未闭环 | 大子目录仍在；本轮只建立一级映射，不拆运行时缓存 |
| F-07 | 18/27 顶层目录有 README，9 个没有 | 同值 | 未闭环 | 缺 README 的主要是 G4/G5 与编号章节目录；不要求缓存目录补 README |
| F-08 | 0 个顶层目录含 AGENTS.md | 0 | 未闭环 | 本轮不新增嵌套路由，避免改变“嵌套优先”语义 |
| F-09 | README 目录树声明 19，漏 8 个，失效 0 | 复测仍漏同样 8 个；闭环后 27/27，漏 0、失效 0 | 已闭环 | 已补 `.cache/.temp/cache/capability-registry/cmake/logs/reports/vendor-integration`；生成器守卫 |
| F-10 | 900 md 有 frontmatter，675 无；其中 635 在 skills | 复测 901 / 675，skills 无 frontmatter 仍 635 | 未闭环 | 新增报告与映射各有 frontmatter；技能镜像保真约束不支持一刀切补字段 |
| F-11 | 两对“入口文件 + 编号目录” | 仍存在 | 未闭环 | 已在 README 与 GROUPING 标明不是重复文件，不合并 |
| F-12 | registry 4 章、vendor 7 章；入口 40 / 31 行 | 同值 | 未闭环 | 结构稳定 |
| F-13 | Core/Tools 契约与 20 目录职责表 | 仍存在；职责表仍列 20 个内容目录 | 未闭环 | 已由 GROUPING 补全 27 目录；Core/Tools 文本未改 |
| F-14 | README 写 169，实测 239 | 当前 README 为 239 | 已闭环 | 昨晚提交 3aba29f44 已修；本轮未误改 |
| F-15 | 650+ 与实测 686；下界成立 | 昨晚已精确化为 686；当前因新增两 py 为 688 | 已闭环 | 当前声明统一为 688；686 保留为历史基线 |
| F-16 | 136 规则文件；rules 递归 137 md 含 README | 137 md；声明 136 不含 README | 已闭环 | 基线勘误有效；不是计数错误 |
| F-17 | 15 指令集；commands 16 md 含 README；7 角色为概念数 | 16 md / 12 角色 md；声明 15 与 7 均按原口径保留 | 已闭环 | 未把概念数与文件数混改 |
| F-18 | README 137 行；routing 138 行 | 复测 README 139、routing 138；闭环后 README 150 | 未闭环 | README 因补目录与索引增加；行数不是独立质量目标 |
| F-19 | 6061 md；scripts 2615、skills 1141、rules 449、templates 342、commands 278 | 复测 6083 md；2622 / 1141 / 449 / 342 / 278 | 未闭环 | 引用热度仍集中在 scripts/skills/rules；本轮未迁移路径 |
| F-20 | `.temp`、`brand` 字符串热度 0 | 仍为 0 | 未闭环 | 与物理迁移优先级低一致；无入站文本不等于无构建引用 |
| F-21 | 8 个未声明目录的引用热度：.cache11/logs9/vendor7/cache6/cmake4/reports2 | 本轮总热度 Top 与零项已复算；未逐项重列这 6 个小值 | 未复测 | 不影响主结论；下轮可用同一扫描器输出逐项 JSON |
| F-22 | 24767 相对链接，其中 1338 显式 `.agents/<dir>/` | 24778 / 1338 | 未闭环 | 路径引用规模未下降；本轮只新增少量链接，未做物理移动 |
| F-23 | 精确链接 scripts592、skills157、templates155、rules124、commands89、protocols69、checklists35、roles28 | 同值；workflows25、prompts16 进入后续位次 | 未闭环 | 物理迁移仍需按这些热点分批反查 |
| F-24 | 239 技能七族：97/46/30/21/18/17/10 | 同值 | 已闭环 | 生成器完整复现并展开到每一个目录；分类优先级有测试 |
| F-25 | 198 根文件前缀：check61、fix14、generate10、build7、spec7、verify6 | 复测同值；generate 因新生成器变为 11 | 已闭环 | 全量脚本一级条目已按 15 族展开；新增项可由 `--check` 发现 |
| F-26 | git 跟踪 5792；.agents 状态 7；触及提交 1572 | 复测跟踪 5795、提交 1576；状态仅 context-routing M | 未闭环 | 跟踪数与提交数随其他会话推进；context-routing 为他方 WIP，本轮未改 |
| F-27 | 最近 .agents 提交 2cb1cf5ba，2026-12-04 17:02 | 复测最近为 191019833，2026-12-04 23:58:48 +0000 | 已消解 | “最近提交”是时间戳事实，随新提交自然变化，不再作为当前问题 |
| F-28 | 物理 7759 与跟踪 5792 差 1967；忽略规则覆盖缓存 | 复测 7760 / 5795，差 1965；忽略规则仍存在 | 未闭环 | 差值随未跟踪/忽略文件和新跟踪文件变化，不能当作固定常数 |
| F-29 | .cache2、cache2、logs1、reports1、.temp0；cmake2、brand6 | 目录与文件数稳定 | 未闭环 | G5 已语义登记；本轮不移动、不清理用户缓存 |
| F-30 | check-links 扫描 1568 md、4871 内联、3896 本地引用；3 断链 + 4 目录警告（昨晚基线为 10） | 本轮复测 1568 md、4871 内联、3896 本地引用；3 断链 + 4 警告；闭环后待终验 | 未闭环 | 与 GAP-1 一致；未把警告或外部链接算作本地断链 |
| F-31 | 10 个断链来自 sunlogin 3 条与旧 reports 路径 7 条 | 当前只剩 sunlogin 3 条；7 条已修 | 已闭环 | 目标不存在的 3 条仍只登记，不猜造新路径 |
| F-32 | reports 四组 274/460/427/1017；旧 project-governance 路径与 AGENTS 归档链接失效 | governance 复测 461；四组仍在；两个旧路径均实证存在新位置 | 已闭环 | 根 AGENTS 归档链接已修；retrospective 输出目录改为 `reports/governance/project-governance/`；context-routing 的同类 WIP 未碰 |

### 2.1 计数守恒

- 基线 32 项均有唯一状态：**已闭环 10、未闭环 18、反向漂移 2、未复测 1、已消解 1**（合计 32，脚本逐行统计）。
- F-01、F-05 的计数变化由本轮新增文件直接解释；F-25 的全量索引能力已闭环，不再把 `generate-` 前缀数量的自然增长单列为反向漂移。
- F-27 按“旧最近提交状态已被后续提交替代”判为**已消解**。已闭环 10 项与已消解 1 项分列，不合并成“闭环 11 项”。
- 基线勘误：F-16/F-17 的原始“偏差”判定已被昨晚 §10.4 订正；本轮确认订正有效，不再次修改原报告正文。

## §3 I 阶段：三条洞察（G2）

### I-1 · 登记完成不等于结构完成，结构完成也不等于可移动

- **陈述**：G1–G5 与全量二级映射解决的是“找得到”，没有解决“物理路径可迁移”；后者的契约面远大于 Markdown 链接。
- **证据**：F-19/F-22/F-23；N-01–N-04；[ci-quality-gates.yml](https://github.com/xinetzone/SpecWeave/blob/main/.github/workflows/ci-quality-gates.yml) 第 22、42、62、76 行；[hermes/_constants.py](https://github.com/xinetzone/SpecWeave/blob/main/specweave-bridges/hermes/_constants.py) 第 28–57 行；[dsh/constants.js](https://github.com/xinetzone/SpecWeave/blob/main/specweave-bridges/dsh/lib/constants.js) 第 88–115 行。
- **反常识**：默认假设“只要批量改完 1338 条链接，再跑 check-links 就能搬目录”。实际 `check-links.py` 不解析所有 toctree，更不验证 Python 导入、CI working-directory、宿主路由表和工作区识别信号。
- **行动**：GAP-5 保持暂缓；任何物理批次必须先产出“路径消费方清单 + 兼容层 + 代码测试 + toctree 双解析”，不能以链接数作为唯一验收。

### I-2 · 手工元文档的主要风险已从“漏写”转为“缺少可执行守恒”

- **陈述**：19/27 的目录树和 169/239 的技能数说明，一次性人工补齐会再次漂移；只有从磁盘枚举并在测试中断言，登记层才可长期可信。
- **证据**：F-04/F-09/F-14/F-24/F-25；本轮生成器 `--check` 与 `test_repository_inventory_and_readme_are_current`。
- **反常识**：默认假设“索引越详细越有价值”。全量静态表若靠人工维护，条目越多，过期速度越快；生成器只保留机械可复现的归属，把语义说明留给能力注册中心。
- **行动**：新增一级技能/脚本条目后运行 `--write`；新增顶层目录时同步 README 与 GROUPING；后续可把 `--check` 接入 CI，但本次不擅自改变 CI 阻断面。

### I-3 · 同一报告族的数字必须绑定“时刻 + 分母 + 是否含本轮增量”

- **陈述**：686、687、688 三个数在本轮短暂出现，分别对应昨晚基线、只算生成器的中间误算、生成器与测试都计入的递归 Python 总数；若不标注，会形成新的口径漂移。
- **证据**：F-01/F-05/F-15/F-28；本轮实测 `scripts_py=688`、`root_py=153`、`root files=199`。
- **反常识**：默认假设“新增一个 py，所有总数只 +1”。测试文件也位于 `scripts/` 递归范围内，因此实际 +2；`git ls-files` 还受新文件是否暂存/提交影响。
- **行动**：当前声明统一写 688；历史报告保留 686；未来对比先固定提交或工作树时刻，再区分根级/递归、物理/跟踪、文件/概念数。

## §4 本轮新发现（N-01–N-08）

| # | 客观发现 | 影响 | 处置 |
|---|---|---|---|
| N-01 | CI 的 `PYTHONPATH`、syntax check、pytest、RACI 与多个脚本命令直接使用 `.agents/scripts` / `.agents/rules` | 移动 `scripts/` 或 `rules/` 会使 CI 在导入、收集或执行阶段失败 | 登记为 GAP-5 必改项；本轮不动 |
| N-02 | Hermes 与 DHS 保存具体 `.agents/rules|commands|protocols|skills` 路径；DHS 默认 `workspaceSkillsDir=".agents/skills"` | 只改仓内文档不会更新已安装桥接；宿主升级与兼容策略需独立版本化 | 物理迁移前增加双读/别名或桥接版本协商 |
| N-03 | Hermes 检测以 `.agents/roles` + `.agents/skills` 双信号识别 SpecWeave 工作区，测试也固化该行为 | 移动 `roles/` 可能让根工作区不再被识别，影响路由与工具派发 | 保留 `roles/` 稳定入口或先升级检测协议；不得只改常量 |
| N-04 | Python 代码含 `.agents/rules`、`.agents/protocols`、`.agents/capability-registry` 等默认路径；`lib/project.py` 的 `resolve_scripts_dir()` 返回固定 `scripts` | 移动目录后部分函数到运行时才报 FileNotFoundError | 物理批次需覆盖惰性导入与 CLI 真实执行，不能只做 py_compile |
| N-05 | `.pre-commit-config.yaml` 与 `.agents/scripts/hooks/pre-commit` 固定脚本入口 | 移动 `scripts/` 会同时影响本地提交与密钥检查 | 保留兼容包装或同步重装 hooks；禁止用 `--no-verify` 绕过 |
| N-06 | `commands/retrospective.md` 的项目治理报告目录仍是旧路径；根 AGENTS 历史归档链接也指向旧目录 | 新报告可能继续写错位置，读者无法从根入口到归档 | 两处已改为 `reports/governance/project-governance/` 及真实归档路径；`context-routing.md` 的同类他方 WIP 保持原样 |
| N-07 | 全量 `check-links.py --path .agents --check-frontmatter-paths` 另报 13 条存量 `source` 路径失效，分布于未修改的 checklists、rules 与 templates | 只看正文链接会漏掉 frontmatter 溯源断链；直接批量猜改可能把归档位置写错 | 本轮修改的 11 个登记/报告/根入口文件定点检查全部通过；13 条单独登记，未猜改 |
| N-08 | `check-links.py --baseline --check-frontmatter-paths` 在全仓模式报“基线损坏”：`docs/knowledge/best-practices/caffe-identity-layer-cow-separation.md` 不是 Git 跟踪源文件，随后以 1 退出 | CI 的基线比对在当前工作树无法完成；不能把该次退出解释为“无新增断链” | 未修改基线、未删除条目；保留为独立存量门禁债务，需核对该源文件是否已删除及基线更新流程 |

## §5 F/A：安全闭环设计与原子批次

### 第一性公理

1. `.agents` 的首要职能是让 Agent 用最少 token 找到当前该读的规范与可调用工具。
2. 路径是公共契约，不是普通文件夹标签；被代码、宿主、hooks、测试消费的路径优先级高于视觉整齐。
3. 可机械生成的清单不应手工维护；不能可靠推断的语义分类必须允许 `other`。
4. 每批变更必须可独立验证、可回滚，且不得卷入其他会话 WIP。

### 已执行批次

| 批次 | 单一职责 | 实际变更 | 验收 |
|---|---|---|---|
| S1 | 全量二级映射 | 新增 `generate-agents-grouping.py`、`test_agents_grouping.py`、`GROUPING-INVENTORY.md` | 6 项测试通过；239 技能目录与全部脚本一级条目唯一覆盖；重复运行输出稳定 |
| S2 | 入口与目录树 | 根 AGENTS 增 GROUPING/INVENTORY 行；README 补 8 目录并改 G1–G5 标记；scripts README 与 registry 登记生成器 | README 27/27；`readme_tree_diff=(set(), set())` |
| S3 | 缺口与口径 | GROUPING 关闭 GAP-2/3/4/6，细化 GAP-5，保留 GAP-1；当前 Python 数统一为 688 | 历史值与当前值分时刻保存 |
| S4 | 已实证旧路径 | 修根 AGENTS 归档链接与 retrospective 输出目录；不碰 context-routing 他方修改 | 定点 diff 审计 + 链接门禁 |

### 物理迁移的建议顺序（未执行）

1. **G5 运行时目录**：先确认没有 CI/脚本依赖，再处理缓存与报告；不得移动被工具固定写入的 `.agents/logs`。
2. **G4 静态资产**：`brand/cmake/config` 逐项查消费方，尤其 `scripts/config` 与 `.agents/config` 不是同一目录。
3. **G2/G1 规范目录**：先改代码默认值、桥接常量、TOML 镜像和文档链接，再移动；每批只处理一个语义族。
4. **G3 `scripts/skills`**：默认保留稳定入口。若必须物理分组，先提供兼容 shim、宿主双读和一个发布周期的弃用窗口。

## §6 V 阶段：四视角对抗审查

| # | 视角 | 具体攻击 | 采纳与修正 |
|---|---|---|---|
| V-01 | 魔鬼代言人 | “全量名称分族仍是索引幻觉，`other` 97 项能证明什么？” | 采纳。明确它只是一级枚举，不是能力语义分类；详情仍以 `capability-registry/02-skills.md` 为准，`other` 标为待人工归类 |
| V-02 | 魔鬼代言人 | “686→688 是否又在制造数字漂移？” | 采纳。报告显式列出 687 是中间误算，最终按递归 `*.py` 实测 688；历史基线不改写 |
| V-03 | 新人 | “新增目录后先改 README 还是先跑生成器？” | 采纳。生成器同时检查映射与目录树，报错列出漏列/失效项；`--write` 只更新映射，README 需人工补一行后复跑 |
| V-04 | 老板 | “不搬目录是否等于没有执行用户的‘分组重组’？” | 采纳并保留边界：用户明确选择安全闭环；本轮交付逻辑分组、全量映射和守卫，GAP-5 未宣称完成 |
| V-05 | 未来 | “生成器会不会像旧统计一样再次过期？” | 采纳。`--check` + 仓库契约测试已绑定当前树；未来若接入 CI 需单独评估阻断面，不在本轮偷偷加 CI 步骤 |
| V-06 | 完整性 | “只测 Markdown 链接能否证明物理迁移安全？” | 采纳。N-01–N-05 将代码、hooks、桥接、双信号与惰性导入列为独立验收面；本轮没有移动路径，因此这些风险仍是未来行动项 |

**V 门自检**：四视角覆盖、6 条具体意见、采纳 6 条；没有把“测试通过”扩大解释为“物理迁移已验证”。

## §7 行动项

| # | 行动 | Owner | 验收标准 | 当前状态 |
|---|---|---|---|---|
| ACT-1 | 确认 3 个 sunlogin 报告的真实位置，或批准标记历史失效 | 用户 | 每条有真实新路径，或明确“不再修复”；不得猜路径 | 待用户 |
| ACT-2 | 后续新增/删除一级技能或脚本条目后更新映射 | 治理执行者 | `python .agents/scripts/spec-planning/generate-agents-grouping.py --check` 退出 0 | 已建立机制 |
| ACT-3 | 若启动 B5，先做可执行路径消费清单与兼容设计 | 用户 + 治理执行者 | CI、hooks、桥接、Python、TOML、toctree 六类均有测试与回滚批 | 未启动 |
| ACT-4 | 评估将生成器 `--check` 接入 CI | 治理执行者 | 先取基线与耗时，再独立提交；不与物理迁移混合 | 待裁决 |
| ACT-5 | 为 `other` 97 个技能增加“语义主题”维度，而非继续堆名称正则 | 后续知识治理 | 从 frontmatter/登记分类生成第二视图，保留名称族作为稳定基线 | 待规划 |

## §8 最终验收记录（2026-12-05）

| 验证 | 结果 | 边界 |
|---|---|---|
| `pytest .agents/scripts/tests/governance/test_agents_grouping.py -q` | **6 passed** | 覆盖分类优先级、唯一枚举、运行时标记、幂等写入、漂移检出、README 目录树与本仓当前清单 |
| `generate-agents-grouping.py --check` | 退出 0 | 清单与当前一级条目一致，README 漏列/失效目录均为 0 |
| 11 个本轮修改文件的 `check-links.py --check-frontmatter-paths` | **685 个本地引用通过，frontmatter 全通过**；1 条散文化 source 按既有规则跳过 | 不含未修改文件的存量问题；外部链接未请求 |
| 报告 32 项台账机械统计 | 32 个唯一 F 编号；10 已闭环 / 18 未闭环 / 2 反向漂移 / 1 未复测 / 1 已消解 | 汇总与逐行状态一致 |
| 报告 N 编号覆盖 | N-01–N-08 共 8 项，无重复 | 新发现与基线事实分列 |
| 生成器重复代码检测 | PASS，未发现超过阈值的跨文件重复 | 既有全仓重复债未处理 |
| Python 诊断 | 0 | 仅针对生成器文件 |
| G1–G5 集合复跑 | 27 目录、并集 27、遗漏 0、重叠 0 | 逻辑分组，不是物理移动 |
| 全量 `.agents` 正文链接 | 存量 3 个 sunlogin 断链 + 4 个目录警告，与本轮基线一致 | GAP-1 待用户裁决；未修不存在目标 |
| 全量 `.agents` frontmatter | 另有 13 条存量 source 失效 | N-07；未猜改 |
| 全仓 `--baseline` | 基线损坏并退出 1 | N-08；不能宣称 CI 链接基线通过 |
| `generate-readme.py --check` | 全仓大量既有 README 缺失并退出 1 | 未运行 `--all`，避免无关批量写入 |
| Git 提交 | **未执行** | 用户未要求 commit；`context-routing.md` 原有的 task-reports 路径修改被保留，迁移仅追加路径前缀更新 |

[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261205-agents-regroup | msg=安全闭环交付，物理迁移与存量门禁债务显式保留 | ctx={"tests":"6 passed","changed_file_links":"685 passed","commits":0,"physical_moves":0}

## §9 物理迁移执行记录（2026-12-05，用户追加授权）

> 用户随后明确要求“执行物理迁移方案”，并选择**语义分层**目标树：`contract/`、`standards/`、`assets/`；`scripts/skills/config` 保留稳定入口。本节记录该追加阶段，不回写 §8 的安全闭环基线。

### 9.1 已执行映射

| 批次 | 映射 |
|---|---|
| B1 | `capabilities → contract/capabilities`、`capability-registry → contract/capability-registry`、`vendor-integration → contract/vendor-integration`、`brand → assets/brand`、`cmake → assets/cmake` |
| B2 | `roles/modules/prompts/teams/worlds/cases/systems → standards/<同名目录>` |
| B3 | `rules/protocols/commands/workflows/tools/checklists/templates → standards/<同名目录>` |
| 镜像 | `.meta/toml/.agents/<旧目录>` 同步迁至对应 `contract/`、`standards/` 路径；无镜像的文件未被凭空创建 |
| 保留 | `scripts/`、`skills/`、`config/`、G5 目录，以及根级 `capability-registry.md`、`VENDOR-INTEGRATION.md` 等入口文件 |

### 9.2 同步的运行契约

- CI 的 RACI 扫描改到 `standards/rules`、`standards/commands`；周提醒模板路径同步。
- Hermes 路由表更新；工作区兼容信号同时接受旧 `roles/` 与新 `standards/roles/`，30 项桥接测试通过。
- DHS 路由中的 rules/protocols 路径更新。
- `adversarial_addendum.py`、链接检查模板排除常量、spec loader 压力测试、prompt extraction 的角色/提示词路径同步。
- prompt extraction 的 `AGENTS_DIR` 父级回溯由 4 级修正为 5 级，实际指向仓库根 `.agents`；两个目标目录存在性已验证。
- 根 AGENTS、context-routing、ONBOARDING、README、GROUPING、职责表和能力注册表的链接同步。
- 对 docs 中可由旧目标证明新位置的 **543 条**入站链接做了相对路径重算；历史叙述与旧路径快照不改写。

### 9.3 迁移中的失误与纠正（如实保留）

1. 初版迁移器对“文件移动后所有出链都需重算”和“未移动文件只改入站目标”区分不足，部分 frontmatter 深度首次未更新；后以原始目标解析和实际存在性校验修复。
2. 纯字符串替换一度把 `apps/ai-agents/zhujian-wudao` 等嵌套工作区的 `.agents/roles` 误判为仓根路径；已恢复相关文件，并加入“前一字符不得为路径段”的限制与回归测试。
3. B3 遇到模板占位 URL（`{{...}}`、`<...>`）时中止，目录和镜像已移动、链接改写未完成；随后跳过占位符并完成重写。
4. 入站修复器曾因写入比较使用更新后文本而跳过落盘，修正比较基准后，132 条 Skill/根入口链接实际写入；最终全量 `.agents` 正文失败由 136 降至 15，再剔除另一会话的测试重组后为 3。
5. `audit_xref.py` 的“期望镜像路径”按统一规则计算，不适用于 archive 模板实际镜像仍在 `standards/templates/` 的特殊情况；以 `check-links.py` 的真实存在性结果为准，未强行移动镜像。

### 9.4 最终验证与未闭环

| 项 | 当前结果 |
|---|---|
| 分组生成器 + 桥接 + 七概念共享库 | **62 passed** |
| `generate-agents-grouping.py --check` | 通过；README 一级目录树与当前结构一致 |
| Python/JS 语法检查 | 通过 |
| 对抗审查资源与 prompt extraction 路径 | 均存在 |
| 根入口 + contract + standards + skills 等定点范围 | 仅剩 3 个已知 sunlogin 正文断链、14 个历史 source 失效 |
| 全量 `.agents` | 另有 `scripts/tests/references` 4 条受并行测试目录重组影响的链接，未代为修改 |
| RACI | 新路径可扫描；`token-optimize.md` 4 个既有 A 缺失仍失败，不属于路径迁移 |
| Git | **未提交、未推送、未暂存**；大量删除/新增是未暂存 rename 的表现，需后续按路径清单审查并提交 |
| 回滚材料 | 迁移前 patch/status、目录快照和临时迁移脚本位于 `.temp/experiments/20261205-agents-physical-regroup/`；`.temp` 会清理，不能作为长期证据 |

> **结论**：物理分组与主要运行时契约已落地，不能宣称全仓链接或全量测试全绿。后续若提交，应按“目录 rename / 链接与代码路径 / 元数据与报告”拆成独立原子提交，并先处理或明确豁免上述存量项。

### 9.5 sunlogin 三条断链修复（同日追加）

用户要求优先处理 GAP-1。通过 `git log --follow` 与 `e847bb11e` 的 rename 记录确认，两份报告均已从 `reports/competitive-analysis/` 归档到 `archives/runs/competitive-analysis/`，README 实体存在。修复如下：

| 来源文件 | 目标 |
|---|---|
| `standards/templates/subagent-output-quality-checklist.md` | `docs/retrospective/archives/runs/competitive-analysis/retrospective-sunlogin-bootbox-analysis-20260704/README.md` |
| `standards/templates/subagent-wiki-delivery-checklist.md` | 同目录 bootbox README |
| `standards/templates/subagent-wiki-delivery-checklist.md` | `docs/retrospective/archives/runs/competitive-analysis/retrospective-sunlogin-camera-su1-wiki-20260704/README.md` |

三条 URL 同时由旧的 `../../docs/...` 改为符合 `standards/templates/` 深度的 `../../../docs/...`。两个来源文件共 16 个本地引用复跑全部通过。`GROUPING.md` GAP-1 已标记闭环；其余 14 个历史 `source` 未在本轮修改。

## §10 关联资源

- [上一轮：2026-12-04 全面复盘与 B0–B4 更新](agents-directory-regrouping-review-20261204.md)
- [.agents/GROUPING.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/GROUPING.md)
- [.agents/GROUPING-INVENTORY.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/GROUPING-INVENTORY.md)
- [二级映射生成器](https://github.com/xinetzone/SpecWeave/blob/main/.agents/scripts/spec-planning/generate-agents-grouping.py)
- [生成器契约测试](https://github.com/xinetzone/SpecWeave/blob/main/.agents/scripts/tests/governance/test_agents_grouping.py)
- [规范分层治理](https://github.com/xinetzone/SpecWeave/blob/main/.agents/governance-layers.md)
