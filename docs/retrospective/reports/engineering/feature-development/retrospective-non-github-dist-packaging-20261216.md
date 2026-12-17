---
id: "retrospective-non-github-dist-packaging-20261216"
title: "SpecWeave 非 GitHub 开箱分发包与自动发布 — 复盘报告"
date: 2026-12-16
type: "task-retrospective"
status: "completed"
source: "sc-20261216-non-github-dist-retro（R→I→K→P→M 固定链路）"
tags: ["distribution", "packaging", "release", "non-github", "starter", "prompt-pack"]
commit: "3f0de917a"
---

# SpecWeave 非 GitHub 开箱分发包与自动发布 — 复盘报告

## 执行摘要

本次实践将体量 356.31 MB（20,034 个已跟踪文件、23 个 SSH 子模块、95+ MB 二进制文件）的 SpecWeave 研发仓，重构为面向不会使用 Git/GitHub 人群的两档免安装开箱分发体系：`starter`（桌面 AI 工具标准包，332 文件，ZIP 0.96 MB）与 `prompt-pack`（网页聊天框零门槛提示词合集，7 文件，ZIP 45.6 KB）。

全链路交付涵盖声明式档位配置、纯标准库确定性构建与解压验真脚本、20 项单元测试、GitHub Actions 自动打 tag 发布工作流、首页入口与协议 URL 统一，并通过共享分支与子模块先推门禁完成 `origin`（GitCode）与 `upstream`（GitHub）双远端同步，线上公开 Release `dist-v2026.12.16` 三个产物回读通过。

**同族关键计数口径**（与 K 技能、M 模式逐词一致）：
- 事实条数：**24 条**（`F-001` 至 `F-024`，0 因果词）
- 核心洞察：**4 条**（`I-1` 至 `I-4`，完整四元组）
- 沉淀反模式：**5 条**；模式检验标准：**6 项**；跨领域迁移示例：**2 个**
- 单元测试：**20 项**（`test_build_dist_package.py` 全通过）；工作流引用门禁：**15/15 通过**
- 本地原子提交：**3 笔**（`d19b1acd6`、`7421dd949`、`3f0de917a`）；分发 tag：**1 个**（`dist-v2026.12.16`）；线上 Release 产物：**3 个**

---

## 1. R 阶段：事实还原与编号台账（24 条，G1 通过）

### 1.1 时间线

| 阶段 | 核心动作 | 实测结果 |
|---|---|---|
| 需求与基线测绘 | `git ls-files` 全仓体量与后缀统计、`seven-concepts-cmd` R→F→V→I 方案设计 | 确认 356.31 MB 分布与 23 子模块/103 Git 脚本事实，用户选定两类宿主 + `starter`/`prompt-pack` 两档 |
| 构建器与配置落地 | 新增 `dist-profiles.toml`、`build-dist-package.py`、18 项单测与 11 域登记 | 修复人类输出分支 `print_summary` 关键字参数不匹配，实产 0.96 MB + 0.04 MB ZIP |
| 落点协议评估 | 按 `seven-concepts-cmd` 对标 `.temp/exports/` 与 `.chaos/libs/` / `.chaos/out/` | 否决 `.chaos/libs/`，保持默认 `.temp/exports/` + 个人可选 `--out-dir .chaos/out/...` |
| 发布与盲测闭环 | 新增 `dist-release.yml`、更新 `README.md` 与 `prompt-bootstrap.md` 5 处 URL、仓外中文路径盲测 | 41/41 pytest 通过，仓外无 `.git` 中文路径解压与校验全通过 |
| 衍生文档同源化 | 为导出目录补 `README.md` 后集成 `write_out_dir_readme()` 至构建器 | 单元测试增至 20/20，输出目录 `README.md` 自动生成并 0 断链 |
| 共享分支推送与 Release | 执行 `merge_gate.py` 与子模块 `ls-remote` 预检 → 授权先推子模块再双推 → 推 tag `dist-v2026.12.16` | 三端 `0 0`，Actions Run `#49689914682` 2/2 success，Release 3 资产上线 |

### 1.2 编号事实台账（F-001 至 F-024）

