---
name: non-github-dist-packaging
version: 1.0.0
description: "面向不会使用 Git/GitHub 人群的 AI 工作区规范分发包构建、验真与自动发布工作流。当用户提到『给不会用 GitHub 的人分发项目』『做个离线打包脚本』『打包成 ZIP 给小白用』『网页 AI 提示词包』『starter 包』『prompt-pack』『打分发 tag 发 Release』『发版包为什么太大』时必须使用此技能。核心流程：按 AI 宿主形态分档（starter 桌面 AI 工具包 + prompt-pack 网页聊天框包）→ 基于 git ls-files 白名单与二进制/私域黑名单预览（--dry-run）→ 动态重写离线自洽入口并确定性打包 → 临时目录解压全量验真（SHA256 + 0 断链 + 同源 README.md）→ 共享分支子模块先推与双远端打 tag 发布回读。不用于 Python wheel/Docker 镜像构建（用 scikit-build-core 或 docker-cache-cmd）、不用于单 Skill 市场上架（用 meoo-skill-publish）。"
argument-hint: "[--profile starter|prompt-pack|all] [--version YYYY.MM.DD] [--dry-run]"
user-invocable: true
disable-model-invocation: false
paths:
  - ".agents/skills/non-github-dist-packaging/**"
  - ".agents/config/dist-profiles.toml"
  - ".agents/scripts/external-integration/build-dist-package.py"
title: "非 GitHub 分发包构建与自动发布 Skill"
x-toml-ref: "../../../.meta/toml/.agents/skills/non-github-dist-packaging/SKILL.toml"
writes-state: true
---

# 非 GitHub 分发包构建与自动发布 Skill

> 把大型多区域 AI 规范仓（356 MB / 23 子模块 / 103 个依赖 Git 的脚本）按 AI 宿主形态裁剪为**免 Git、免 Python、免命令行**的两档确定性开箱包（`starter` ~1 MB 与 `prompt-pack` ~45 KB），并提供打包前安全门禁、打包后解压验真与双远端自动 Release 收口。

## 1. 何时使用

### 触发场景
- 需要把 SpecWeave 或同类 AI 规范工作区分发给不会使用 Git / GitHub / 命令行的用户；
- 需要在本地或 CI 生成 `starter`（桌面 AI 工具打开文件夹即用）与 `prompt-pack`（豆包 / ChatGPT / Kimi / DeepSeek 网页聊天框拖入即用）两档 ZIP；
- 需要调整分发白名单、违禁后缀、精选技能清单或发布 `dist-v*` tag 触发自动 Release。

### 不适用与转交

| 场景 | 转给 |
|---|---|
| Python 原生扩展 wheel 或 CMake 构建 | `scikit-build-core` 规范 |
| Docker / Podman 镜像离线导出与迁移 | `docker-cache-cmd` / `compose-overlay-ops` |
| 单个 Skill 打包上架 Meoo 技能市场 | `meoo-skill-publish` |
| 普通共享分支合并推送（非分发发版） | `shared-branch-merge-push-gate` |

> **为什么需要按宿主分档而不是直接压缩全仓？** 不会用 GitHub 的人群分化为「用桌面 AI 工具打开文件夹」和「只用网页聊天框上传文件」两类；直接打包全仓既会带入 `.exe`/`.dll`/`.mp4`（触发体积膨胀、报毒与再分发风险）和空子模块断链，又无法满足网页聊天框的无隐藏目录单文件诉求。

## 2. 方案选择决策树

```text
当前分发需求是什么？
├─ 目标用户只用网页/手机 AI 聊天框（豆包/Kimi/DeepSeek/ChatGPT）？
│   └─ 使用 --profile prompt-pack（产出 7 文件 ~45 KB，无隐藏目录，单文件即传即用）
├─ 目标用户用桌面 AI 工具（Trae/Cursor/Claude Code/Windsurf）？
│   └─ 使用 --profile starter（产出离线自洽 AGENTS.md + 规范 + 18 精选技能 ~1 MB）
├─ 两类人群都要覆盖（默认推荐）？
│   └─ 使用 --profile all（同时产出两档 ZIP + SHA256SUMS.txt + 同源 README.md）
└─ 准备对外公开新版本 Release？
    └─ 先跑 dry-run 与单元测试 → 过共享分支与子模块先推门禁 → 打 dist-v<版本> tag 推双远端 → API 回读 Release 资产
```

## 3. 执行前确认与配置真源

- **配置真源**：[dist-profiles.toml](../../config/dist-profiles.toml) 声明全局安全拦截（违禁后缀、违禁目录前缀、敏感文件名、2 MB 单文件上限）与两档白名单。
- **执行引擎**：[build-dist-package.py](../../scripts/external-integration/build-dist-package.py)（纯 Python 标准库，本机使用 `py314` Conda 环境执行）。
- **默认输出落点**：`.temp/exports/<YYYYMMDD>-specweave-dist/`（受 `.gitignore` 忽略、保留期 14 天，不污染受跟踪工作树；若个人需本机长期留存，执行时手动传 `--out-dir .chaos/out/specweave-dist`，禁止将 `.chaos/` 写入受跟踪脚本默认值）。

