---
okf_version: "0.2"
type: Concept
id: "fast-anything-02-pipeline-and-commands"
title: "02 七段流水线：从 scan 到 report 的完整操作"
category: "tech"
description: "fast-anything 的命令级教程：安装与 doctor、一键 go、分步 scan/port/verify/enable/bench/report、MCP 与编辑器插件、一个 Python 端到端示例和 CI 集成方式。"
tags: [fast-anything, CLI, MCP, 快速上手, 性能优化, OKF]
status: "verified"
stale_after: "2027-05-27"
date: "2026-11-27"
last_verified: "2026-11-27"
security_level: "public"
knowledge_type: "procedural"
author: "SpecWeave Agent（session sc-20261127-fast-anything-wiki）"
source: "https://github.com/EL4CTEO/fast-anything | https://github.com/EL4CTEO/fast-anything/blob/main/skills/fast-anything/SKILL.md"
summary: "按可直接照做的顺序讲清 fast-anything：环境准备、doctor、go 一键流程、六条分步命令的输入输出、MCP 8 工具与 Claude/Codex 插件，以及一个 Python 热点函数的端到端走法。"
generated_at: "2026-11-27T16:40:00+08:00"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/fast-anything-wiki/concepts/02-pipeline-and-commands.toml"
---

# 02 七段流水线：从 scan 到 report 的完整操作

> 这一篇是操作手册。目标是让你能在 30 分钟内跑完一次"扫描→移植→验证→启用"的闭环，并且知道每一步失败时该看什么。

---

## 1. 环境准备

### 1.1 三件套

| 依赖 | 用途 | 检查方式 |
|---|---|---|
| fast-anything CLI | 扫描、录制、验证、切换 | `fast-anything --version` |
| Rust 工具链（rustup） | 编译移植后的单函数 crate | `rustc --version` |
| 被测语言运行时 | 跑原应用 | `python --version` / `node -v` / `go version` 等 |
| coding agent（可选但推荐） | 写 Rust 实现 | `claude` / `codex` 可执行 |

安装（F-004）：

```bash
# 方式一：npm（Node 22+ / Bun / Deno 2+）
npm i -g @el4cteo/fast-anything

# 方式二：cargo（版本更新更快）
cargo install fast-anything

# Rust 工具链
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

> ⚠️ **版本核对（F-003）**：采集时点 npm `latest` 为 0.8.6，crates.io 已到 0.8.9。留出集（holdout）与 A/A 对照 bench 是 0.8.8 才加入的。装完先 `fast-anything --version`，需要新护栏就用 `cargo install`。

### 1.2 doctor：先分清"能扫描"和"能移植"

```bash
fast-anything doctor
```

`doctor` 检查 Rust、各语言运行时、agent 配置（F-038）。官方特别区分两种就绪状态：

- **ready to scan**：只要能跑应用即可，不需要 Rust；
- **ready to port**：还需要 Rust 工具链能编译端口。

新手最常见的失败不是"命令写错"，而是"Rust 没装/版本太低/PHP 没开 FFI"。先过 doctor，再谈优化。

---

## 2. 一键流程：`go`

```bash
fast-anything go --agent claude -- python app.py
```

这一条命令串起（F-009）：

```mermaid
flowchart LR
    A["profile 应用"] --> B["按耗时×可移植性<br/>选热点"]
    B --> C["录制真实调用<br/>≤500 条"]
    C --> D["生成 TASK.md<br/>交给 agent"]
    D --> E["agent 写 Rust"]
    E --> F["回放验证<br/>录制+边界+留出"]
    F -->|"通过"| G["release 编译"]
    G --> H["换入源码<br/>enable"]
    F -->|"失败"| D
