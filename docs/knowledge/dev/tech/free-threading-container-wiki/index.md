---
okf_version: "0.2"
type: Reference
id: "free-threading-container-wiki"
title: "Python 3.15t no-GIL 最小容器与 Agent 管理指南"
category: "tech"
description: "从现有 free-threading 知识包出发，核验 Python 3.15.3、官方容器镜像缺口、PBS 预编译运行时、Docker/Podman 双入口、最小镜像裁剪、非 root 只读沙箱与 agent 生命周期管理。"
tags: [python315t, free-threading, no-gil, docker, podman, distroless, agent-sandbox, OKF]
date: "2026-12-10"
last_updated: "2026-12-10"
status: "verified"
stale_after: 2027-06-10
author: "SpecWeave Agent（方法论编排 session sc-20261210-free-threading-containers）"
summary: "采集 35 条编号事实（外部/上游锚点）与 12 条本机实测证据，形成 3 条四元组洞察和 1 个“运行时与控制面分离”的可迁移模式。两档参考镜像在 Podman 5.7.1/linux-amd64 完成 GIL、pip、SSL、SQLite、只读根、资源限制、exec/cp 与停止回归；未验证 Docker Engine、arm64 与真实业务加速，另附 24 项 PLANNED 测试计划。"
security_level: "public"
knowledge_type: "procedural+conceptual"
validation_status: "verified"
reuse_count: "0"
integrity: "unchecked"
source: "https://docs.python.org/3.15/ | https://github.com/astral-sh/python-build-standalone/releases/tag/20261208 | https://github.com/docker-library/python | 本地只读知识包 projects/awesome-okf-xs/doc/bundles/jishu/python/free-threading（事实冻结于 2026-12-05）"
x-toml-ref: "../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/index.toml"
---
# Python 3.15t no-GIL 最小容器与 Agent 管理指南

> **一句话结论**：截至 2026-12-10，不能把 `python:3.15t` 当作已经存在的官方 Docker 镜像直接使用；可复现的短路径是 **PBS free-threaded 预编译包 + Debian slim 或 distroless 运行阶段**。对 agent 最稳妥的形态是“容器内只运行 Python 任务，宿主机侧通过 Docker/Podman CLI 管理”，不要把容器 socket 挂进沙箱。

- **编排 session**：`sc-20261210-free-threading-containers`
- **场景与链路**：场景 4 知识沉淀，`R→I→E→V`；C（提交）等待用户另行授权
- **调研时点**：2026-12-10（Asia/Shanghai）；上游知识包事实冻结于其生成日 2026-12-05
- **实测环境**：Podman 5.7.1，WSL `podman-machine-default`，linux/amd64；Python 3.15.3；16 个可见 CPU，未设置 CPU quota 的探针仅用于识别环境，不作为性能结论
- **证据分工**：F-001～F-035 为官方文档、注册表 API、发行资产、上游知识包事实或明确标注的构建日志事实；E-001～E-012 为本机一次性实测摘要。二者分开编号，体积均为本地未压缩镜像大小，不是 Registry 压缩拉取量

## 0. 快速导航

| 我想…… | 阅读 |
|---|---|
| 先确认 `3.15t`、`no-GIL`、官方镜像和“最小”到底指什么 | [01 现状与术语](concepts/01-landscape-and-terms.md) |
| 直接构建并运行一个可用容器 | [02 最小镜像构建](concepts/02-minimal-image-build.md) |
| 让 agent 创建、执行、复制文件、看状态、停止和删除 | [03 Agent 管理接口](concepts/03-agent-container-management.md) |
| 控制权限、资源、网络、数据持久化和故障排查 | [04 安全边界与运维](concepts/04-security-and-operations.md) |
| 在源码编译、uv、conda、manylinux、Alpine 之间选型 | [05 选型决策与验收](concepts/05-selection-and-verification.md) |
| 核查事实、URL、哈希与采集缺口 | [信源台账](references/source-inventory.md) · [实测记录](references/local-validation.md) |
| 验证 Docker、arm64、rootless、真实依赖/性能、GPU 等未覆盖场景 | [未验证场景测试计划](references/unverified-scenarios-test-plan.md) · [2026-12-10 执行报告](references/test-execution-20261210.md) |
| 查看对抗审查如何修正镜像默认值与文档口径 | [V 审查记录](references/adversarial-review.md) |