> **为什么打包源必须锁定 `git ls-files`？** 本地工作区通常包含未跟踪的私域资产（`.chaos/out/`、`playground/`）、临时产物（`.temp/`）与凭据（`.env`）。仅从 `git ls-files` 读取已提交公开文件，配合违禁前缀/后缀双拦截，能从源头阻断私域泄漏。

## 4. 核心步骤（幂等可复跑）

### 步骤 1：预览（强制 `--dry-run`）

在任何写盘之前先执行只读干跑，确认文件数、未压缩体积、安全门禁与内存临时目录 0 断链校验全部通过：

```powershell
conda run -n py314 python .agents/scripts/external-integration/build-dist-package.py --profile all --dry-run
```

### 步骤 2：验证单元测试

修改配置或打包器后，执行全量单元测试（覆盖安全拦截、人类/JSON 双输出、确定性 SHA256、篡改与断链负向检测及 README 验链）：

```powershell
conda run -n py314 python -m pytest .agents/scripts/tests/governance/test_build_dist_package.py -v
```

### 步骤 3：构建与解压验真（幂等覆写同日导出目录）

```powershell
conda run -n py314 python .agents/scripts/external-integration/build-dist-package.py --profile all --keep-unpacked
```

构建器会自动完成：① 确定性固定时间戳写 ZIP；② 在临时目录解压验证 CRC、逐文件 SHA256 与 `MANIFEST.json` 一致、0 违禁文件、全部生成入口 0 断链；③ 同源写入 `SHA256SUMS.txt` 与导出目录 `README.md` 并验链通过。

### 步骤 4：检查与仓库外中文路径盲测

- 若仅本地试发：在仓库外新建无 `.git` 的中文路径目录，解压 ZIP 并对照 `SHA256SUMS.txt` 复核，确认 `AGENTS.md` 三锚点（`启动协议`/`文档边界`/`内容敏感度预检`）完整、`prompt-pack` 无隐藏 `.agents/` 目录。
- 若正式发版：按 `shared-branch-merge-push-gate` 核查双远端分歧度与子模块 gitlink 可达性 → 先推子模块、再推 `origin`（GitCode）与 `upstream`（GitHub）→ 创建 UTF-8 annotated tag `dist-vYYYY.MM.DD` 推双远端 → 轮询 [dist-release.yml](../../../.github/workflows/dist-release.yml) 转绿并回读线上 Release 3 项产物。

> **为什么路由型规范仓裁剪后必须动态重写入口？** 根 `AGENTS.md` 与 `.agents/context-routing.md` 引用了 `docs/`、`projects/`、`vendor/`、`apps/` 等完整仓目录；原样拷贝进离线包会让 AI 启动即撞断链。动态基于实际入选文件生成入口，并用解压后 0 断链门禁兜底，才能保证零双源漂移。

> **为什么导出产物默认留 `.temp/exports/` 而不是 `.chaos/libs/`？** `.chaos/libs/` 专放第三方开源仓浅克隆，且受跟踪脚本禁止新增 `.chaos` 路径引用；`.temp/exports/` 的 14 天保留期对 1 秒可确定性重算的 ZIP 反而构成「防误发过期旧包」的保鲜护栏。

## 5. 输出契约

| 产出 | 位置 | 验收判据 |
|---|---|---|
| 桌面 AI 工具包 | `<out-dir>/specweave-starter-v<ver>.zip` | < 10 MB，0 二进制违禁，入口 0 断链，含三锚点 |
| 网页聊天框包 | `<out-dir>/specweave-prompt-pack-v<ver>.zip` | < 2 MB，无 `.agents/` 隐藏目录，单文件即传即用 |
| 完整性清单 | `<out-dir>/SHA256SUMS.txt` | 与 ZIP 实测 SHA256 逐字节一致 |
| 导出目录说明 | `<out-dir>/README.md` | 与本次构建版本/哈希同源同步，0 断链 |

## 6. 安全检查清单

- [ ] 执行写盘前已运行 `--dry-run` 预览并确认 0 违禁、0 断链
- [ ] 打包输入源仅来自 `git ls-files`，未直接压缩本地工作区
- [ ] 已拦截 `.exe`/`.dll`/`.whl`/`.mp4` 等违禁后缀与 `.chaos/`/`playground/`/`.temp/`/`.env` 路径
- [ ] 修改打包器或配置后已跑通 `test_build_dist_package.py`（覆盖人类输出与 `--json` 双模式）
- [ ] 解压验真通过：`MANIFEST.json` 逐文件 SHA256 匹配且生成入口 0 断链
- [ ] 输出目录 `README.md` 由脚本同源生成且 0 断链，未手工改写校验值
- [ ] 未将 `.chaos/` 写入受跟踪脚本默认路径，未把自产分发包放进 `.chaos/libs/`
- [ ] 推送前已现取 `origin`（GitCode）与 `upstream`（GitHub）真实分歧度
- [ ] 若存在子模块 gitlink 前移，已先推子模块并 `ls-remote` 证实远端可达后再推父仓
- [ ] 打 tag 使用 UTF-8 `-F` 文件写入中文注释，推送后已通过 `ls-remote` 与 Release API 回读确认上架
- [ ] 未擅自把 `.temp/exports/` 产物 `git add -f` 入库

