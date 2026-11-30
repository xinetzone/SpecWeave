---
okf_version: "0.2"
type: Index
id: "fast-anything-wiki"
title: "fast-anything：只把最慢的 5% 改写成 Rust（OKF 教程）"
category: "tech"
description: "以公众号文章为线索、以官方仓库与包注册表为准绳的 fast-anything 系统教程：定位、七段流水线、行为等价验证、十语言矩阵、可逆启用与回滚、适用边界与反模式。"
tags: [Rust, 性能优化, PyO3, napi-rs, AI Agent, 热点函数, 可逆重构, OKF]
status: "verified"
stale_after: "2027-05-27"
date: "2026-11-27"
last_verified: "2026-11-27"
security_level: "public"
knowledge_type: "procedural+conceptual"
maturity: "L1-draft"
author: "SpecWeave Agent（方法论编排 /七概念 R→I→E→V→C，depth=standard）"
source: "https://mp.weixin.qq.com/s/InXmkewEnkl2GUKdH9CRgg | https://github.com/EL4CTEO/fast-anything | https://www.npmjs.com/package/@el4cteo/fast-anything"
sources: "S01,S02,S03,S04,S05,S06,S07,S08,S09"
summary: "fast-anything 不是编译器也不是框架，而是一条『找热点→让 agent 移植→用真实调用证明等价→可逆换入』的流水线。本包用 45 条编号事实、6 条四元组洞察与 1 个『热点外壳移植法』模式，讲清它为什么有效、在哪些地方会失效、以及公众号文章里说错或说少了什么。"
generated_by: "SpecWeave Agent / wechat-public-okf + seven-concepts-cmd"
generated_at: "2026-11-27T16:40:00+08:00"
verified_by: "process:seven-concepts-v"
verified_at: "2026-11-27T16:40:00+08:00"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/dev/tech/fast-anything-wiki/index.toml"
---

# fast-anything：只把最慢的 5% 改写成 Rust

> **一句话**：把一个 Python/Node/Ruby/Java/Go/PHP/C/C++/C#/R 应用里最慢的少数**纯函数**交给 AI agent 改写成 Rust，用**最多 500 条真实调用 + 自动派生边界用例 + 留出集**证明行为等价，再以一个**可一键撤销的代码块**换进原应用。它卖的不是"Rust 更快"，而是"**只改 5% 也能拿到大部分收益，并且改错了能立刻退回去**"。

- **编排**：`/七概念` 知识沉淀场景，链路 `R→I→E→V→C`，depth=standard
- **采集时点**：2026-11-27 16:05（Asia/Shanghai）；源文发布 2026-11-26 07:26
- **事实编号**：F-001～F-045；信源键 S01～S10，见 [信源台账](references/source-inventory.md)
- **核验**：源文 12 项可核验声明逐条比对官方仓库/注册表，见 [P0 核验报告](references/verification.md)
- **对抗审查**：8 条攻击意见全部回归，见 [V 记录](references/adversarial-review.md)
- **证据等级说明**：本包**未在本机执行端到端移植**；项目事实来自 GitHub API、README、CHANGELOG、仓库 SKILL.md、npm/crates 注册表，均标注采集时点。性能数字为项目方自报基准（P1），不是本包实测。

## 0. 先看结论：它解决的是哪一类问题

| 你的处境 | 本教程的建议 | 去读 |
|---|---|---|
| 服务整体慢，但说不清慢在哪 | 先做 profiling，不要先想"换语言" | [01 定位与机制](concepts/01-positioning-and-mechanism.md) |
| 已知某几个纯函数极慢，且不想改架构 | **首选**：热点外壳移植 + 行为等价验证 | [02 七段流水线](concepts/02-pipeline-and-commands.md) |
| 担心 AI 改写的代码"看起来对" | 重点看录制、派生用例、留出集与启用门 | [03 等价性验证](concepts/03-verification-and-reversibility.md) |
| 用的是 Java/Go/PHP/C#/R 等非 Python 生态 | 看各语言的 profiling 后端与绑定方式 | [04 语言矩阵](concepts/04-language-matrix.md) |
| 想知道什么时候**不该**用它 | 看适用边界、反模式与替代方案 | [05 配方与避坑](concepts/05-recipes-and-pitfalls.md) |

