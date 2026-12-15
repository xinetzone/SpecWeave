---
okf_version: "0.2"
id: "game-anything-02-pipeline-and-commands"
type: Concept
title: "02 流水线、命令与真实成本"
description: "三条安装路径（一键 npx / 源码 / 装进编码工作区）、ga 命令表、九步制作流程与六检的触发点，以及被源文省略的真实前置成本（Chromium/Python/FFmpeg/uv 下载物）。"
status: draft
stale_after: "2027-06-15"
generated: "2026-12-15"
source: "github-readme"
sources:
    - id: github-readme
    - id: github-repo-meta
    - id: npm-registry
    - id: wechat-article
category: "tech"
tags: [安装, CLI, 流水线, 成本, OKF]
date: "2026-12-15"
last_verified: "2026-12-15"
security_level: "public"
knowledge_type: "procedural"
author: "SpecWeave Agent（七概念 R→I→E→V）"
summary: "三条安装路径与逐条命令、九步制作流程、六个验收检查的触发点，以及安装器实际会下载的组件清单；所有命令按 README 原文，版本以 0.1.3 为基准。"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/game-anything-wiki/concepts/02-pipeline-and-commands.toml"
---

# 02 流水线、命令与真实成本

> 版本基准：npm `game-anything@0.1.3`（2026-12-14），Node ≥ 20.10.0，Python ≥ 3.10（安装器可按需带 3.12）（[F-005](../references/facts.md)、[F-006](../references/facts.md)、[F-007](../references/facts.md)）。
> **命令会漂移**：项目处于日更节奏（12-06 首发 → 12-14 已合入 30 个 PR），实际执行前以 `ga help --all` 与 CHANGELOG 为准（[F-003](../references/facts.md)）。

## 1. 三条安装路径——先选对场景

```text
你要做什么？
├─ 只想先玩一款官方游戏 → 源码路径（git clone → npm install → ga serve games/sorter）
├─ 想让编码 agent 直接给你做游戏 → 一键路径（npx --yes game-anything@latest init）
└─ 已有工作区/多人共用/要自制 skills → 安装器路径（bash scripts/install.sh <workspace>）
```

| 路径 | 命令 | 产物 | 适用 |
|---|---|---|---|
| 一键 | `npx --yes game-anything@latest init` | 一个准备好的工作区（含 Chromium、Python 3.12、音频工具、Gymnasium、FFmpeg） | 单人、快、接受一次较大下载 |
| 源码 | `git clone … && cd game-anything && npm install && node harness/cli/ga.mjs --help` | 完整仓库 + `node harness/cli/ga.mjs` 代替 `ga` | 要读源码、要跑官方游戏、要提 PR |
| 安装器 | `bash scripts/install.sh "$workspace"` | 把 `ga` 与 skills 装进指定工作区（多宿主各一份） | 已有工作区、多宿主、Windows 走 Git Bash/WSL |

> **为什么区分三条**：源文只给了「clone + npm install」与「install.sh」两条，读者容易以为都能「让 AI 给我做游戏」。实际差别在于**skills 是否装进你的工作区**——没有 skills，agent 不知道这套流程（[F-039](../references/facts.md)、[F-042](../references/facts.md)）。

## 2. 先跑起来：玩一款官方游戏

```sh
git clone https://github.com/HKUDS/Game-Anything.git game-anything
cd game-anything
npm install
node harness/cli/ga.mjs serve games/sorter
```

打开终端打印的地址即可；末尾加 `?lang=zh-CN` 切中文（[F-041](../references/facts.md)、[V-18](../references/verification.md)）。

**这一步的价值是校准预期**：先看官方「大O仓库」怎么做「比较次数 → 电量」的映射，再决定自己要不要动手做。

## 3. 九步制作流程（Guided 模式）

