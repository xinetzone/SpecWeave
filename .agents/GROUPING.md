---
id: "agents-grouping"
title: ".agents 分组注册（G1–G5 单轴）"
source: "../AGENTS.md#核心规范入口;README.md#规范分层治理;../docs/retrospective/reports/governance/project-governance/agents-directory-regrouping-review-20261204.md#5-分组重组方案"
created: 2026-12-04
updated: 2026-12-05
x-toml-ref: "../.meta/toml/.agents/GROUPING.toml"
---

# .agents 分组注册（G1–G5）

> **本文件是什么**：G1–G5 的**分组注册层**、迁移前后路径映射，以及声明数字的口径真值表。
> **物理状态（2026-12-05）**：B1–B3 已执行。`capabilities/`、`capability-registry/`、`vendor-integration/` 已迁入 `contract/`；14 个 G2 目录已迁入 `standards/`；`brand/`、`cmake/` 已迁入 `assets/`。`scripts/`、`skills/`、`config/` 与 G5 目录保留原入口。下文 §2 的“27 个顶层目录”是**迁移前基线**；当前一级目录以 README 目录树和 `iterdir()` 实测为准。
> **为什么先做逻辑层**：全仓 24767 条相对链接中 1338 条显式点名 `.agents/<dir>/`，且 2026-12-04 17:02 的「四组收敛」提交曾留下 10 个指向旧 `reports/` 路径的断链。改路径之前必须先有干净的引用基线。
> 详细论证见 [复盘与分组重组方案](../docs/retrospective/reports/governance/project-governance/agents-directory-regrouping-review-20261204.md)。

## 1. 单轴定义与判定顺序

**唯一划分轴 = 在智能体启动 / 执行链路中的角色**。顶层目录不再按体裁、组织形态、资产类型、运行时状态混切。

判定自上而下、**先命中者胜**，每个目录只归一组（27 个目录的归组已机械验证：并集 27、遗漏 0、重叠 0）。

| 组 | 角色 | 放入判据 | 现有文件示例 | 不放什么 |
|---|---|---|---|---|
| **G1 契约与路由** | 启动时必读，决定「读什么」 | 定义启动协议、路由表、能力索引、分层契约 | `context-routing.md`、`global-core-rules.md` | 具体规则正文、可执行脚本 |
| **G2 规范定义** | 被 G1 索引，定义「应该怎么做」 | 纯规范 / 模板 / 提示词，无独立可执行实现 | `rules/content-sensitivity-precheck.md` | 可直接 `python`/`ps1` 运行的文件 |
| **G3 能力供给** | 被 G1 索引，提供「可调用什么」 | 含可执行实现或 SKILL.md | `scripts/docs-metadata/check-links.py`、`skills/ci-check-cmd/SKILL.md` | 规范正文、运行时缓存 |
| **G4 配置与静态资产** | 不参与路由，被引用 | 配置、二进制资源、构建片段 | `config/spec-loader.toml` | 供智能体「读取以决策」的内容 |
| **G5 运行时产物（不入库）** | 可再生成，不作信源 | 由工具生成、无人工维护价值 | `reports/sg-dashboard.html` | 人工撰写的任何 md |

**依赖方向**：G1 + G2 + G4 属 Core 侧（G4 为静态资产附加项），G3 属 Tools 侧，G5 不参与分层。仍遵守 `governance-layers.md` 的 **Tools → Core 单向依赖**。

## 2. 目录归组与物理路径映射

| 组 | 迁移前目录（逻辑归属） | 当前物理路径 |
|---|---|---|
| G1 契约与路由 | `capabilities/`、`capability-registry/`、`vendor-integration/` | `contract/capabilities/`、`contract/capability-registry/`、`contract/vendor-integration/` |
| G2 规范定义 | `roles/`、`rules/`、`protocols/`、`commands/`、`workflows/`、`tools/`、`modules/`、`systems/`、`worlds/`、`teams/`、`cases/`、`checklists/`、`templates/`、`prompts/` | 全部位于 `standards/<同名目录>/` |
| G3 能力供给 | `skills/`、`scripts/` | 保持 `.agents/skills/`、`.agents/scripts/` |
| G4 配置与静态资产 | `config/`、`brand/`、`cmake/` | `config/` 保持不变；`assets/brand/`、`assets/cmake/` |
| G5 运行时产物 | `.cache/`、`cache/`、`logs/`、`reports/`、`.temp/` | 保持原入口，不参与路由 |

**兼容性约束**：旧路径不设全量符号链接。代码、CI 与宿主桥接必须使用当前路径；生成独立工作区的脚手架仍可生成旧版 `.agents/roles` 等布局，不得把本仓的 `standards/` 结构强加给新项目。

**根级散落文件**（不属于目录计数）：`ONBOARDING.md`、`capability-registry.md`、`capability-boundaries.md`、`governance-layers.md`、`GROUPING.md`、`GROUPING-INVENTORY.md`、`subdirectory-responsibilities.md`、`global-core-rules.md`、`context-routing.md`、`VENDOR-INTEGRATION.md`、`README.md` 归 **G1**；`.stats-cache.json` 归 **G5**。