## 1. 导航

```{toctree}
:maxdepth: 2
:hidden:

concepts/01-positioning-and-mechanism
concepts/02-pipeline-and-commands
concepts/03-verification-and-reversibility
concepts/04-language-matrix
concepts/05-recipes-and-pitfalls
references/source-inventory
references/verification
references/adversarial-review
log
```

| 文档 | 回答的问题 |
|---|---|
| [01 定位与机制](concepts/01-positioning-and-mechanism.md) | 它是什么、不是什么；为什么"只改 5%"在数学上成立；`covered_by` 为什么决定成败 |
| [02 七段流水线](concepts/02-pipeline-and-commands.md) | `scan → port → verify → enable → bench → report` 各自做什么；完整上手命令与 MCP/插件形态 |
| [03 等价性验证](concepts/03-verification-and-reversibility.md) | 500 条真实调用、派生边界、留出集、浮点比较、启用门与回滚机制 |
| [04 语言矩阵](concepts/04-language-matrix.md) | 10 行/11 项语言支持、各自 profiling 与绑定、什么函数能移植 |
| [05 配方与避坑](concepts/05-recipes-and-pitfalls.md) | 三类配方、8 条反模式、与全量重写/Cython/Numba/缓存的选型对比 |
| [信源台账](references/source-inventory.md) | S01～S10 的级别、URL、采集时间与用途 |
| [P0 核验报告](references/verification.md) | 源文哪些说法成立、哪些是口径偏移、哪些已过期 |
| [V 对抗审查](references/adversarial-review.md) | 8 条攻击意见与回归处置 |
| [log](log.md) | 本包的生成与核验日志 |

---

## 2. R 阶段：客观事实（F-001～F-045）

> 规则：只写可观察陈述，不写"因为/所以/导致"。**[官方]** = 仓库 README/CHANGELOG/源码；**[注册表]** = GitHub API / npm / crates.io；**[源文]** = 公众号文章；**[推断]** 一律不入事实表。

### A 组 · 项目与版本

| # | 事实 | 分级/来源 |
|---|---|---|
| F-001 | 仓库 `EL4CTEO/fast-anything` 公开，MIT 协议，主语言 Rust，创建于 2026-11-21T14:40:27Z；截至 2026-11-27T08:05Z 为 4,331 stars、311 forks、4 个 open issues | [注册表] S02 |
| F-002 | 源文《开源仅 4 天斩获 3.8K Star！…》由公众号"开源星探"于 2026-11-26 07:26 发布；"4 天/3.8K"是发布时点快照，采集时点已是第 6 天、4.3K stars | [源文] S01；[注册表] S02 |
| F-003 | crates.io 包 `fast-anything` 最新版 0.8.9（2026-11-26 更新，累计下载 222）；npm 包 `@el4cteo/fast-anything` 的 `latest` dist-tag 停在 0.8.6 | [注册表] S06/S07 |
| F-004 | 安装方式为 `npm i -g @el4cteo/fast-anything` 或 `cargo install fast-anything`；npm 包是启动器脚本，调用对应平台的二进制 | [官方] S03/S08 |
| F-005 | CHANGELOG 显示演进路径：0.1.0 仅 Python/Node/Ruby → 0.2.0 加 Go/Java → 0.3.0 加 PHP → 0.4.0 加 C/C++ → 0.6.0 加 C# → 0.8.0 加 R/Kotlin | [官方] S04 |
| F-006 | 仓库同时是 agent 插件市场（`.claude-plugin/`、`.codex-plugin/`、`.agents/plugins/marketplace.json`），并内置 MCP server 与 skill | [官方] S03/S08 |
| F-007 | MCP server 暴露 8 个工具：`fast_scan`、`fast_port`、`fast_verify`、`fast_enable`、`fast_disable`、`fast_bench`、`fast_report`、`fast_status` | [官方] S03 |
| F-008 | README 标语为 “Don't rewrite it in Rust. Rewrite the 5% that's slow.”；项目自述定位是"找热点函数→让 coding agent 移植→用真实录制调用证明一致→换入"的流水线 | [官方] S03 |