## 7. 错误处理

| 场景 | 表现 | 处置 |
|---|---|---|
| 违禁后缀或私域前缀命中 | `build-dist-package.py` exit 1 并列违禁路径 | 检查 `dist-profiles.toml` 白名单，禁止放宽 `[security]` 黑名单 |
| 精选技能缺失 `SKILL.md` | 收集阶段报错中止 | 核对 `curated_skills` 拼写或确认该技能已 `git add` 入跟踪索引 |
| 解压后入口断链 | `verify_built_zip` 或 `write_out_dir_readme` 报断链并 exit 1 | 检查 `render_starter_generated_files` 候选路由是否引用了未打包路径 |
| 子模块 gitlink 未推远端 | `git diff --raw <upstream>..HEAD` 出现 `160000` 且子模块 `ls-remote` 落后 | 先推子模块至其远端并验证可达，再推父仓 |
| 推到 `origin` 后未触发 Release | GitHub Actions 无运行记录 | `origin` 为 GitCode 镜像，`dist-release.yml` 须推送至 `upstream`（GitHub）才触发 |

## 8. Gotchas

1. **只测 `--json` 漏测人类输出分支**：自动化测试偏好解析 `--json`，曾掩盖默认输出分支调用 `lib.cli.print_summary` 关键字参数名不匹配的 `TypeError`；单元测试必须双模式覆盖。
2. **GitHub Download ZIP 会挖空 23 个子模块**：引导非 GitHub 用户下源码 ZIP 会拿到 356 MB 含二进制大包加 23 个空目录，必须引导至 `starter` / `prompt-pack` Release 资产。
3. **把导出包塞进 `.chaos/libs/`**：`libs/` 是三方克隆缓存桶且有「半年未用可整删」清理建议，混放自产包会导致误删与单向依赖违规；长期自留副本只用手动 `--out-dir .chaos/out/specweave-dist`。
4. **把 `origin` 当成 GitHub**：本仓 `origin` 指向 GitCode 镜像、`upstream` 才指向 GitHub 主仓；只推 `origin` 不会触发 `.github/workflows/dist-release.yml`。
5. **共享工作树并发提交污染**：多会话并行时切忌裸 `git commit` 或直接推送未核验的子模块 gitlink；提交走逐文件 `-- <paths>`，推送前必跑 `merge_gate.py` 与子模块 `ls-remote`。
6. **手写导出目录 `README.md` 必然漂移**：每次重打包 ZIP 哈希与提交号都会更新，导出目录 `README.md` 必须由 `write_out_dir_readme()` 同源生成并自动验链。
7. **`.temp/` 下 `check-links.py` 静默空转**：仓库 `constants.py` 排除 `.temp/`，直接对其跑全局链接检查会返回 0 文件假绿；脚本内置 `check_markdown_relative_links` 才构成真实校验。
8. **Windows 右键解压双重嵌套与隐藏 `.agents/`**：`00-点我开始使用.md` 必须在首屏提醒打开含 `AGENTS.md` 的那一层文件夹且勿删隐藏目录 `.agents/`。

## 9. 关键参考

| 参考 | 路径 |
|---|---|
| 声明式档位配置 | [dist-profiles.toml](../../config/dist-profiles.toml) |
| 确定性构建脚本 | [build-dist-package.py](../../scripts/external-integration/build-dist-package.py) |
| 单元测试套件（20 项） | [test_build_dist_package.py](../../scripts/tests/governance/test_build_dist_package.py) |
| CI 自动发布工作流 | [dist-release.yml](../../../.github/workflows/dist-release.yml) |
| 同源复盘报告（P） | [retrospective-non-github-dist-packaging-20261216.md](../../../docs/retrospective/reports/engineering/feature-development/retrospective-non-github-dist-packaging-20261216.md) |
| 沉淀模式（M：宿主分档白名单发包） | [host-tiered-whitelist-dist-packaging.md](../../../docs/retrospective/patterns/methodology-patterns/tools-automation/host-tiered-whitelist-dist-packaging.md) |
| 共享分支推送门禁 | [shared-branch-merge-push-gate](../shared-branch-merge-push-gate/SKILL.md) |

## 10. Changelog

- **v1.0.0** (2026-12-16): 初始版本（L1 单案例）——由固定链路 `sc-20261216-non-github-dist-retro`（R→I→K→P→M）萃取自 SpecWeave `starter` + `prompt-pack` 构建器、20 项单测与首版 Release `dist-v2026.12.16` 实战。