```

`--agent` 接受 `claude`、`codex`，或任何"从 stdin 读提示词"的命令；不传则只生成 `TASK.md`，由你手动喂给任意模型（F-039）。

其他语言同理：

```bash
fast-anything go --agent claude -- node app.ts
fast-anything go --agent claude -- ruby app.rb
fast-anything go --agent claude -- go run .
```

> 经验：`go` 适合"热点明确、函数干净"的项目；一旦 scan 结果里有多个候选，建议改用分步模式，逐个确认收益。

---

## 3. 分步流程：六条命令

| 命令 | 输入 | 输出 | 失败时看什么 |
|---|---|---|---|
| `scan -- <cmd>` | 应用启动命令 | 函数排名（耗时 × 可移植性）、blocked 原因 | 占比是否 <2%；是否 I/O/闭包 |
| `port <id>` | 函数 id | `.fast/ports/<id>/`（`src/lib.rs` 桩 + `TASK.md`）、`recordings.jsonl` | 录制条数是否太少；是否入口脚本 |
| `verify <id>` | 端口目录 | 通过/失败报告，失败调用的差异 | 类型差异、Unicode、浮点顺序、异常类型 |
| `enable <id>` | 已验证端口 | 源码中的标记块 | 是否 verify 后改过 Rust |
| `bench` | 已启用端口 | 原版/Rust 交错计时、A/A 对照、加速比 | 噪声是否过大；是否短函数 |
| `report` | 运行记录 | Markdown + SVG 卡片 | 是否缺少 scan 记录 |

### 3.1 scan：不要只看"最慢"

```bash
fast-anything scan -- python app.py
# 服务端/GUI：采集 30 秒代表性窗口
fast-anything scan --duration 30 -- python server.py
```

排名同时考虑"耗时"和"可移植性"（F-010）。一个占 40% 但被标记 blocked 的函数，价值不如一个占 15% 且可移植的函数。`scan` 会为 blocked 给出原因（如"uses I/O"、"not top-level"、"mutates arguments"），这些原因本身就是重构线索。

### 3.2 port：录制的是"行为契约"

```bash
fast-anything port <function-id>
```

产物（F-016、F-017）：

```text
.fast/
├── ports/<id>/
│   ├── src/lib.rs      # 待填的 Rust 桩
│   ├── Cargo.toml
│   └── TASK.md         # 语义约束、类型映射、注意事项
├── recordings.jsonl    # ≤500 条真实调用
├── holdout/            # 留出调用（0.8.8+）
├── backup/             # 源码临时改动备份
└── target/             # 共享构建缓存
```

**必做**：完整读 `TASK.md`。它列出参数类型映射、空值/异常语义、以及"不要做什么"（例如不要改原函数体、不要编辑录制文件）。

### 3.3 写 Rust：语义清单

agent 或你自己在 `src/lib.rs` 里实现时，逐项对齐（来自官方 SKILL.md）：

1. **Unicode**：Rust `chars()` 按码点，JavaScript 按 UTF-16 单元——字符串比较/截断最容易在这里错；
2. **整数范围**：溢出、负数取模、整除方向；
3. **浮点顺序**：同样公式换顺序可能差最后几位；
4. **异常**：原版抛什么类型，Rust 就返回对应错误，不要 panic；
5. **空值/缺失**：`None`、空列表、空字符串、`NaN` 的传播；
6. **性能**：借用而非克隆、预留容量、ASCII 快路径。

### 3.4 verify：失败是常态，读差异

```bash
fast-anything verify <id>
```

验证包含三部分（F-018～F-020）：

- 回放 500 条录制调用；
- 回放自动派生的边界用例（NaN、±∞、`-0.0`、非 ASCII、空输入、16× 输入等）；
- 回放留出集（每 5 条留 1 条，0.8.8+）。

失败时报告会给出具体调用与差异。**不要修改 `recordings.jsonl`**——那是契约，不是测试数据。

### 3.5 enable：换入与回滚

```bash
fast-anything enable <id>
fast-anything disable <id>
fast-anything disable --all
FAST_ANYTHING_DISABLE=1 python app.py   # 单次运行强制走原版
```

`enable` 在源码中插入 `FA_BEGIN` / `FA_END` 标记块，`disable` 按字节原样移除（F-014、F-022）。这也是为什么"不要手改标记块"——它是回滚的依据。

### 3.6 bench 与 report

```bash
fast-anything bench          # 交错运行原版/Rust，含 A/A 对照
fast-anything report         # 生成 Markdown + SVG，可贴 PR
```

`bench` 的设计比"跑三次取平均"严谨（F-029 的 Java 数字就说明了启动时间的影响）：

- 每侧先 warm-up；
- 轮转执行"原版 → 原版（A/A 对照）→ Rust"，用 A/A 估计噪声；
- 同时给墙钟与 CPU 时间；
- `--runs 5` 意味着 11 次原版 + 6 次 Rust（含 warm-up）。

**读法**：如果 A/A 对照已经显示"显著差异"，说明环境噪声太大，先别信加速比。

---

## 4. MCP 与编辑器集成

### 4.1 MCP server

```bash
claude mcp add fast-anything -- fast-anything mcp
```

8 个工具（F-007）：`fast_scan`、`fast_port`、`fast_verify`、`fast_enable`、`fast_disable`、`fast_bench`、`fast_report`、`fast_status`。适合在 Claude Code/Cursor/Codex 里让 agent 自己走完整循环。

### 4.2 插件市场

```bash
# Codex
codex plugin marketplace add EL4CTEO/fast-anything
# Claude Code
/plugin marketplace add EL4CTEO/fast-anything
/plugin install fast-anything@fast-anything
/fast-anything:fast python app.py
```

插件把 skill 与 MCP server 打包在一起（F-006、F-039）。skill 的核心是六步循环与三条"不要"：不要改原函数、不要启用未 verify 的端口、不要对 blocked 函数硬上。

---

## 5. 一个 Python 端到端示例（骨架）

假设 `app.py` 里有一个模糊去重循环，占运行时间 80%：

```python
# app.py（示意）
def levenshtein(a, b): ...          # 被外层调用
def dedupe(names, threshold=2):     # 热点外壳：顶层、纯数据、确定性
    kept = []
    for n in names:
        if all(levenshtein(n, k) > threshold for k in kept):
            kept.append(n)
    return kept