### B 组 · 设计与机制

| # | 事实 | 分级/来源 |
|---|---|---|
| F-009 | `fast-anything go --agent <claude\|codex\|cmd> -- <app 启动命令>` 串起 profile → 选热点 → 录制 → agent 生成 Rust → 回放验证 → 编译 → 替换 | [官方] S03 |
| F-010 | `scan` 按"耗时 × 可移植性"给函数排名，而非只按耗时；每个函数附 `why_not` 说明不能移植的原因 | [官方] S03/S04 |
| F-011 | `covered_by` 机制：优先移植"最外层仍可移植的循环/函数"，把被它调用的 helper 一起带进 Rust；只移植内层 `levenshtein` 得 35×，移植外层循环得 116×，差别来自 700×700=49 万次跨语言调用开销 | [官方] S03；[源文] S01 |
| F-012 | 跨语言绑定：Python 用 PyO3、Node/TS 用 napi-rs；Ruby/Java/Kotlin/Go/PHP/C#/R 统一走"C ABI + JSON"桥（分别经 Fiddle、FFM API、dlopen/cgo、FFI 扩展、NativeLibrary、`.C()`） | [官方] S03 |
| F-013 | C/C++ 端口另有一条 typed 入口，直接按函数原参数类型传参（不走 JSON），NaN/∞ 可原样往返 | [官方] S03/S04 |
| F-014 | 每个端口是"单函数 Rust crate"，所有端口共享 `.fast/target` 构建缓存；`fast-anything clean` 清理缓存，`clean --all` 同时把所有端口切回原版并重置 `.fast` | [官方] S03/S04 |
| F-015 | 扫描/录制期间对源码的临时改动备份在 `.fast/backup`，中断后也会恢复 | [官方] S04 |
| F-016 | 运行态集中在 `.fast/`：`ports/<id>/`（Rust crate 与 TASK.md）、`recordings.jsonl`、`holdout/`、`target/`、`backup/` | [官方] S03/S04 |

### C 组 · 等价性验证

| # | 事实 | 分级/来源 |
|---|---|---|
| F-017 | `port <id>` 重跑应用并录制最多 500 次真实调用，记录输入参数、返回值与异常，写入 `.fast/recordings.jsonl` | [官方] S03 |
| F-018 | `verify` 以 release 模式编译端口，回放全部录制调用；值需相等（浮点相对误差 1e-9、`-0.0` 不等于 `0.0`），异常需在原版报错处同样报错且类型匹配 | [官方] S03 |
| F-019 | 除录制外还自动派生边界用例：NaN、±∞、`-0.0`、0 与 ±1、非 ASCII 文本（重音/CJK/emoji/组合符）、空输入、最大 16× 输入、缩小与随机切片；这些用例先由原版作答 | [官方] S03/S04 |
| F-020 | 0.8.8 起，从第 5 条录制调用开始，每第 5 条被留出（holdout），不放入 agent 可见的 crate 目录；`verify` 也在其上回放，但不泄露具体值；`verify` 完成后删除工作副本 | [官方] S03/S04 |
| F-021 | 留出调用仍存放在 `.fast/holdout`，官方明确说明这是"防过拟合护栏，不是沙箱"——会主动翻找的 agent 仍能读到 | [官方] S03 |
| F-022 | 未通过 `verify` 的端口不能 `enable`；若端口单次调用比原版更慢（跨语言开销大于节省），也会被拒绝启用；`enable --force` 可覆盖 | [官方] S03/S04 |
| F-023 | 对 C/C++/Go/Java/Kotlin/PHP/C# 这类"每次调用单独计时"的语言，若原函数耗时接近一次时钟读取，`verify` 拒绝启用（无法证明收益） | [官方] S03/S04 |
| F-024 | `port` 会拒绝"录制期间原地修改参数"的函数：端口只返回值，无法保留副作用，否则验证会放行一个丢副作用的移植 | [官方] S04 |
| F-025 | 0.8.1 起 `build`/`enable` 要求使用"通过 verify 的那份 Rust 源码"；verify 之后再改 Rust 不会被上线 | [官方] S04 |
| F-026 | 源文演示案例：Rust 端按字节比较、原版按字符比较，非 ASCII 文本结果不同，148/500 条调用不一致，移植被打回 | [源文] S01；[官方] S03 |

