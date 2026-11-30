---
okf_version: "0.2"
type: Concept
id: "fast-anything-04-language-matrix"
title: "04 语言矩阵：十种语言的绑定、profiling 与可移植边界"
category: "tech"
description: "逐语言对比 fast-anything 的支持情况：Python/Node/TS/Ruby/Java/Kotlin/Go/PHP/C/C++/C#/R 的版本要求、绑定方式、profiling 后端、可移植函数形态与已知限制。"
tags: [PyO3, napi-rs, FFI, JFR, pprof, EventPipe, Rprof, 语言支持, OKF]
status: "verified"
stale_after: "2027-05-27"
date: "2026-11-27"
last_verified: "2026-11-27"
security_level: "public"
knowledge_type: "reference"
author: "SpecWeave Agent（session sc-20261127-fast-anything-wiki）"
source: "https://github.com/EL4CTEO/fast-anything | https://github.com/EL4CTEO/fast-anything/blob/main/CHANGELOG.md"
summary: "10 行/11 项语言支持的完整对照：哪些语言有原生 Rust 绑定（PyO3/napi-rs），哪些走统一 C ABI+JSON 桥；每种语言的 profiling 手段、版本门槛、能移植的函数形态与 blocked 原因。"
generated_at: "2026-11-27T16:40:00+08:00"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/fast-anything-wiki/concepts/04-language-matrix.toml"
---

# 04 语言矩阵：十种语言的绑定、profiling 与可移植边界

> 这一篇回答：**我的语言支持吗？它怎么知道我哪个函数慢？什么样的函数能被搬走？**

---

## 1. 总表

| 语言/运行时 | 版本门槛 | 绑定方式 | Profiling 手段 | 可移植形态 |
|---|---|---|---|---|
| Python | 3.10+ | PyO3（原生） | 注入 runner/sitecustomize；支持 `uv run`/`poetry run` | 模块级函数、不依赖 `cls` 的 `@staticmethod`/`@classmethod`、dataclass、NamedTuple、数值 NumPy 数组 |
| JavaScript/TypeScript | Node 22+ / Bun / Deno 2+ | napi-rs（原生） | recorder + worker hook；支持 worker_threads | 顶层函数、`static` 方法、CommonJS/ESM 导出；主逻辑在 `import.meta.main`/`require.main` 下 |
| Ruby | 3.3+ | C ABI + JSON（Fiddle） | 注入 recorder | 顶层方法；支持 `*rest`/关键字参数 |
| Java | 22+ | C bridge（FFM API） | JFR（Flight Recorder） | `static` 方法；Maven/Gradle 工程 |
| Kotlin/JVM | JDK 22+ | 复用 Java bridge | 同 Java | 顶层函数、object/companion 成员、扩展函数 |
| Go | 1.22+ | C bridge（dlopen/Windows loader，cgo） | pprof | 普通函数；支持变参、`(T, error)` 返回 |
| PHP | 8.1+ | C bridge（FFI 扩展） | 逐函数计时器 + tokenizer 解析 | 函数与 `static` 方法；需 `extension=ffi` |
| C / C++ | gcc/clang/Intel oneAPI | C bridge（LoadLibrary/dlopen）；C 另有 typed 入口 | 自建 profiler（一次运行） | 自由函数、`static` 方法；C++ 支持 `std::string`/`vector`/`array`/`map`/`pair` |
| C# / .NET | .NET 8+ | C bridge（NativeLibrary） | EventPipe（无需安装） | `static` 方法；数字/字符串/数组/列表/字符串键字典 |
| R | 4.0+ | C bridge（`.C()`） | Rprof（无需额外包/头文件） | 顶层函数 |

> **"10 还是 11"（F-041）**：README 表是 10 行；把 JavaScript 与 TypeScript 拆开计为 11 项。源文写"11 种语言"属于计数口径差异，不是错误。

## 2. 两条技术路线

```mermaid
flowchart TD
    A["fast-anything 端口"] --> B["原生绑定路线"]
    A --> C["统一 C 桥路线"]
    B --> B1["Python: PyO3"]
    B --> B2["Node/TS: napi-rs"]
    C --> C1["一个 C 入口<br/>收/返 JSON"]
    C1 --> C2["Ruby: Fiddle"]
    C1 --> C3["Java/Kotlin: FFM API"]
    C1 --> C4["Go: cgo/dlopen"]
    C1 --> C5["PHP: FFI"]
    C1 --> C6["C#: NativeLibrary"]
    C1 --> C7["R: .C()"]
    C1 --> C8["C/C++: 直接调用"]
```

### 2.1 原生绑定（Python/Node）

PyO3 与 napi-rs 直接生成对应运行时的扩展模块，类型转换在编译期确定，性能最好。代价是：