**两组同名对的处理**：`capability-registry.md` ↔ `capability-registry/`、`VENDOR-INTEGRATION.md` ↔ `vendor-integration/` 不是重复文件，而是「入口文件 + 编号章节目录」的原子化产物（章节目录分别为 01–04 与 01–07）。二者同归 **G1**，**不合并**。

## 3. G5 排除清单与统计双口径

G5 语义范围：`.cache/`、`cache/`、`logs/`、`reports/`、`.temp/`，以及各级 `__pycache__/`、`.pytest_cache/`、`.coverage`、`.stats-cache.json`。这些目录**可再生成、不作文档信源**（根 `AGENTS.md` 对非版本控制工作区的硬约束）。

现有 `.gitignore` 已覆盖 `__pycache__/`（第 20 行）、`.agents/.stats-cache.json`（第 36 行）、`.coverage`（第 153 行）。本层只做语义登记，**不移动目录、不修改 `.gitignore`**。

> **统计口径必须显式声明**：`Path.rglob('*')` 计物理文件 7759（含被忽略项），`git ls-files .agents` 计跟踪项 5792，差值 1967 全部来自被忽略产物。**这些数字是 2026-12-04 复盘基线（本文件落盘前）的实测值**：本文件自身会使物理文件与差值各 +1，引用时须标明基线时刻。两个数字**不可互换**；引用本层数字时须注明是哪一口径。

## 4. 二级分组索引（G3 内部，零路径变更）

`skills/` 的 239 个一级子目录按名称族分组（**分类规则见 §7 复跑命令，先命中者胜**）：

| 族 | 计数 | 代表目录 |
|---|---|---|
| 其他（设计 / 创作 / 媒体 / 杂项） | 97 | `html-deck`、`solo-design`、`algorithmic-art` |
| 治理 / 自检类 | 46 | `artifact-consistency-audit`、`ci-gate-effectiveness-audit` |
| `*-cmd` 自研命令门面 | 30 | `atomic-commit-cmd`、`ci-check-cmd` |
| 文档 / 内容体裁 | 21 | `docx`、`pptx`、`blog-article-to-okf-wiki` |
| `*-design` 设计库 | 18 | `google-design`、`vibecamp-design` |
| 第三方平台 / 框架 | 17 | `alipay-aipay`、`byted-mediakit-shared` |
| `local-*` 本机能力 | 10 | `local-asr`、`local-tts` |
| **合计** | **239** | 与 `SKILL.md` 实测 238 相差 1 个无 SKILL.md 的目录 |

`scripts/` 在 2026-12-05 复测时有 198 个根级散落文件（本分组生成器加入后为 199 个）、19 个一级子目录；基线前缀族为 `check` 61 = `check-` 59 + `check_` 2、`fix-` 14、`generate-` 10、`build-` 7、`spec-` 7、`verify-` 6。全目录 `.py` 基线为 686 个；新增本生成器与其契约测试后为 688 个，其中根级 153 个；子目录文件数前四位 `lib` 1008、`tests` 742、`__pycache__` 290（G5）、`mdi` 232。

**全量逐条映射见 [GROUPING-INVENTORY.md](GROUPING-INVENTORY.md)**，由 [`generate-agents-grouping.py`](scripts/spec-planning/generate-agents-grouping.py) 生成。它覆盖 239 个技能一级目录和全部脚本一级条目，每项恰好出现一次；`other` 只表示名称规则无法可靠归类。

```bash
python .agents/scripts/spec-planning/generate-agents-grouping.py --check   # 漂移时退出 1
python .agents/scripts/spec-planning/generate-agents-grouping.py --write   # 只更新映射文件
```

> 二级索引只做**注册**，不改任何文件名与路径。新增、删除或重命名一级条目后运行 `--write`；不要手工编辑生成文件。

## 5. 口径真值表（2026-12-04 订正版）

> **判据先于计数**：比对声明数字前，必须先统一三件事——① 分母是否含 `README.md`；② 声明的是**概念数**还是**文件数**；③ 声明是**下界**还是**精确值**。否则机械比对会把正确声明误判为漂移。

| 声明位置 | 原声明 | 实测 | 口径 | 订正结论 |
|---|---|---|---|---|
| `.agents/README.md`（目录树、关系段） | 169 个技能目录 | 239 个子目录 / 238 个 SKILL.md | 目录计数 | **真偏差** → 239 |
| `.agents/README.md`（关系段） | AGENTS.md 约 100 行 | 177 行 | 行数 | **真偏差** → 177 行 |
| `.agents/README.md`、`subdirectory-responsibilities.md` | 650+ Python 脚本 | 686 个 `.py` | 下界表述 | **非错误**（686 ≥ 650）；可精确化为 686 |
| `subdirectory-responsibilities.md` | 136 个规则文件 | `rules/` 递归 137 个 md | 137 含 `README.md` | **原判定误判**，136 正确，不改 |
| `subdirectory-responsibilities.md` | 15 个指令集 | `commands/` 16 个 md | 16 含 `README.md` | **原判定误判**，15 正确，不改 |
| 根 `AGENTS.md` | 7 个角色定义 | `roles/` 递归 12 个 md | 概念数 ≠ 文件数 | **原判定误判**，不改 |