| # | 步骤 | 命令/动作 | 产出 | 过关信号 |
|---|---|---|---|---|
| 1 | 澄清 | 回答一轮问题；`ga spec-check <dir> --lint` | `requirements.json`、`design/knowledge.json` | lint 无错 |
| 2 | 确认画风 | `ga checkpoint <dir> style` | 各设备/各语言的画风预览 | 人签字通过 |
| 3 | 从模板起步 | `ga init <dir> --adopt --id <id> --title "<名>" --template room-management` | 可运行骨架 | 能进游戏、能重开 |
| 4 | 玩前两分钟 | `ga checkpoint <dir> greybox` | 灰盒评审页 | 陌生人能自己找到目标与第一个动作 |
| 5 | 完成可玩切片 | `ga serve <dir>` | 有开头/中段/结尾的切片 | 有重玩理由 |
| 6 | 带人修订 | 玩 2–3 个版本；`ga build-id <dir>` | 版本标识 + 反馈记录 | 每条反馈能对上需求编号 |
| 7 | 验收 | `ga verify <dir>` | `qa/verification.json` | 六类检查见 [03](03-six-checks.md) |
| 8 | 打包 | `ga pack <dir>`（`--gif` 出片段） | 商店封面/片段 | 素材可用 |
| 9 | 发布 | `ga publish <dir>` | 目录条目 | 需两项声明开启 + 中英双语 |

（流程与命令见表中引用：九步见 [F-016](../references/facts.md)，spec-check/checkpoint/build-id 见 [F-028](../references/facts.md)，双语要求见 [F-024](../references/facts.md)。）

## 4. 常用命令速查

| 命令 | 作用 | 什么时候用 |
|---|---|---|
| `ga init <dir> --id --title --template` | 从模板建游戏 | 第 3 步 |
| `ga serve <dir>` | 起本地预览 | 第 5 步及每次改完 |
| `ga checkpoint <dir> style\|greybox` | 画风 / 前两分钟评审页 | 第 2、4 步 |
| `ga verify <dir>` | 六检并写报告 | 第 7 步，交付前必跑 |
| `ga pack <dir>` / `ga publish <dir>` | 出商店素材 / 登记目录 | 第 8、9 步 |
| `ga export <dir>` | 导成单文件离线版 | 交给老师/学生、无网场景 |
| `ga doctor --require-browser` | 体检安装 | 装完先跑 |
| `ga env / arena / window / runcard` | 环境与评测 | 见 [04](04-human-agent-shared-env.md) |
| `ga mod init\|remix\|build\|verify\|release` | 给已拥有游戏做 Mod | 见下文 |

## 5. 真实前置成本（源文没说的部分）

| 项 | 实际内容 | 出处 |
|---|---|---|
| Node | ≥ 20.10.0（低于此版本直接不满足 `engines`） | [F-006](../references/facts.md) |
| Python | ≥ 3.10；安装器可能再拉一份 3.12 | [F-007](../references/facts.md) |
| 一次性下载 | 无头 Chromium、Python、音频工具、Gymnasium、FFmpeg；优先复用已有 `uv`，否则下载校验过的副本 | [F-040](../references/facts.md) |
| 磁盘 | 仓库体积约 363 MB（含美术与游戏素材） | [F-002](../references/facts.md) |
| 宿主 | 10 个编码助手中任选；仅 5 个支持「自动评审」，4 个可当「模型宿主」 | [F-039](../references/facts.md) |
| 网络 | 首次安装需要能拉 npm 包与工具下载；离线仅适用于已导出的单文件游戏 | [F-029](../references/facts.md) |

> **为什么把成本单列**：源文写「先在电脑上装好 Node.js 20.10」，读者会以为只差一个 Node。实际首次安装要拉浏览器与 FFmpeg，这一步失败（内网、代理、磁盘不足）是新手最常见的卡点；README 对此给出的兜底是 `npx --no-install playwright install chromium`（[F-042](../references/facts.md)）。

## 6. 给已拥有的游戏做 Mod

`ga-mod` 支持 6 款宿主游戏，各有一个「真实规则」型增强（[F-044](../references/facts.md)）：

| 宿主 | 增强 | 安装方式 |
|---|---|---|
| Minecraft Java 1.21.1 | Real Ore Deposits | 世界生成数据包（影响新地形） |
| Civilization VI | River Silt | 游戏性 Mod（需 Gathering Storm） |
| Cities: Skylines | Heat Island | 源码 Mod，首次进入游戏时编译 |
| GTA V（FiveM） | Real Grip | 服务端资源 |
| Stardew Valley 1.6 | Real Soil | SMAPI 玩家 ZIP |
| Terraria | Tides | tModLoader 源码构建 |

流程：`ga mod match` → `init`/`remix` → `build` → 宿主验证 → `ga mod release`；**未在真实宿主验证前，ZIP 一律标 `untested`**（[F-045](../references/facts.md)）。

> 源文举的「红石门 / 疏通港口 / 西班牙语订单」不在上述 6 个已发布主题里，属「同一宿主上的其他可行主题」且源文写的是「规划」（[V-13](../references/verification.md)）。