- 需要匹配 Python ABI / Node ABI；
- 每个端口仍是一个独立 crate，但共享 `.fast/target` 缓存。

### 2.2 统一 C 桥（其余语言）

所有"能调 C"的语言共用同一条桥：**一个 C 入口，参数与返回值用 JSON 序列化**（F-012）。好处是：

- 新语言支持成本极低，不需要为每种语言写类型转换；
- 端口就是一个普通 Rust 动态库 + 一个 `extern "C"` 函数。

代价是：

- 每次调用有 JSON 序列化开销；
- 因此"短函数"更容易被判定为"不值得"（F-023）；
- C/C++ 例外：C 端口有 typed 入口，直接传原参数，避免 JSON 开销（F-013）。

## 3. 各语言的 profiling 细节

| 语言 | 机制 | 实践提示 |
|---|---|---|
| Python | 运行时注入（`sitecustomize`/runner）；支持 `uv run`、`poetry run` | 多进程 `Pool` 的 worker 也会被采集（0.8.0+） |
| Node/TS | recorder 注入 + worker hook | Bun/Deno 需对应启动命令；ESM/CJS 都支持 |
| Ruby | recorder 注入 | 3.3+；方法参数形态在 0.7.x 逐步补齐 |
| Java | JFR 采样 + javac parser | Maven/Gradle 均可；Gradle 关闭 daemon |
| Kotlin | 复用 Java 桥 | 源码在 `src/main/kotlin`；支持表达式体函数 |
| Go | pprof | bench 用预编译二进制，避免把编译时间算进去 |
| PHP | 逐函数计时器 + tokenizer | 必须启用 FFI 扩展；支持 braced namespace |
| C/C++ | 自建 profiler，跑一次采集 | 用 `clang -O2 main.c lib.c` 形式；SYCL 只采集 host 函数 |
| C# | EventPipe | 支持 async/lambda/local function 归并到宿主方法；`scan --duration 30` 可停 GUI/服务 |
| R | Rprof | 无需额外包或 R 头文件 |

## 4. 什么样的函数能搬走

### 4.1 三条硬条件（F-034）

1. **顶层**：不是实例方法、不是闭包、不是 lambda；
2. **确定性**：同输入必同输出，不读时间/随机/环境；
3. **纯数据**：参数与返回值是数字、字符串、列表、字典、typed array 等可直接序列化的值。

### 4.2 入口脚本的例外

如果函数在入口脚本里，但主逻辑位于 main guard 下，也可以移植：

- Python：`if __name__ == "__main__":`
- Ruby：`if __FILE__ == $0`
- Node：`if (import.meta.main)` / `if (require.main === module)`

### 4.3 明确 blocked 的形态（F-036）

| 形态 | 原因 | 处理 |
|---|---|---|
| 实例方法 | 依赖 `self` 状态 | 把用到的字段提成参数，抽成纯函数 |
| 闭包/lambda | 捕获外部变量 | 显式传参 |
| 文件/网络/DB I/O | 不可回放 | 拆分 I/O 与纯计算 |
| 随机数/时间 | 非确定性 | 注入种子/时间参数 |
| 全局/环境变量 | 隐式状态 | 改为参数或配置对象 |
| 原地修改参数 | 端口只返回值 | 改为返回新值，或放弃移植 |

`scan` 会给出每个 blocked 的具体原因；这些原因通常就是下一步重构的清单。

## 5. 平台与运行时坑

| 场景 | 坑 | 规避 |
|---|---|---|
| Windows + Intel oneAPI | 链接器环境未初始化 | 在跑过 `setvars.bat` 的 shell 里执行 |
| PHP | 默认没开 FFI | `php.ini` 加 `extension=ffi` |
| C# GUI/服务 | 不会自己退出 | `scan --duration 30` |
| Go | 把编译时间算进基准 | bench 用预编译二进制 |
| Java | JVM 启动时间淹没函数收益 | 看"函数级 11×"而非整应用 3× |
| Node | 多 worker 录制丢失 | 0.8.x 已支持 worker_threads，仍需确认版本 |
| R | 包/头文件依赖 | 官方走 base R，无需额外安装 |

## 6. 选型建议

- **Python/Node 项目**：优先，原生绑定 + 生态成熟，收益最直观。
- **Java/Kotlin/Go/C#**：可用，但先确认"函数耗时远大于跨境开销"，否则会被"太短不启用"挡住。
- **Ruby/PHP/R**：适合顶层纯函数批处理；Web 框架里的方法多半 blocked。
- **C/C++**：更像"用 Rust 重写某个热点库"，收益取决于边界设计；typed 入口能减少开销。
- **多语言混合项目**：按"调用边界最少"的语言入手，不要同时开多个战场。