> 前版复盘报告 §2 F-16/F-17 与 §6 B2 曾把后四项中的三项列为「声明数字偏差」，本表为**订正记录**；保留原文以存真，订正见该报告「执行更新」章节。

## 6. 缺口台账

| # | 缺口 | 解除条件 | 解除人 | 最小动作 |
|---|---|---|---|---|
| ~~GAP-1~~ **已闭环 2026-12-05** | 3 条 sunlogin 链接已由 Git 历史 `e847bb11e` 证实迁入 `docs/retrospective/archives/runs/competitive-analysis/`，并按 `standards/templates/` 新深度改为 `../../../docs/...` | — | — | 两个模板文件的 16 个本地引用全部通过；bootbox 1 处、camera 1 处、wiki 中 bootbox 1 处 |
| ~~GAP-2~~ **已闭环 2026-12-05** | 根 `AGENTS.md` 已增加 GROUPING + INVENTORY 入口 | — | — | 核心规范入口表可直达；不改动其他在途内容 |
| ~~GAP-3~~ **已闭环 2026-12-05** | `.agents/scripts/README.md` 已指向 `GROUPING-INVENTORY.md` | — | — | 链接与 `--check` 同时验收 |
| ~~GAP-4~~ **已闭环 2026-12-05** | 二级索引已提取为 `generate-agents-grouping.py`，含 6 项契约测试 | — | — | `--check` 幂等；漂移时退出 1；只写映射文件 |
| ~~GAP-5~~ **物理迁移已执行 2026-12-05** | B1–B3 已落地：G1→`contract/`、G2→`standards/`、G4 静态资产→`assets/`；`scripts/skills/config` 保留稳定入口 | 后续提交前仍需按 rename、路径契约、元数据分批审查；存量断链与 RACI 内容债务单独处理 | 治理执行者 | 不设置全量旧路径符号链接；代码/CI/桥接使用新路径，独立子工作区与脚手架保留旧布局兼容 |
| ~~GAP-6~~ **已闭环 2026-12-05** | README 目录树已补全 27 个真实目录；生成器 `--check` 与仓库契约测试同时校验漏列、失效声明及映射漂移 | — | — | 新增/删除一级目录后须更新 README 并复跑 `--write` |

## 7. 复跑命令（机械核对本文所有计数）

```bash
cd <仓库根> && python - <<'PY'
from pathlib import Path
from collections import Counter
import subprocess
ag = Path('.agents')
files = [p for p in ag.rglob('*') if p.is_file()]
mds  = [p for p in files if p.suffix.lower() == '.md']
dirs = sorted(d.name for d in ag.iterdir() if d.is_dir())
print('physical_files', len(files), 'md', len(mds), 'top_dirs', len(dirs))
print('tracked', len(subprocess.run(['git','ls-files','.agents'],
      capture_output=True,text=True).stdout.splitlines()))

G1={'contract'}; G2={'standards'}
G3={'skills','scripts'}; G4={'config','assets'}
G5={'.cache','.temp','cache','logs','reports'}
groups=[G1,G2,G3,G4,G5]
print('top_group_sizes', [len(g) for g in groups],
      'union', len(set().union(*groups)), 'overlaps',
      sum(len(a&b) for i,a in enumerate(groups) for b in groups[i+1:]))
assert set().union(*groups) == set(dirs), (set(dirs)-set().union(*groups))
print('standards_children', sorted(p.name for p in (ag/'standards').iterdir() if p.is_dir()))
print('contract_children', sorted(p.name for p in (ag/'contract').iterdir() if p.is_dir()))

# scripts 根级前缀计数：
loose=[f.name for f in (ag/'scripts').iterdir() if f.is_file()]
print('loose_scripts', len(loose),
      'check_dash', sum(1 for x in loose if x.startswith('check-')),
      'check_under', sum(1 for x in loose if x.startswith('check_')))
PY

# 一级条目分类的唯一可执行实现（含 README 目录树守卫）
python .agents/scripts/spec-planning/generate-agents-grouping.py --check

# 正文链接基线（frontmatter 另加 --check-frontmatter-paths；
# 存量问题以 config/link-baseline.json 与 --baseline 输出为准）
python .agents/scripts/docs-metadata/check-links.py --path .agents
```

> **口径提醒**：自建朴素正则会把模板占位符（`{{相对路径}}`、`url`）与指向 vendor/playground 的路径算成断链（实测 103 条），项目门禁 `check-links.py` 的权威口径为 10 条。**验收一律以门禁口径为准**。

## 8. 关联

- [.agents 目录说明](README.md)
- [规范分层治理](governance-layers.md)
- [各子目录职责说明](subdirectory-responsibilities.md)
- [上下文路由表](context-routing.md)
- [复盘与分组重组方案](../docs/retrospective/reports/governance/project-governance/agents-directory-regrouping-review-20261204.md)