**可直接使用的配套文件**：{download}`Containerfile <examples/Containerfile>` · {download}`compose.yaml <examples/compose.yaml>` · {download}`agent_container.py <examples/agent_container.py>` · {download}`verify_runtime.py <examples/verify_runtime.py>` · {download}`agent-entrypoint.py <examples/agent-entrypoint.py>`

## 1. R 阶段：客观事实

> G1 口径：以下每条只陈述可复核记录。涉及上游包的机制与性能数字，只作为该包已登记事实的锚点，不在本包重新证明；因果解释放在 I 阶段。

### 1.1 A 组：版本、ABI 与现有知识边界（F-001～F-010）

| 编号 | 事实 | 来源 |
|---|---|---|
| F-001 | Python 官方 FTP 的 3.15.3 目录于 2026-12-08 发布，包含 `Python-3.15.3.tar.xz`（26,246,652 字节）等源文件 | [S01] |
| F-002 | `docker-library/python` 的 `versions.json` 在本次读取时列出 `3.15` → `3.15.3`，变体为 trixie、slim-trixie、bookworm、slim-bookworm、alpine3.25、alpine3.24 与 Windows；没有 `t`/free-threaded 变体键 | [S02] |
| F-003 | Docker Hub `library/python` 标签查询 `name=3.15t&page_size=100` 返回 `count=0`；该结果只证明查询时无匹配标签，不排除其他命名或第三方镜像 | [S03] |
| F-004 | `docker-library/python#1082` “Provide 3.13t & 3.14t images” 于 2025-10-06 创建；本次通过 GitHub API 读取时仍为 `open`，共 11 条评论，最后更新 2026-11-14 | [S04] |
| F-005 | 维护者在 #1082 中给出的顾虑包括构建矩阵大、编译重，以及只支持部分架构/发行版会产生维护与解释成本；评论同时讨论了 `t` 后缀与 ABI 差异 | [S04] |
| F-006 | Python 3.15 文档推荐用 `sysconfig.get_config_var("Py_GIL_DISABLED") == 1` 判断构建是否支持 free threading；`sys._is_gil_enabled()` 表示当前进程的 GIL 是否实际关闭 | [S05] |
| F-007 | 同一官方文档记载：导入未显式声明支持 free threading 的 C-API 扩展时，GIL 可能自动启用并打印警告 | [S05] |
| F-008 | 3.15 命令行文档记载：`PYTHON_GIL=1` 强制开 GIL，`PYTHON_GIL=0` 强制关 GIL；`-X gil` 优先于该环境变量 | [S06] |
| F-009 | 上游 free-threading 知识包记录：FT 扩展 ABI 使用 `cp315t`；3.15 的 `abi3t`/`abi3.abi3t` 用于降低稳定 ABI 轮子数量，`PYTHON_GIL` 开关不会把 FT ABI 变为普通 `cp315` ABI | [K-001][K-002] |
| F-010 | 上游包的性能与内存口径为：3.15 官方文档单线程平均开销约 1%（macOS aarch64）至 8%（x86-64 Linux），PEP 779 评估内存约 +15～20%；这些数字有版本、平台与基准套件边界，不是容器业务的保证值 | [K-003] |

### 1.2 B 组：预编译发行物与容器路径（F-011～F-023）