if __name__ == "__main__":
    names = load_names("names.txt")
    print(dedupe(names))
```

流程：

```bash
fast-anything doctor
fast-anything scan -- python app.py
# 选 dedupe（而不是 levenshtein）→ 因为 covered_by 优先外层
fast-anything port <dedupe-id>
# 读 TASK.md，让 agent 写 src/lib.rs
fast-anything verify <dedupe-id>
fast-anything enable <dedupe-id>
fast-anything bench
fast-anything report
```

为什么选 `dedupe` 而不是 `levenshtein`：前者只跨境一次，后者要跨境 700×700 次（F-011）。如果 `dedupe` 被标记 blocked（例如它读了全局配置），先把配置改成参数传入，再重新 scan。

---

## 6. CI 与团队落地

| 场景 | 建议 |
|---|---|
| PR 里展示收益 | `fast-anything report` 产出的 Markdown/SVG 直接贴 PR |
| 防止回归 | 在 CI 跑 `verify --all`（0.6.2+），不跑 bench（噪声大） |
| 依赖升级 | 原函数签名变化时，`port` 会提示"原版已变"，需重新录制 |
| 缓存 | CI 缓存 `.fast/target`，否则每次冷编译 |
| 安全 | 录制文件可能含真实业务数据，CI 产物需脱敏或禁止上传 |

> 注意：`bench` 不适合作为 CI 门禁——机器噪声、容器 CPU 配额都会让 A/A 对照失真。CI 只验证"行为没变"，性能验证放在固定基准机。

---

## 7. 常见失败对照表

| 现象 | 可能原因 | 处理 |
|---|---|---|
| `doctor` 报 Rust 缺失 | 只装了 CLI | 装 rustup；或先只 scan |
| scan 全是 blocked | 入口脚本主逻辑不在 main guard；函数读写全局 | 抽出纯函数/加 main guard |
| 录制条数为 0 | 负载没走到该函数 | 换代表性命令或加 `--duration` |
| verify 在非 ASCII 失败 | 字节 vs 字符比较 | 用 `chars()`，按码点处理 |
| verify 在浮点上失败 | 运算顺序/精度不同 | 对齐公式顺序，用相同类型 |
| enable 被拒 | verify 未过 / 端口更慢 / 短函数无法计时 | 看报告；必要时 `--force` 仅用于实验 |
| bench 显示"更慢" | 跨境开销大于收益 | 改移植更外层的外壳，或放弃 |
| npm 装到的版本旧 | npm 落后于 crates | `fast-anything --version` 核对，改用 cargo |