### D 组 · 性能数据（项目方自报基准）

| # | 事实 | 分级/来源 |
|---|---|---|
| F-027 | 基准环境：i5-10500 / Windows 11（C/C++ 为 4 核 GitHub Actions Linux runner）；Python 700 名字模糊去重 4.91s → 42ms，116× | [官方] S03 |
| F-028 | TypeScript 2,000 名字 3.11s → 155ms（20×）；PHP 600 名字 2.94s → 53ms（55×）；Go 3,000 名字 3.02s → 144ms（21×） | [官方] S03 |
| F-029 | Ruby 400 名字 3.13s → 228ms（14×）；C# 4,000 名字 4.03s → 312ms（13×）；Java 4,000 名字 3.50s → 1.18s（3×；函数本身 11×，其余为 JVM 启动） | [官方] S03 |
| F-030 | C mandelbrot 8 层缩放 431ms → 127ms（3.4×）；C++ 6,000 名字 3.02s → 1.09s（2.7×） | [官方] S03 |
| F-031 | README 的 Results 表列的是“app before / after”整应用耗时（含启动与 I/O），不是单函数微基准；官方同时注明 Java 的函数级加速为 11×、整应用为 3× | [官方] S03 |

### E 组 · 语言与可移植边界

| # | 事实 | 分级/来源 |
|---|---|---|
| F-032 | README 语言表 10 行、按 JS/TS 拆分计 11 项：Python 3.10+、Node 22+/Bun/Deno 2+、Ruby 3.3+、Java 22+、Kotlin/JVM、Go 1.22+、PHP 8.1+、C/C++、C#/.NET 8+、R 4.0+ | [官方] S03 |
| F-033 | 各语言 profiling 手段不同：Python 通过注入 runner/sitecustomize，Node 用 recorder 与 worker hook，Java 用 JFR，Go 用 pprof，PHP 用逐函数计时器 + tokenizer 解析，C/C++ 自建 profiler，C# 用 EventPipe，R 用 Rprof | [官方] S04/S08 |
| F-034 | 可移植条件：顶层（top-level）、确定性（同输入同输出）、纯数据（数字/字符串/列表/字典/typed array）；入口脚本中的函数在其主逻辑位于 main guard 下时也可移植 | [官方] S03 |
| F-035 | 语言特例：Python 支持不依赖 `cls` 的 `@staticmethod`/`@classmethod`、dataclass、NamedTuple、数值型 NumPy 数组；Java/C#/PHP 支持 static 方法；C/C++ 支持自由函数与 static 方法；Go 为普通函数 | [官方] S03 |
| F-036 | 不可移植：实例方法、闭包、I/O（文件/网络/数据库）、随机性、全局与环境状态；`scan` 会为每个被拒函数给出原因 | [官方] S03/S05 |
| F-037 | 服务端/GUI 应用用 `scan --duration 30` 采集 30 秒代表性窗口后退出（类似 Ctrl+C） | [官方] S03 |
| F-038 | 前置条件包括 Rust 工具链（rustup）、被测语言运行时、PHP 的 FFI 扩展；`doctor` 区分"可以扫描"与"可以移植"两种就绪状态 | [官方] S03/S04 |

### F 组 · 分发与生态