| 编号 | 事实 | 来源 |
|---|---|---|
| F-011 | Astral `python-build-standalone` 最新 release 在本次查询时为 `20261208`；release notes 写明 CPython 3.15.2 → 3.15.3 | [S07][S08] |
| F-012 | 该 release 提供 `cpython-3.15.3+20261208-x86_64-unknown-linux-gnu-freethreaded-install_only_stripped.tar.gz`，API 记录大小 33,745,361 字节，SHA-256 为 `80e9b4d261f89bc150a1f812f2bff52fe4730ed8624c7b50f0b2a65e85545163` | [S08] |
| F-013 | 同 release 提供 `cpython-3.15.3+20261208-aarch64-unknown-linux-gnu-freethreaded-install_only_stripped.tar.gz`，API 记录大小 28,924,896 字节，SHA-256 为 `a1fd0956063c19bc34ce9e01ff96d1e948e3bd651d3230d696c119a6025eaffa` | [S08] |
| F-014 | PBS 文档说明：`install_only` 面向不需要构建产物的使用者；`install_only_stripped` 去掉调试符号，下载与磁盘占用更小；3.13+ 的 FT 资产名含 `freethreaded` | [S09] |
| F-015 | PBS 文档说明：GNU 发行物大多数目标最低 glibc 2.17；musl 发行物默认动态链接并要求系统存在 musl C 库；全静态 musl 构建不能加载动态 Python 扩展，且不作为 `install_only`/`install_only_stripped` 提供 | [S09] |
| F-016 | uv 文档说明：Python 3.14+ 允许发现并使用 FT 解释器，GIL 版本仍优先；可用 `3.13t`、`3.13+freethreaded` 显式指定，项目可用 `+gil` 要求 GIL 变体 | [S10] |
| F-017 | uv 官方 Docker 集成文档列出 `ghcr.io/astral-sh/uv:python3.15-trixie-slim` 等镜像，但该页面列出的是 uv 与常规 Python 组合，不构成 `3.15t` 镜像声明 | [S11] |
| F-018 | 社区 free-threading 安装指南的 “Use containers” 一节指向 `quay.io/pypa/manylinux_2_28_...`、`manylinux2014_...`、`musllinux_1_1/1_2_...`，并写明这些镜像提供 `python3.14t`、pip、pipx、uv | [S12] |
| F-019 | `manylinux` 镜像的目标是 Python 轮子构建；其工具链和多 Python 版本使其不适合直接当作最小 agent 运行时 | [S12][S13] |
| F-020 | RPM Find 的 Fedora 44 aarch64 页面记录了 `python3.15-freethreading-libs-3.15.2-1.fc44`；这只证明该条目存在，不代表所有 Fedora 版本、架构或 openSUSE 均已提供。发行版包名、补丁与可用版本需逐发行版核查 | [S14] |
| F-021 | 本次未找到可核验的官方 `python:3.15t` 标签；NVIDIA distroless Python 搜索结果只证明存在 3.15 常规发行镜像，未证明其为 FT 构建，故不纳入推荐 | [S02][S03][S15] |
| F-022 | 从 CPython 源码构建 FT 的官方配置为 `./configure --disable-gil`；构建依赖、优化与耗时由目标平台和是否启用 PGO 决定 | [K-004] |
| F-023 | `ghcr.io/distroless/cc-debian13:nonroot` 的 OCI index 提供 amd64/arm64 等平台；`nonroot` 变体面向非 root 运行，不含 Debian shell/包管理器 | [S16] |

### 1.3 C 组：agent 管理与安全边界（F-024～F-031）

