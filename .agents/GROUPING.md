---
id: "agents-grouping"
title: ".agents 分组注册（G1–G5 单轴）"
source: "AGENTS.md#核心规范入口 + .agents/README.md#规范分层治理 + agents-directory-regrouping-review-20261204（§5 分组重组方案）"
created: 2026-12-04
x-toml-ref: "../.meta/toml/.agents/GROUPING.toml"
---

# .agents 分组注册（G1–G5）

> **本文件是什么**：`.agents/` 27 个顶层目录的**逻辑分组注册层**，以及声明数字的口径真值表。
> **本文件不是什么**：不是物理目录结构。本层**不改变任何路径**；任何 `git mv` 均不在本文件授权范围内。
> **为什么先做逻辑层**：全仓 24767 条相对链接中 1338 条显式点名 `.agents/<dir>/`，且 2026-12-04 17:02 的「四组收敛」提交曾留下 10 个指向旧 `reports/` 路径的断链。改路径之前必须先有干净的引用基线。
> 详细论证见 [复盘与分组重组方案](../docs/retrospective/reports/governance/project-governance/agents-directory-regrouping-review-20261204.md)。

## 1. 单轴定义与判定顺序

**唯一划分轴 = 在智能体启动 / 执行链路中的角色**。顶层目录不再按体裁、组织形态、资产类型、运行时状态混切。

判定自上而下、**先命中者胜**，每个目录只归一组（27 个目录的归组已机械验证：并集 27、遗漏 0、重叠 0）。

| 组 | 角色 | 放入判据 | 现有文件示例 | 不放什么 |
|---|---|---|---|---|
| **G1 契约与路由** | 启动时必读，决定「读什么」 | 定义启动协议、路由表、能力索引、分层契约 | `context-routing.md`、`global-core-rules.md` | 具体规则正文、可执行脚本 |
| **G2 规范定义** | 被 G1 索引，定义「应该怎么做」 | 纯规范 / 模板 / 提示词，无独立可执行实现 | `rules/content-sensitivity-precheck.md` | 可直接 `python`/`ps1` 运行的文件 |
| **G3 能力供给** | 被 G1 索引，提供「可调用什么」 | 含可执行实现或 SKILL.md | `scripts/check-links.py`、`skills/ci-check-cmd/SKILL.md` | 规范正文、运行时缓存 |
| **G4 配置与静态资产** | 不参与路由，被引用 | 配置、二进制资源、构建片段 | `config/spec-loader.toml` | 供智能体「读取以决策」的内容 |
| **G5 运行时产物（不入库）** | 可再生成，不作信源 | 由工具生成、无人工维护价值 | `reports/sg-dashboard.html` | 人工撰写的任何 md |

**依赖方向**：G1 + G2 + G4 属 Core 侧（G4 为静态资产附加项），G3 属 Tools 侧，G5 不参与分层。仍遵守 `governance-layers.md` 的 **Tools → Core 单向依赖**。

## 2. 27 个顶层目录归组表

| 组 | 顶层目录 | 数量 |
|---|---|---|
| G1 契约与路由 | `capabilities/`、`capability-registry/`、`vendor-integration/` | 3 |
| G2 规范定义 | `roles/`、`rules/`、`protocols/`、`commands/`、`workflows/`、`tools/`、`modules/`、`systems/`、`worlds/`、`teams/`、`cases/`、`checklists/`、`templates/`、`prompts/` | 14 |
| G3 能力供给 | `skills/`、`scripts/` | 2 |
| G4 配置与静态资产 | `config/`、`brand/`、`cmake/` | 3 |
| G5 运行时产物 | `.cache/`、`cache/`、`logs/`、`reports/`、`.temp/` | 5 |
| **合计** | | **27** |

**根级散落文件**（不属于目录计数）：`ONBOARDING.md`、`capability-registry.md`、`capability-boundaries.md`、`governance-layers.md`、`subdirectory-responsibilities.md`、`global-core-rules.md`、`context-routing.md`、`VENDOR-INTEGRATION.md`、`README.md` 归 **G1**；`.stats-cache.json` 归 **G5**。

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

`scripts/` 的 198 个根级散落文件按前缀族分组（`check` 前缀族 61 = `check-` 59 + `check_` 2）、`fix-` 14、`generate-` 10、`build-` 7、`spec-` 7、`verify-` 6，其余前缀分散。全目录 `.py` 共 686 个，其中根级 152 个；子目录文件数前四位 `lib` 1008、`tests` 742、`__pycache__` 290（G5）、`mdi` 232。