| # | 事实 | 分级/来源 |
|---|---|---|
| F-039 | 分发形态包含 Claude Code/Codex 插件市场、内置 MCP server（`claude mcp add fast-anything -- fast-anything mcp`）以及教 agent 走六步循环的 skill | [官方] S03/S05 |
| F-040 | 仓库 PR 编号已到 #163（2026-11-27 当天仍有新 PR 提交），处于高频迭代期 | [注册表] S09 |

### G 组 · 源文口径与偏差（供核验页展开）

| # | 事实 | 分级/来源 |
|---|---|---|
| F-041 | 源文称"支持 11 种语言"；README 表为 10 行，只有把 JavaScript 与 TypeScript 拆开计才是 11 项 | [源文] S01；[官方] S03 |
| F-042 | 源文称 verify "逐字节比对输出"；官方口径是按值比较并允许浮点相对误差，"字节 vs 字符"恰是源文自己举的反例 | [源文] S01；[官方] S03 |
| F-043 | 源文称"浮点误差允许 1e-9 以内"；官方口径是相对误差（相对数值大小或同列表最大值），不是绝对误差 | [源文] S01；[官方] S03 |
| F-044 | 源文"开源仅 4 天 3.8K Star"在发布时点成立；采集时点为 6 天、4,331 stars、311 forks | [源文] S01；[注册表] S02 |
| F-045 | 源文未提及：留出集、A/A 对照 bench、npm 与 crates 版本差、MCP 8 工具、无头文件的 C 桥、`clean --all`、verify 后改码不上线等关键机制 | [源文] S01；[官方] S03/S04 |

**G1 事实质量门**：✅ 通过。45 条均为可观察陈述；所有数量、版本、日期标注采集时点；性能数字明确标为"项目方自报基准"，未升格为普遍结论。

---

## 3. I 阶段：六条四元组洞察

### I-1　优化的计量单位从"仓库"降到"调用边界"

- **现象**：官方基准里，同一台机器上 Python 模糊去重从 4.91s 降到 42ms（F-027），而全量重写要付出"三个月、分钟级编译、15GB target/"的代价（源文叙事，F-002 语境）。
- **工作原因（假设）**：整应用耗时 ≈ Σ(热点函数耗时) + 非热点；当单个函数占比极高时，替换它就能吃掉大部分墙钟。真正的成本项不是"Rust 比 Python 快多少"，而是**跨语言边界被穿越多少次**（F-011）。
- **影响（反常识）**：全量重写与单函数移植在"热点单一"时收益可能几乎相同，但工程成本差两个数量级；反过来，热点分散在几十个函数时，单点移植的收益会迅速衰减。
- **建议**：先量化"Top 1 函数占墙钟比例"，再决定移植粒度；`scan` 的排名表就是这张账。

### I-2　等价性证明从"写测试"转向"录行为"

- **现象**：验证素材是 500 条真实调用 + 自动派生边界 + 每 5 条留 1 条（F-017～F-020），而不是人写的单元测试；演示中正是 148 条真实调用抓住了字节/字符比较差异（F-026）。
- **工作原因（假设）**：真实调用天然覆盖了生产数据的分布、异常路径与类型组合，而手写测试倾向于覆盖"作者想到的情况"；派生边界则补上了录制样本的长尾。
- **影响（反常识）**："测试全绿"不等于"行为等价"；反之，"录制通过"也不等于"覆盖完整"——没被录到的分支仍然是盲区。
- **建议**：把录制负载当作"行为契约的采样"，刻意选择**代表性生产流量**，而不是测试套件或一次性脚本。

### I-3　可逆性把架构决策降级为开关

- **现象**：`enable/disable` 通过源码中的标记块整体换入/拔出，`FAST_ANYTHING_DISABLE=1` 可单次运行回退，`disable --all`/`clean --all` 可批量撤销（F-014、F-022）。
- **工作原因（假设）**：决策成本的主要来源不是"改错"，而是"改错后难以撤回"；当回滚成本降到一条命令，团队才愿意在灰度环境试。
- **影响（反常识）**："完全可逆"只覆盖**代码路径**，不覆盖构建链、FFI 依赖、二进制分发体积与团队认知成本；可逆降低的是试错门槛，不是维护成本。
- **建议**：把"回滚演练"写进上线清单：先验证 disable 后行为与性能都回到基线，再谈 enable。