| 编号 | 事实 | 来源 |
|---|---|---|
| F-024 | Docker 官方安全文档指出，只有受信任用户才能控制 Docker daemon；容器与宿主目录共享可不限制容器访问权，甚至可共享宿主根文件系统 | [S17] |
| F-025 | OWASP Docker Security Cheat Sheet 明确建议不要把 Docker daemon socket 暴露给容器，并将访问该 socket 描述为等同宿主无限制 root 访问 | [S18] |
| F-026 | Podman `run` 文档说明容器有独立文件系统、网络与进程树；`--read-only`、`--cap-drop`、`--security-opt`、`--memory`、`--cpus`、`--pids-limit`、`--tmpfs`、`-v` 是可直接使用的隔离与资源配置选项 | [S19] |
| F-027 | 本次 Podman 构建的 OCI 输出实际包含 `HEALTHCHECK is not supported for OCI image format and will be ignored. Must use docker format`；这是特定版本/格式的构建日志事实，不是所有 Podman 版本的普遍承诺 | [S22] |
| F-028 | Docker 与 Podman 都提供 `run/start/stop/restart/exec/cp/logs/inspect/ps/rm` 等相近命令，但机器连接、rootless 配置、compose 实现和 Windows/WSL 路径解析存在差异 | [S19][S20] |
| F-029 | 本参考入口在无参数时注册 SIGTERM/SIGINT 处理器，有子命令时 `execvp` 替换自身；管理 CLI 的 `run` 与 compose 配置均启用 init。早期 `sleep infinity` 停止超时与新入口结果见 E-008/E-009，僵尸进程回收效果未单独做故障注入测试 | [S19] |
| F-030 | pip 官方文档说明 `--user` 安装到平台的 Python 用户目录（通常为 `~/.local/`），具体位置由 `site.USER_BASE` 决定；本镜像据此保证 `HOME`、`PYTHONUSERBASE` 与 `PATH` 一致，并给用户目录可写挂载。E-005 只实测了显式 `--user` 安装，未验证省略该参数时的自动选择行为 | [S23][S24] |
| F-031 | 只读根文件系统不自动让命名卷、bind mount 或 tmpfs 变为只读；需要分别声明挂载与权限，bind mount 的宿主 UID 权限仍由宿主机文件系统决定 | [S19][E-007] |

### 1.4 D 组：跨包锚点与时效（F-032～F-035）

| 编号 | 事实 | 来源 |
|---|---|---|
| F-032 | 上游包共有 17 个内容文档（11 概念 + 4 示例 + 2 参考），本次已全部通读；其 `index.md` 与 `log.md` 记录的初始版本日期为 2026-12-05 | [K-005] |
| F-033 | 上游包记录的 3.15 生态事实包括：FT 构建不能直接使用普通 `abi3.so`；3.15 起改为 `abi3t`/`abi3.abi3t`；纯 Python 包可直接运行，但不证明业务并发逻辑正确 | [K-006] |
| F-034 | 上游包建议用 `sys._is_gil_enabled()` 与逐模块导入定位 GIL 回退，并区分“有轮子、能导入、真并行”三层兼容性 | [K-007] |
| F-035 | 本仓 `projects/AGENTS.md` 将 `projects/awesome-okf-xs/` 标为子项目，SpecWeave 主仓不直接修改其内部文件；故本指南落在主仓 `docs/knowledge/`，只链接上游包，不回写其计数或索引 | [S21] |

### 1.5 E 组：本机实测（E-001～E-012）

> 环境不是对照基准实验室：WSL 虚拟机、共享 CPU、Podman root 连接、镜像构建时网络均会影响结果。完整命令与原始摘要见[实测记录](references/local-validation.md)。