| 编号 | 客观事实 | 来源 |
|---|---|---|
| `F-001` | 2026-12-16 实测 `git ls-files` 返回 20,034 个已跟踪文件，合计 356.31 MB。 | 会话仓库统计 |
| `F-002` | 已跟踪目录体量前四项为 `.agents/`（5,909 文件，173.86 MB）、`docs/`（5,208 文件，110.55 MB）、`apps/`（2,196 文件，30.77 MB）、`.trae/`（2,968 文件，28.20 MB）。 | 会话仓库统计 |
| `F-003` | `.agents/skills/` 含 273 个技能目录（4,558 文件，161.59 MB）；其中 11 个目录含二进制/归档后缀（`local-txt2img` 75.60 MB、`local-img2img` 11.48 MB 等），剔除该 11 个目录后剩余技能为 50.35 MB。 | 会话仓库统计 |
| `F-004` | 已跟踪文件按后缀计含 `.exe` 68.28 MB、`.mp4` 52.78 MB、`.png` 20.31 MB、`.dll` 18.14 MB、`.ttf` 10.76 MB、`.whl` 9.31 MB。 | 会话仓库统计 |
| `F-005` | 仅取根核心文件与 `.agents/standards/`、`.agents/contract/` 及 `.agents/` 根文件，共 451 文件、2.71 MB。 | 会话仓库统计 |
| `F-006` | `.gitmodules` 登记 23 个子模块，全部使用 `git@github.com:...` SSH URL。 | `.gitmodules` |
| `F-007` | `.agents/scripts/` 中有 103 个 `.py` 文件同时包含 `git` 与 `subprocess` 或 `.git` 字符串。 | 会话静态扫描 |
| `F-008` | `AGENTS.md` 列出 `.temp/`、`.chaos/`、`playground/`、`external/`、`.tools/` 5 个本地忽略工作区。 | `AGENTS.md` |
| `F-009` | 修订前 `prompt-bootstrap.md` 中存在 5 处 `https://github.com/SpecWeave/SpecWeave` 引用（第 162、230、278、301、307 行），与 `AGENTS.md` 中的 `https://github.com/xinetzone/SpecWeave` 不一致。 | `commit 7421dd949` |
| `F-010` | 用户确认目标人群为 C（桌面 AI 工具 + 网页聊天框两类全覆盖），首期交付 `starter` 与 `prompt-pack` 两档，默认输出到 `.temp/exports/`。 | 用户第 2 轮输入 |
| `F-011` | 新增声明式配置文件 [dist-profiles.toml](https://github.com/xinetzone/SpecWeave/blob/main/.agents/config/dist-profiles.toml)，声明 18 个违禁后缀、15 个违禁前缀、6 个敏感文件名、2 MB 单文件上限及 18 个纯文本精选技能。 | `commit d19b1acd6` |
| `F-012` | 新增构建器 [build-dist-package.py](https://github.com/xinetzone/SpecWeave/blob/main/.agents/scripts/external-integration/build-dist-package.py)（纯标准库，源限定 `git ls-files`），动态生成离线版 `AGENTS.md`、`CLAUDE.md`、`00-点我开始使用.md`、`.agents/context-routing.md`、`.agents/skills/README.md`、`MANIFEST.json`、`SHA256SUMS.txt` 并执行解压验真。 | `commit d19b1acd6` |
| `F-013` | 首次以默认人类可读模式运行 `build-dist-package.py` 时，传入 `print_summary(passed=...)` 与 `lib/cli.py` 签名 `print_summary(pass_count, warn_count, error_count)` 不匹配抛出 `TypeError`；随后修正调用并补入 `test_cli_human_output_succeeds_without_json_flag` 用例。 | 会话实跑日志 |
| `F-014` | 同步登记 `_domains.json`（`external-integration` 4→5，总数 187→188）与 `09-misc-domains.md`，`test_virtual_grouping_contract.py` 8/8 通过。 | `commit d19b1acd6` |
| `F-015` | 实测出包体量：`specweave-starter-v2026.12.16.zip` 为 332 文件、原始 1.99 MB / ZIP 0.96 MB（1,009,934 B）；`specweave-prompt-pack-v2026.12.16.zip` 为 7 文件、原始 0.10 MB / ZIP 0.04 MB（46,715 B）。 | 实跑与 Release 实测 |
| `F-016` | 对 `.chaos/libs/` 落点评估核查显示：`.chaos/libs/` 现存 9 个目录全部为外部开源框架克隆，且 `chaos-sandbox.md` 约束受跟踪代码禁止新增 `.chaos` 引用。 | `chaos-sandbox.md` 与盘面核查 |
| `F-017` | 新增工作流 [dist-release.yml](https://github.com/xinetzone/SpecWeave/blob/main/.github/workflows/dist-release.yml)，更新 `README.md`「方式零」及 `prompt-bootstrap.md` 5 处 URL；`test_workflow_refs.py` 15/15 通过。 | `commit 7421dd949` |
| `F-018` | 仓库外无 `.git` 中文路径盲测（`我的 AI 工作区（免GitHub测试）`）校验 `SHA256SUMS.txt` 全匹配，`starter` 保留 3 个启动协议锚点且不含 `SpecWeave/SpecWeave`，`prompt-pack` 无 `.agents/` 目录且 5 份 `.md` 均可读。 | 会话盲测输出 |
| `F-019` | 为导出目录补 `README.md` 后，在 `build-dist-package.py` 集成 `write_out_dir_readme()` 自动生成并校验 0 断链，单元测试扩充至 20/20 通过。 | `commit 3f0de917a` |
| `F-020` | 3 笔本地提交（`d19b1acd6`、`7421dd949`、`3f0de917a`）期间工作区存在并发会话在途改动（7–8 个文件 + `projects/awesome-okf-xs`），采用逐文件 `-- <paths>` 路径级提交并在提交前后做 SHA256 守恒校验全通过。 | 会话提交日志 |
| `F-021` | 推送前运行 `merge_gate.py` 发现双远端分歧度不同：`origin`（GitCode）`ahead 13 / behind 0`，`upstream`（GitHub）`ahead 80 / behind 0`，且均含 `projects/awesome-okf-xs` gitlink 变更（目标 `fbd82b72f`）。 | `merge_gate.py` 预检 |
| `F-022` | 核查 `projects/awesome-okf-xs` 远端 `ls-remote` 显示 `origin/main` 停在 `3ee4da81f`，本地 `fbd82b72f` 尚未推送。 | 子模块预检 |
| `F-023` | 取得用户授权后按「先子模块、后 `origin`、再 `upstream`」顺序推送，复验三处远端 `ls-remote` 均为 `0 0`（子模块 `fbd82b72f`，父仓双远端 `3f0de917a`）。 | `git ls-remote` 实测 |
| `F-024` | 创建并双端推送 annotated tag `dist-v2026.12.16`（`58f58aa1f` → `3f0de917a`），触发 GitHub Actions Run `#49689914682`（2 个 job 全 `success`），线上公开 Release `dist-v2026.12.16`（`DRAFT=False`）上架 3 个产物文件。 | GitHub API 回读 |

---

## 2. I 阶段：核心洞察四元组（4 条，G2 通过）

### I-1｜宿主形态决定分发形态
- **陈述**：356.31 MB 研发仓剥离二进制、历史媒体与子模块后，按 AI 宿主形态切分为 ~1 MB 桌面包（`starter`）与 ~45 KB 网页包（`prompt-pack`），可把非技术用户上手门槛压降两个数量级。
- **证据**：`F-001`、`F-003`、`F-004`、`F-005`、`F-010`、`F-015`。
- **反常识**：默认直觉以为「给小白做全量包或 `.exe` 安装程序更省心」，但 AI 规范体系的运行时是用户电脑上的 AI 工具而非操作系统安装器，`.exe`/`.dll` 只会制造体积膨胀、杀毒误报与许可风险；面向网页聊天框的纯文本单文件包反而可用率最高。
- **行动**：将「宿主分档 + 白名单构建」固化为 `non-github-dist-packaging` Skill 与「宿主分档白名单发包」模式。

### I-2｜路由型规范仓裁剪后必须动态重写入口
- **陈述**：从多区域单体仓导出离线包时，原样拷贝根 `AGENTS.md` 与 `context-routing.md` 会残留对已裁剪目录的引用，必须基于实际入选文件集合动态生成离线自洽入口并做解压后 0 断链验真。
- **证据**：`F-006`、`F-007`、`F-009`、`F-012`、`F-013`、`F-018`。
- **反常识**：表面看「不改原文件最保真」，实则脱离目标目录的路由表就是启动断链源；同理，单测若只测 `--json` 分支也会放跑默认 CLI 的参数签名缺陷。
- **行动**：把「动态入口生成 + 解压临时目录 0 断链门禁 + 人类/JSON 双输出测试」设为构建器硬验收项。

### I-3｜衍生目录说明同源生成，短保留期是防发旧包护栏
- **陈述**：导出目录的 `README.md` 与 `SHA256SUMS.txt` 必须由构建器在同一事务内自动生成并验链；把 1 秒可确定性重算的导出包留在 `.temp/exports/`（14 天保留期）优于长期囤放于 `.chaos/libs/`。
- **证据**：`F-008`、`F-016`、`F-019`。
- **反常识**：直觉担心 `.temp/` 14 天清理会「丢包」，但源码与确定性构建器才是真源，14 天过期提醒反而阻止了 2 个月后顺手发过期旧包，且避免了把自产包混入三方克隆桶 `.chaos/libs/`。
- **行动**：保持脚本默认输出 `.temp/exports/` 与 `write_out_dir_readme()` 自动生成，个人如需长留仅通过 CLI `--out-dir .chaos/out/...` 注入。

### I-4｜双远端与子模块仓发版必须以「先子模块 + 线上回读」收口
- **陈述**：在并发多会话、双远端（GitCode `origin` + GitHub `upstream`）与子模块并存的仓库里，推送前必须核验子模块远端可达性与双远端分歧度，推送后必须通过 `ls-remote` 与 Release API 回读确认上架。
- **证据**：`F-020`、`F-021`、`F-022`、`F-023`、`F-024`。
- **反常识**：`git push` 退出码 0 甚至输出 `Everything up-to-date` 都不代表发版成功，未先推 `projects/awesome-okf-xs` 会留下悬空 gitlink，只推 `origin`（GitCode）也不会触发 GitHub Actions Release。
- **行动**：把「子模块先推门禁 + 双远端 `ls-remote` 对拍 + Release API 回读」写入 Skill §4 与 §6 安全清单。

---

## 3. K 与 M 沉淀资产索引

| 资产 | 路径 | 形态与成熟度 |
|---|---|---|
| **K：可复用 Skill** | [non-github-dist-packaging/SKILL.md](https://github.com/xinetzone/SpecWeave/blob/main/.agents/skills/non-github-dist-packaging/SKILL.md) | 完整 Skill v1.0.0（L1），四处登记同步（完整 Skill 98→99，CHANGELOG `v1.127`） |
| **M：可迁移模式** | [host-tiered-whitelist-dist-packaging.md](../../../patterns/methodology-patterns/tools-automation/host-tiered-whitelist-dist-packaging.md) | 「宿主分档白名单发包」（`L1-draft`，6 步 / 5 反模式 / 6 检验标准 / 2 跨领域迁移示例） |
| **执行脚本与配置** | [build-dist-package.py](https://github.com/xinetzone/SpecWeave/blob/main/.agents/scripts/external-integration/build-dist-package.py) · [dist-profiles.toml](https://github.com/xinetzone/SpecWeave/blob/main/.agents/config/dist-profiles.toml) | 纯标准库确定性构建器 + 20 项单测 + [dist-release.yml](https://github.com/xinetzone/SpecWeave/blob/main/.github/workflows/dist-release.yml) |

## 4. 局限与后续复测项

- **单案例成熟度限制**：当前 K 与 M 均为 L1 单案例（SpecWeave 仓库），待在第二个独立规范/知识仓库复测后评估升级 L2。
- **存量无关项记录**：根 `README.md:265` 存在一处既有存量断链（`docs/topics/reuse-and-generalization.md`），与本次分发包变更无关，留待文档治理专项处理。