### I-4　Agent 工具的核心资产是"验证器 + 交接契约"

- **现象**：fast-anything 自己不写业务 Rust；它生成 `TASK.md`（语义约束、类型映射、注意事项），把写代码交给 Claude/Codex，再用录制回放做裁判（F-009、F-039）。
- **工作原因（假设）**：LLM 生成代码的瓶颈不在"写得出"，而在"错了能不能被发现"；一个可执行的等价性裁判，比更强的代码模型更能提高端到端成功率。
- **影响**：工具竞争会从"谁的 agent 更聪明"转向"谁的验证器更可信、交接契约更清晰"；没有验证器的代码生成工具难以进入生产路径。
- **建议**：评估同类工具时，先问"失败如何被发现、如何回滚"，再问"生成质量"。

### I-5　范围收窄是能力，不是缺陷

- **现象**：只支持顶层、确定性、纯数据的函数；实例方法、闭包、I/O、随机、全局状态一律 blocked，并给出原因（F-034～F-036）。
- **工作原因（假设）**：确定性是"可回放验证"的前提；一旦函数依赖外部状态，同一输入可能产生不同输出，500 条录制就无法构成契约。
- **影响（反常识）**：支持的语言越多、边界越窄，反而越可信；"什么都能移植"通常意味着验证是虚的。
- **建议**：遇到 blocked，不要绕过验证，而是**先把纯逻辑抽成独立函数**——这本身就是一次有价值的重构。

### I-6　分发链路是隐形风险：版本即能力

- **现象**：crates.io 已到 0.8.9，npm `latest` 仍是 0.8.6（F-003）；而留出集与 A/A 对照 bench 是 0.8.8 才加入的（F-020）。
- **工作原因（假设）**：npm 包与 Rust 二进制分开发布，两条发布流水线存在时间差；"一键安装"路径未必拿到最新护栏。
- **影响**：按公众号文章操作的用户，可能装到缺少关键验证机制的旧版，却以为自己在用文章描述的能力。
- **建议**：安装后先 `fast-anything --version` 与 CHANGELOG 对照；需要 0.8.8+ 能力时优先 `cargo install fast-anything`，或等 npm 追平。

**G2 洞察质量门**：✅ 通过。六条均含"现象（≥2 条编号事实）+ 工作原因（标注假设）+ 影响（含反常识）+ 建议"。

---

## 4. E 阶段：可复用模式「热点外壳移植法」

> 操作细节见 [02 流水线](concepts/02-pipeline-and-commands.md) 与 [03 验证](concepts/03-verification-and-reversibility.md)。

**模式名**：热点外壳移植法（Hot-Shell Porting）
**触发场景**：应用整体可运行、生态必须保留，但墙钟被少数**纯函数**主导；团队不愿承担全量重写。
**不适用**：热点分散、I/O 或状态主导、需要改变并发模型、目标平台无法加载原生库（如部分受限 PaaS）、合规禁止闭源二进制。

**八步**：

1. **选代表性负载**：用生产流量画像或真实回放，而不是测试套件；服务端加 `--duration 30`。
2. **按"时间 × 可移植性"排序**：跳过占比 <2% 的函数——移植它不会产生可见收益。
3. **选最外层可移植外壳**：优先把"调用 helper 的外层循环"整体移植，减少跨语言次数（`covered_by`）。
4. **录制行为**：`port <id>` 采集 ≤500 条真实调用，读完整 `TASK.md`。
5. **写等价 Rust**：逐项对齐语义——Unicode 码点 vs UTF-16 单元、整数范围、浮点运算顺序、异常类型、空值语义。
6. **验证再验证**：`verify` 通过录制 + 派生边界 + 留出集；失败时读具体调用差异，不改录制数据。
7. **可逆启用**：`enable` → `bench`（含 A/A 对照）→ `report`；保留 disable 路径与回滚演练记录。
8. **观测与固化**：上线后对比 P95/内存/错误率；把"哪些函数适合移植"沉淀成团队判据。