| 编号 | 实测事实 |
|---|---|
| E-001 | 最终 Containerfile 构建的 `localhost/py315t-agent:3.15.3-slim` 本地镜像大小为 169,822,298 字节；旧版未裁剪 slim 为 185,449,197 字节，首次使用的 Debian 底座为 81,265,866 字节 |
| E-002 | 最终 `localhost/py315t-agent:3.15.3-distroless` 本地镜像大小为 117,726,091 字节；两者差异包含 Debian shell/包管理等运行层，不能直接等同于压缩层下载量 |
| E-003 | 两版均报告 Python `3.15.3 free-threading build (main, Dec 8 2026 ...) [Clang 23.1.3]`、`Py_GIL_DISABLED=True`、`gil_enabled=False`、`EXT_SUFFIX=.cpython-315t-x86_64-linux-gnu.so`、UID 65532 |
| E-004 | 两版均可导入并运行 `ssl`（OpenSSL 3.5.10）、`sqlite3`（3.55.0）、`ctypes`、`hashlib`、`asyncio`、`concurrent.futures`；删除 Tcl/Tk、IDLE、terminfo 后未覆盖这些模块 |
| E-005 | 两版均以非 root 用户成功执行 `pip install --user --only-binary=:all: packaging==26.4`，pip 26.3 可用；distroless 出现 `Cannot read termcap database; using dumb terminal settings.`，安装成功 |
| E-006 | 两版均在 `--read-only --cap-drop ALL --security-opt no-new-privileges --cpus=2 --memory=1g --pids-limit=256` 下启动；inspect 显示对应 CPU、内存、PID 限制生效 |
| E-007 | 命名卷挂载到 `/workspace` 后，容器内 UID 65532 可写；`podman cp` 双向传输成功；容器重启后可再次 exec 并写文件 |
| E-008 | 使用信号友好入口后，slim 的一次 `podman stop --time 10` 实测约 1.867 秒，distroless 约 3.185 秒；未出现 10 秒超时后 SIGKILL |
| E-009 | 早期 `CMD ["sleep", "infinity"]` 版本在停止时出现 `StopSignal SIGTERM failed ... resorting to SIGKILL`；该行为是本参考入口替换的直接复现依据 |
| E-010 | 一次 1 线程/4 线程粗粒度脚本得到 0.058 秒与 0.048 秒、名义比值 1.21；任务过短且受调度影响，本包不把它作为 FT 并行收益证据，也不写入性能推荐模型 |
| E-011 | 最终 Containerfile 的 amd64 构建、PBS SHA-256 校验与两档探针均通过；arm64 分支未在目标机执行。一次中间回归命令因 PowerShell 提前展开 bash 变量而收到空镜像名，改用直接命令后完成，不属于镜像缺陷 |
| E-012 | Podman 对 OCI 镜像内 `HEALTHCHECK` 给出忽略警告；健康检查因此移到 compose/编排层或由外部显式执行 |

## 2. I 阶段：三条洞察

### I-1　“官方没有镜像”不等于“必须从源码编译”

- **陈述**：最小落地路径已经从“编译 CPython”转向“校验并解包独立预编译 FT 发行物”；源码编译更适合需要特定补丁、PGO、JIT 或调试能力的场景。
- **证据**：F-002～F-005、F-011～F-015、F-022、E-003。
- **反常识**：看到官方 Python 镜像没有 `t` 标签，容易得出“只能花十几分钟编译”的结论；实际上 PBS 已提供带 SHA-256、覆盖 x86_64/aarch64 与 glibc/musl 的 `install_only_stripped` 资产。
- **行动**：先用 PBS 固定版本做运行时；只有需要自定义编译选项时才进入源码构建。升级时同时更新 `PYTHON_VERSION`、`PBS_RELEASE` 和对应架构哈希，并重新跑验证脚本。

### I-2　“最小镜像”有两个互相冲突的目标：体积与可运维性

- **陈述**：distroless 更小，但 agent 排障通常需要 shell、基础工具和可安装编译依赖的灵活性；slim 多出的约 52 MB 买的是可进入、可诊断、可扩展的用户体验。
- **证据**：F-023、E-001、E-002、E-004、E-005。
- **反常识**：把“最小”理解成镜像层数最少或基础镜像最小，会漏掉 Python 标准库、共享扩展、CA 证书与 pip 用户目录；反过来，保留编译工具链又会让运行层多出数百 MB。
- **行动**：默认 slim 给通用 agent；只运行固定、已测试任务且通过 exec 调 Python 时选 distroless。构建阶段保留 curl/编译工具，最终阶段只复制 `/opt/python`，不要把 `-dev` 包和编译器带进运行层。

### I-3　agent 容器管理的关键不是 Dockerfile，而是控制面边界