> 二级索引只做**注册**，不改任何文件名与路径。新增文件按 §1 判据归组即可。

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
| GAP-1 | 3 条断链目标 `retrospective-sunlogin-*` 在新四组结构中查无对应文件，按「目标不真实存在则不改写」只登记 | 确认这些报告是已归档、已删除还是改名 | 用户（daoyi） | 给出真实新路径；或标注「历史链接已失效」 |
| GAP-2 | 根 `AGENTS.md` 未加 `GROUPING.md` 指针（该文件有他方在途修改） | 他方 WIP 提交或清理 | 用户 / 治理执行者 | 在「核心规范入口」表补一行 |
| GAP-3 | `.agents/scripts/README.md` 未加二级索引指针（同为他方 WIP） | 同 GAP-2 | 用户 / 治理执行者 | 补一行指向本文 §4 |
| GAP-4 | 二级索引尚未提取为独立生成脚本（本轮以内嵌复跑命令替代） | 他方 WIP 清理、`.agents/scripts/` 门禁面收敛 | 治理执行者 | 提取为 `generate-agents-grouping.py`，先查 `lib/README.md` 再跑 `check-duplication.py` |
| GAP-5 | B5 顶层物理分组重排 | B0–B4 全绿 **且** 用户单独授权 | 用户（daoyi） | 每批：引用反查 → 路径改写 → 内联 + toctree 双解析 → 门禁 → 原子提交 |

## 7. 复跑命令（机械核对本文所有计数）

```bash
cd <仓库根> && python - <<'PY'
from pathlib import Path
from collections import Counter
import re, subprocess
ag = Path('.agents')
files = [p for p in ag.rglob('*') if p.is_file()]
mds  = [p for p in files if p.suffix.lower() == '.md']
dirs = sorted(d.name for d in ag.iterdir() if d.is_dir())
print('physical_files', len(files), 'md', len(mds), 'top_dirs', len(dirs))
print('tracked', len(subprocess.run(['git','ls-files','.agents'],
      capture_output=True,text=True).stdout.splitlines()))

G1={'capabilities','capability-registry','vendor-integration'}
G2={'roles','rules','protocols','commands','workflows','tools','modules',
    'systems','worlds','teams','cases','checklists','templates','prompts'}
G3={'skills','scripts'}; G4={'config','brand','cmake'}
G5={'.cache','.temp','cache','logs','reports'}
groups=[G1,G2,G3,G4,G5]
print('group_sizes', [len(g) for g in groups],
      'union', len(set().union(*groups)), 'overlaps',
      sum(len(a&b) for i,a in enumerate(groups) for b in groups[i+1:]))

# F-24 同一分类规则：if/elif 先命中者胜，勿改顺序
names=[d.name for d in (ag/'skills').iterdir() if d.is_dir()]
fam=Counter()
for n in names:
    if n.endswith('-cmd'): k='cmd'
    elif n.endswith('-design'): k='design'
    elif n.startswith('local-'): k='local'
    elif re.search(r'(check|stale|scoped|shared|user-level|skill-|atomiz|declared|version-floor|readonly|windows-|bundled|native|registered|ci-|retro|cross-period|knowledge-|artifact-|chat-session|generation-|task-execution|zero-intrusion|workspace-)',n): k='governance'
    elif re.search(r'(ali|douyin|byted|wechat|weixin|zhihu|tmeet|trae|vercel|workrally|home-assistant|redis|electron|shadcn|gsap)',n): k='vendor'
    elif re.search(r'(docx|pptx|xlsx|pdf|doc-|report|xmind|okf|wiki|blog|course|podcast|slides)',n): k='doc'
    else: k='other'
    fam[k]+=1
print('skill_families', dict(fam), 'total', sum(fam.values()))

loose=[f.name for f in (ag/'scripts').iterdir() if f.is_file()]
print('loose_scripts', len(loose),
      'check_dash', sum(1 for x in loose if x.startswith('check-')),
      'check_under', sum(1 for x in loose if x.startswith('check_')))
PY

# 断链基线（权威门禁口径，勿用自建正则替代）
cd <仓库根> && python .agents/scripts/check-links.py --path .agents
```

> **口径提醒**：自建朴素正则会把模板占位符（`{{相对路径}}`、`url`）与指向 vendor/playground 的路径算成断链（实测 103 条），项目门禁 `check-links.py` 的权威口径为 10 条。**验收一律以门禁口径为准**。

## 8. 关联

- [.agents 目录说明](README.md)
- [规范分层治理](governance-layers.md)
- [各子目录职责说明](subdirectory-responsibilities.md)
- [上下文路由表](context-routing.md)
- [复盘与分组重组方案](../docs/retrospective/reports/governance/project-governance/agents-directory-regrouping-review-20261204.md)