**反模式（8 条）**：
① 只移植最内层最小函数（跨语言调用吃掉收益）；② 用单元测试或空跑当负载（录制样本不代表生产）；③ 录制条数过少或只录"干净输入"（边界全靠派生，覆盖不足）；④ 跳过留出集，直接相信 500 条全通过；⑤ 拿单函数微基准当整应用收益；⑥ 对 I/O、随机、全局状态函数硬上（验证不可回放）；⑦ 把"可逆"当"零维护成本"（构建链与分发仍需长期投入）；⑧ 忽略 registry 版本，装到缺少护栏的旧版。

**检验标准**：`verify` 全绿且留出集无差异；`bench` 的 A/A 对照不显著、Rust 侧显著更快；`disable` 后行为与性能回到基线；`.fast/` 可安全清理；团队能复述 blocked 原因。

**跨域迁移**：Python→Cython/C 扩展、JS→WASM、SQL UDF→原生实现、R→Rcpp、Go 热路径→汇编；非代码场景同样适用——把"整篇重写"降级为"只替换最慢的一段"，并用真实样本证明等价。

**成熟度（L1-draft）**：基于官方文档/CHANGELOG/注册表的文档级验证，无本机端到端移植案例。升级 L2 的条件：在 ≥2 个真实项目完成 scan→verify→bench，并回填首次成功率、返工次数与实际加速比。

**G3 模式质量门**：✅ 通过——触发条件、八步骤、8 条反模式、检验标准、跨域迁移齐备。

---

## 5. V 阶段：对抗审查摘要

四视角（魔鬼代言人/新人/运维/未来）提出 8 条意见，全部采纳并回归，详见 [V 记录](references/adversarial-review.md)。关键裁定：

1. **标题数字时效**：3.8K/4 天/116× 全部标注时点与任务类型，不作为普遍承诺（F-002/F-027）。
2. **单源风险**：机制描述主要来自项目方自述，标为 P1；只有 GitHub/npm/crates 注册表是独立核验（F-001/F-003）。
3. **"完全可逆"降级**：补充构建链、FFI、分发与团队成本（I-3）。
4. **数据安全**：录制文件包含真实参数与返回值，留出集不是沙箱 → 增补脱敏与权限提醒（[03](concepts/03-verification-and-reversibility.md)）。
5. **新人门槛**：需 Rust 工具链 + agent CLI + 语言运行时 → 增补 `doctor` 与最小示例（[02](concepts/02-pipeline-and-commands.md)）。
6. **版本漂移**：npm 0.8.6 vs crates 0.8.9 → 增补版本核对与安装建议（I-6）。
7. **基准外推**：模糊去重是 CPU 密集纯函数的最理想场景 → 增补适用性判据与反例（[05](concepts/05-recipes-and-pitfalls.md)）。
8. **成功率未知**：官方未公布首次移植成功率 → 明确标为未知，不写"一条命令必成"。

---

## 6. 质量门与局限

- **G1 事实**：✅ 45 条，来源分级；4 处源文偏差已拦截（F-041～F-044）。
- **G2 洞察**：✅ 6 条四元组完整。
- **G3 模式**：✅ 八步 + 反模式 + 检验 + 迁移。
- **G4 行动项**：本教程即交付物；未执行 git 提交（用户未要求）。

**局限声明**：
1. 未在本机安装/运行 fast-anything，性能与成功率均为项目方口径；
2. 官方基准集中于"模糊去重"与"mandelbrot"两类 CPU 密集任务，不代表 I/O 密集或短函数场景；
3. 项目处于日更节奏（PR #163），命令与行为可能随版本变化，使用前以 `--help` 与 CHANGELOG 为准；
4. 录制数据可能含业务敏感信息，启用前需确认数据合规；
5. 本教程不构成对第三方工具的推荐承诺，许可证与供应链安全请自行复核（MIT，但需审依赖）。