- **陈述**：让 agent 用宿主 CLI 在容器外管理生命周期，比把容器 CLI/socket 装进每个容器更安全、更易移植；容器内应以非 root、只读根、独立卷和资源上限运行任务。
- **证据**：F-024～F-031、E-006～E-009。
- **反常识**：“在容器里再装 Docker/Podman 才能管理容器”看似方便，实际上把宿主控制面交给任务代码；`--privileged` 或 socket 挂载会抵消大部分沙箱收益。
- **行动**：使用本包的宿主侧 `agent_container.py` 作为子命令适配器，或由编排系统提供带授权的白名单 RPC；**该脚本本身不限制镜像、宿主路径、网络或容器名，不可直接当作多租户授权边界**。生产控制面必须另固定允许的名称、镜像、挂载、CPU/内存/PID 与网络策略。需要构建镜像时在独立构建任务中进行，不给运行 agent 宿主 socket。

## 3. E 阶段：可迁移模式

### 模式：运行时与控制面分离（L1-draft）

**一句话**：把“执行不可信任务的最小运行时”和“决定创建、停止、复制、删除的宿主控制面”拆成两个权限域，再用窄接口连接。

| 要素 | 内容 |
|---|---|
| **适用于** | agent 需要批量启动/回收 Python 任务容器；需要 Docker 与 Podman 双入口；需要文件交换、资源限额和审计 |
| **不适用于** | 单机一次性可信脚本；必须构建/运行嵌套容器的 CI worker；已有 Kubernetes/沙箱控制面并提供等价隔离与授权的平台 |
| **核心步骤** | ① 固定解释器版本、发行物哈希和基础镜像来源；② 多阶段构建，最终层只含运行时；③ 以非 root、只读根、独立 `/tmp` 与用户卷启动；④ 在宿主侧用参数数组调用运行时 CLI；⑤ 用 `verify_runtime.py` 验收构建、GIL 与 ABI；⑥ 用 `status/logs` 观测，用 `stop/rm` 回收，数据卷单独清理 |
| **检验标准** | 探针同时满足 `Py_GIL_DISABLED=1` 与 `_is_gil_enabled() is False`；容器 UID 非 0；只读根下任务卷和 home 可写；CPU/内存/PID 限制可见；停止不在 10 秒后被 SIGKILL；宿主未向容器暴露 socket |
| **反模式** | ① 为方便把 `/var/run/docker.sock` 挂进容器；② 全局 `PYTHON_GIL=0` 覆盖不兼容扩展的安全回退；③ 以 `python:3.15t` 为当然存在的官方标签；④ 把 `sleep infinity` 当 PID 1 且不处理 SIGTERM；⑤ 只验证 `python -VV`，不验证当前 GIL、依赖导入、写入与停止；⑥ 用 `os.system(f"docker exec {user_input}")` 拼接 shell 命令 |
| **跨域迁移** | 同一结构可用于 Node.js/Go 任务沙箱：最小语言运行时不变，宿主控制面只暴露经授权的白名单操作；也可迁移到 CI runner，将“构建权限”和“测试执行权限”分到不同任务与凭证域 |
| **成熟度** | L1-draft：有本机构建与生命周期案例，以及 Docker/Podman 官方文档支撑；尚缺第二个独立环境、Docker Engine 与真实 agent 集成验证。满足“第二平台复现 + 至少一个真实 agent 任务 + 审查问题关闭”后可升 L1 |

## 4. V 阶段摘要

完整记录见 [V 审查记录](references/adversarial-review.md)：覆盖魔鬼代言人、新人、老板、未来四视角，形成 9 条具体意见；初稿中的 `PYTHON_GIL=0`、arm64 表述、镜像体积口径、stop 行为、home 卷与 Docker 验证边界均被修正或显式降级。

## 5. 质量门与限制

