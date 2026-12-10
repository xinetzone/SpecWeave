---
type: Concept
title: "容器路线选型决策与验收"
category: tech
status: verified
date: 2026-12-10
source: "../../../../../../projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading/concepts/10-decision-guide.md"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/concepts/05-selection-and-verification.toml"
---
# 05 选型决策与验收：哪条路径适合你

> 读完你会知道：什么时候用 PBS 镜像、uv、conda、源码编译或 manylinux，以及怎样用真实任务而不是 `python -VV` 验收。

## 5.1 路线对比

| 路线 | 最适合 | 优点 | 主要代价/风险 | 本包判断 |
|---|---|---|---|---|
| **PBS + 多阶段 Dockerfile** | agent 运行时、CI 任务、固定服务 | 预编译、有 FT/多架构、可校验 SHA-256、运行层可控 | PBS 是第三方发行物；需自己管基础镜像和重建 | **默认推荐** |
| **源码 `--disable-gil`** | 需要特定 CPython 补丁、PGO/JIT、调试或问题复现 | 编译选项可控，可精确对应源码版本 | 构建耗时、编译依赖多、维护成本高；优化参数影响基准 | 定制/研究时使用 |
| **uv 管理 Python** | 开发机、测试矩阵、项目内多版本切换 | `3.15t`/`3.15+freethreaded` 选择方便，锁与缓存完善 | 容器内仍需设计拷贝/多阶段；默认优先 GIL 构建，需显式约束 | 开发期推荐，交付期可与 PBS 结合 |
| **conda-forge** | 已有 conda 数据科学栈、需要其二进制依赖管理 | 科学计算包与环境集成成熟，可固定 `python_abi` 变体 | 频道/镜像与求解器差异；基础环境通常较大；跨平台锁需验证 | 既有 conda 工作流优先，不为“最小”硬迁 |
| **manylinux/musllinux** | 构建和审计 CPython 扩展轮子 | 自带 FT 解释器、pip/pipx/uv 与兼容工具链 | 多 Python、多架构和构建工具使其不适合最小运行时 | **构建专用，不作运行镜像** |
| **发行版包（如 Fedora）** | 已使用对应发行版、希望由发行方维护补丁 | 包管理与系统集成自然 | 本次只核实 Fedora 44 aarch64 的一个条目；其他版本/架构及 openSUSE 需另查，不能泛化 | 特定发行版部署可选 |
| **官方 `python:3.15t`** | 未来若正式提供 | 官方镜像、标签与更新流程 | 本次调研时不存在，不能按命名习惯假设 | 上线前重新查 F-002/F-004 |
| **第三方 no-GIL 应用镜像** | 镜像内应用与你的需求完全一致 | 开箱即用 | 版本、构建参数、漏洞修复、entrypoint 与许可证需独立核验 | 可作线索，不默认信任 |

## 5.2 决策树

```mermaid
flowchart TD
    Start{"目标是什么?"} --> BuildWheel["构建/发布 C 扩展轮子"]
    Start --> RunTask["运行 Python 任务或 agent"]
    Start --> DevEnv["本地开发与多版本测试"]
    BuildWheel --> Manylinux["manylinux / musllinux + cibuildwheel"]
    RunTask --> NeedCustom{"需要自定义 CPython 编译选项?"}
    NeedCustom -->|"否"| PBS["PBS FT + slim/distroless 多阶段"]
    NeedCustom -->|"是"| Source["源码 --disable-gil 构建"]
    DevEnv --> ExistingConda{"已有 conda 科学计算环境?"}
    ExistingConda -->|"是"| Conda["conda-forge FT 变体 + ABI 约束"]
    ExistingConda -->|"否"| Uv["uv 显式选择 3.15t"]
    PBS --> Deps{"依赖是否有 cp315t/abi3t 或纯 Python?"}
    Deps -->|"否"| Isolate["换包/源码适配，或继续 GIL + 多进程"]
    Deps -->|"是"| Accept["导入后验 GIL + 真实负载 + 安全/停止验收"]
```

## 5.3 先判断“是否值得用 FT”

容器化不会改变 free-threading 的收益结构。以下判断来自上游包的选型框架：