| 门 | 结果 |
|---|---|
| G1 事实可溯源 | PASS（F-001～F-035；E-001～E-012 单列） |
| G2 洞察四元组 | PASS（I-1～I-3） |
| G3 模式可迁移 | PASS（运行时与控制面分离，L1-draft；6 条反模式） |
| V 门 | PASS（4 视角，9 条意见，全部采纳或部分采纳并登记） |
| G4 原子化与导航 | PASS（12 个 Markdown、12 个 TOML、5 个 examples；链接/Mermaid/UTF-8/编号对账通过；Sphinx dummy 成功且本包无 WARNING，整站既有警告另计） |

(support-matrix)=
### 5.1 本轮支持矩阵（2026-12-10）

| 目标/形态 | 当前声明 | 边界 |
|---|---|---|
| linux/amd64 GNU slim/distroless + WSL root Podman 5.7.1 | 局部验证 | 运行时、样本依赖与主要运维路径有证据；真实应用、完整负向路径、漏洞处置与生产验收未完成 |
| rootless Podman（WSL UID 1000） | 局部验证 | 镜像运行、命名卷与隔离 bind 写入通过；CPU/内存 cgroup 限制未验证，不承诺与 rootful 等价 |
| linux/amd64 动态 musl（Alpine 3.23 测试衍生镜像） | 限定 PASS | 仅 Python 3.15.3 FT、CA/pip、SSL/SQLite 与 numpy 2.5.5 musllinux；不是默认 GNU examples 镜像，其他依赖未验收 |
| 全静态 musl | **不支持，明确排除** | 不能按本方案加载动态 Python 扩展，且不属于 PBS `install_only`/`install_only_stripped` 资产；不再列为“待测后默认支持” |
| Docker Engine/Desktop、Windows 原生 Podman、arm64 | 未验证/BLOCKED | 不得宣称支持；需在目标环境执行 B 组用例 |
| Windows 容器、远程多租户控制面 | 范围外/NOT-APPLICABLE | 当前指南与参考 CLI 不提供这些实现 |
| NVIDIA GPU/torch CUDA | 仅设备透传通过 | torch 缺 CUDA 运行库，框架导入、数值一致性与显存压力未验收 |

完整逐用例状态见 [2026-12-10 测试执行报告](references/test-execution-20261210.md)。矩阵中的“限定 PASS”只覆盖所列范围，不等于整包或生产认证。

**局限声明**：

1. 本包没有修改或重新发布 awesome-okf-xs 子模块；上游机制细节请以其原文为准。
2. 本机主要验证 linux/amd64 + WSL root Podman（含最终 CLI 生命周期），rootless 与动态 musl 仅有上表所列的局部/限定证据；Docker Engine/Compose、Windows 原生 Podman、arm64、Windows 容器、完整 GPU/CUDA 与真实业务依赖仍未完成。对应步骤与发布门槛见[未验证场景测试计划](references/unverified-scenarios-test-plan.md)。
3. 镜像体积是本地 `podman image inspect` 的未压缩字节数；不同存储驱动、层共享和 Registry 压缩会给出不同数字。
4. PBS 是 Astral 维护的第三方 CPython 发行物，不是 python.org 官方 Linux 二进制；生产环境仍需自行评估供应链、许可证、CVE 重建与升级节奏。
5. 参考镜像删除 Tcl/Tk、IDLE、turtledemo 和 terminfo；需要 tkinter、交互式 REPL 历史/颜色或相关标准库演示的用户应恢复这些目录。未删除 `ensurepip` 与 pip。
6. 复查触发器：官方 `docker-library/python` 出现 FT 变体、Python 3.15 新补丁、PBS release 资产改名、PEP 803/805/809 有新决议，或需要在 Docker/arm64 上部署时。

```{toctree}
:maxdepth: 1
:hidden:

concepts/01-landscape-and-terms
concepts/02-minimal-image-build
concepts/03-agent-container-management
concepts/04-security-and-operations
concepts/05-selection-and-verification
references/source-inventory
references/local-validation
references/unverified-scenarios-test-plan
references/test-execution-20261210
references/adversarial-review
log
```