| 工作负载 | 预期 | 容器中的额外检查 |
|---|---|---|
| CPU 密集、数据可按线程分片、共享热点少 | 可能获得近线性扩展 | 给足 CPU quota；线程数按 quota 而非 `os.cpu_count()`；测合并阶段 |
| 大量小任务、共享全局 dict/计数器 | 锁与引用计数争用可能让加速比接近 1 或小于 1 | 用每线程局部结果后合并；避免共享累加器 |
| I/O 密集 Web/API | GIL 在 I/O 时本就会释放，FT 收益有限 | 不必为 no-GIL 增加 ABI 与内存成本；asyncio/线程池通常更简单 |
| 重度 C 扩展且内部已有全局锁 | 即使 GIL off，也可能不扩展 | 区分“能安装/能导入”和“真实并行” |
| 需要崩溃隔离 | 线程共享地址空间，段错误会杀整个进程 | 用多容器/多进程或更强沙箱，而不是增加线程 |

不要用本文的 1.21 粗粒度结果做容量规划（E-010）。正确做法是使用自己的输入、依赖、CPU quota 和数据分片，在同一镜像内比较 GIL 与 FT，并重复足够多次。

## 5.4 依赖验收的四个层次

| 层 | 问题 | 命令/证据 |
|---|---|---|
| L0 可安装 | 是否有 `cp315t`/`abi3t` 轮子，或可从源码构建 | `python3.15t -m pip install --only-binary=:all: <pkg>`；需要源码构建时另设 dev 阶段 |
| L1 可导入 | 所有依赖导入后进程是否仍无 GIL | 导入完整应用入口后打印 `sys._is_gil_enabled()`；记录第一个回退模块 |
| L2 结果正确 | 并发执行与串行结果是否一致，是否有竞态/死锁 | 固定随机种子、结果逐字段比较、并发压力与超时；必要时 `pytest-run-parallel`/TSAN |
| L3 可扩展 | 真实负载是否随有效 CPU 增加而改善 | 1/2/4 worker 的足够长任务、吞吐、P95/P99、峰值 RSS、GC/争用指标 |

如果某个包导入后 GIL 被重新启用，先判断它是否支持 FT。**不建议把 `PYTHON_GIL=0` 作为镜像全局默认来强行压住警告**：官方提供自动回退是为了在扩展未声明安全时保持正确性；强制关闭可能把“能启动”变成随机崩溃或数据损坏。

## 5.5 推荐的最小验收脚本

镜像自带的 `/usr/local/bin/verify_runtime.py` 只验证运行时。项目还应提供自己的 `acceptance.py`，至少执行：

1. 打印 Python、ABI、UID、cgroup CPU/memory 上限；
2. 导入应用的全部关键依赖；
3. 再次断言或记录 GIL 状态；
4. 用一小批真实输入计算，并与预期结果比较；
5. 写 `/workspace` 并读回；
6. 正常退出，让编排器记录 exit code。

容器级验收还需覆盖：

| 验收项 | 通过条件 |
|---|---|
| 镜像来源 | PBS 哈希与基础镜像 digest 已记录，构建可重复 |
| 运行身份 | `uid != 0`，无法通过 `sudo`/setuid 提权（默认无 sudo，`no-new-privileges`） |
| 根文件系统 | 只读启用；`/tmp`、home、workspace 可写且容量符合预期 |
| 资源 | CPU/memory/PID 限制出现在 inspect；峰值 RSS 未触发 OOM |
| 网络 | 默认无发布端口；离线任务可用 `--network none` |
| 控制面 | 容器内无 runtime socket；宿主 CLI 只暴露固定子命令，且外层已限制允许的名称、镜像、挂载与网络（仅靠脚本本身不构成授权） |
| 停止 | SIGTERM 后在宽限期内退出；需要清理的任务完成落盘 |
| 回收 | `stop/start/restart/exec/cp/logs/status/rm` 均按预期，卷未被误删 |
| 交付 | 文档中的版本、标签、哈希、体积与实测记录一致；未测项明确标注 |

## 5.6 何时不应使用本方案

- 你只需要运行普通 Python 3.15：使用官方 `python:3.15-slim`，不必承担 FT 的 ABI、内存与兼容成本。
- 你需要 Windows 容器：本文的 Linux PBS 资产、UID 与 cgroup 不适用，应另做 Windows 构建与验证。
- 你需要强多租户隔离：普通容器不是完整安全边界，应使用独立沙箱节点或 microVM。
- 你的核心依赖只有普通 `abi3`/`cp315` 轮子且没有适配计划：留在 GIL 构建，或采用多进程/子解释器。
- 你要的是现成 Jupyter、SSH、代码服务器和 GPU 驱动的一体化开发环境：本镜像刻意不包含这些，应使用专门开发镜像，再按需加入 FT 运行时。

---

- 上一篇 [安全边界与运维](04-security-and-operations.md)｜返回 [知识包总览](../index.md)
