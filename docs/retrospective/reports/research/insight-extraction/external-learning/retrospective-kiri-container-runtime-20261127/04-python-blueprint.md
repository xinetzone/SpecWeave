---
type: Report
id: "retrospective-kiri-container-runtime-20261127-python-blueprint"
title: "F+方案：用 Python 实现 Kiri 式运行时的蓝图"
source: "https://github.com/libracoder/kiri | https://docs.runkiri.com | https://runkiri.com/container-runtime/"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-kiri-container-runtime-20261127/04-python-blueprint.toml"
---
# F+方案：用 Python 实现 Kiri 式运行时的蓝图

## 0. 结论先行

Python 能复刻 Kiri 的**控制面**与**单跳执行模型**，不能复刻它的**体积与启动下界**。可落地的方案是 `pyctr`：一个单进程 Python 引擎，讲 Docker Engine API 子集，自己拉镜像、解层、拼 overlay、`clone3` 进命名空间并 `exec`，每容器零常驻 supervisor。

- 值得做：教学/研究原型、CI 轻量沙箱、内部开发环境、协议兼容层练手。
- 不值得做：生产多租户、替代 Docker Desktop、追求 10 MB/2.5 ms。
- 一句话取舍：**用 Python 买开发速度与可读性，放弃体积与毫秒级启动；把"单跳 + API 兼容 + 零 shim"作为真正的目标。**

## 1. 目标与非目标

| 类型 | 内容 |
|---|---|
| 目标 G1 | `docker create/start/wait/logs/ps/rm` 零改动可用（官方 CLI） |
| 目标 G2 | 镜像已缓存时，`run --rm alpine true` 端到端 ≤ 400 ms，API p50 ≤ 100 ms |
| 目标 G3 | 每容器常驻用户态进程 = 0（只有容器自身 PID 1） |
| 目标 G4 | 内存/CPU/pids 限额经 cgroup v2 生效 |
| 目标 G5 | 代码 ≤ 1500 行，单测可在任意 OS 运行 |
| 非目标 N1 | 10 MB guest 内核、<1 MB PID 1 |
| 非目标 N2 | macOS/Windows 原生支持（需 VM，超出范围） |
| 非目标 N3 | 多租户强隔离、生产级 seccomp 白名单 |
| 非目标 N4 | Compose/buildx/网络插件全兼容 |

## 2. 第一性原理：六条公理

| 公理 | 内容 | 对方案的约束 |
|---|---|---|
| A1 | 容器 = 进程 + 命名空间视图 + cgroup 配额 + rootfs + 安全标签 | 五件事都可由 Python 调 libc 完成 |
| A2 | 镜像 = 摘要寻址的层 tar + 配置 JSON，层顺序即覆盖顺序 | 不需要"安装"，只需按序解包 + overlay |
| A3 | `docker` CLI 是 Engine API 的 HTTP 客户端 | 兼容性 = API 子集，不是 CLI 重写 |
| A4 | 启动成本 ≈ 进程数 × 进程创建 + IPC 次数 + 同步 IO | 每减少一层就少一次 fork/grpc |
| A5 | 常驻成本 ≈ 每容器用户态进程内存之和 | 去掉 shim 后稳态成本趋近 0 |
| A6 | 语言运行时决定体积/延迟下界，架构决定可达上界 | Python 下界 8–15 MB、20–50 ms；架构仍可做到单跳 |

由 A6 直接得到两条硬边界：`10 MB 内核` 是内核构建问题，`900 KB PID 1` 是静态二进制问题，二者与 Python 无关；`2.5 ms` 是"无解释器启动 + 无 GC + 无 HTTP 框架"的结果，Python 只能逼近到几十毫秒。

## 3. 架构

```mermaid
flowchart LR
    CLI["docker CLI / Compose"] -->|"HTTP over unix socket"| API["API router<br/>http.server"]
    API --> STORE["image store<br/>registry + layers"]
    API --> RT["runtime<br/>create/start/wait/stop"]
    RT --> CG["cgroup v2 writer"]
    RT -->|"clone3(CLONE_INTO_CGROUP)"| CH["container PID 1<br/>overlay + pivot_root + exec"]
    RT --> LOG["log pipes → files"]
    CH -->|"stdout/stderr"| LOG
    API -->|"GET /logs"| LOG
```

设计要点：引擎是单进程，线程只做 socket accept 与 pipe drain；容器创建不经过任何中间守护进程；容器退出由引擎 `waitpid` 回收。

## 4. 模块划分

```text
prototype/
├── pyctr/
│   ├── registry.py   # OCI Registry v2：token、manifest、blob、摘要校验
│   ├── layers.py     # tar 解包、whiteout/opaque、逃逸审计
│   ├── linux.py      # ctypes：mount/pivot_root/unshare/clone3/prctl/seccomp
│   ├── cgroup.py     # cgroup v2 限额与回收
│   ├── runtime.py    # 容器生命周期、overlay 组装、日志、reap
│   ├── api.py        # Docker Engine API 子集（unix socket）
│   └── cli.py        # daemon/pull/run/ps/logs/rm/bench
└── tests/
    └── test_prototype.py  # 9 项单测（Windows 可跑，1 项跳过）
```

| 模块 | 行数（约） | 依赖 | 可测试性 |
|---|---|---|---|
| registry | 210 | 标准库 | 纯函数可单测 |
| layers | 130 | 标准库 | 纯函数可单测 |
| linux | 220 | libc / libseccomp | 需 Linux |
| cgroup | 60 | sysfs | 需 Linux + cgroup v2 |
| runtime | 300 | 以上 | 需 Linux root |
| api | 330 | 标准库 | 可 mock runtime |
| cli | 120 | 标准库 | 需 Linux |

## 5. 关键设计决策

| ID | 决策 | 理由 | 代价 |
|---|---|---|---|
| D1 | 单进程引擎，线程仅做 IO | 复刻"零 shim"；减少进程与锁 | 单容器日志阻塞会影响同引擎其他请求（用线程隔离） |
| D2 | 层目录直接作为 overlay `lowerdir`，不复制 rootfs | 启动只做 mount，不做 copy | 层目录必须只读；容器写入进 upper |
| D3 | 每次 start 重建 upper/work，容器生命周期内保留 | 支持 stop/start 保留写入 | 磁盘随容器增长，需 prune |
| D4 | `clone3` 失败显式报错，不静默降级 | 避免"看似成功、实际无隔离" | 要求内核 ≥5.3，cgroup 直挂 ≥5.7 |
| D5 | cgroup v2 仅在 root 下启用，否则告警降级 | 避免半吊子限额 | rootless 下内存限额不可用 |
| D6 | seccomp 原型用黑名单，文档标注非安全边界 | 白名单规则量太大，先跑通链路 | 不能用于不可信负载 |
| D7 | M0–M2 使用独立 netns（无 veth，效果等同 `--network none`），M3 再上 bridge；端口转发 root 用 nftables DNAT，rootless 用用户态代理 | 先把生命周期跑通，避免网络代码淹没主路径 | 容器默认无外网，端口映射延后 |
| D8 | 状态用 JSON 文件 + 进程内锁，不引数据库 | 可观测、可手工修复、零依赖 | 并发规模受限 |
| D9 | 日志 pipe → 文件，API 按需读 | 不丢日志、不占内存 | 大日志读放大 |
| D10 | 未实现端点返回 501 + message | 兼容性诚实 | 部分 CLI 子命令不可用 |

## 6. Docker Engine API 子集

| 端点 | 方法 | 里程碑 | 说明 |
|---|---|---|---|
| `/_ping` | GET/HEAD | M2 | 返回 `Api-Version`、`Ostype`、`Docker-Experimental` |
| `/version` | GET | M2 | `Version`/`ApiVersion`/`MinAPIVersion` |
| `/info` | GET | M2 | 容器数、镜像数、root dir |
| `/containers/create` | POST | M2 | 解析 `Image/Cmd/Env/WorkingDir/HostConfig` |
| `/containers/{id}/start` | POST | M2 | 同步完成 clone3 后返回 204 |
| `/containers/{id}/wait` | POST | M2 | 返回 `StatusCode` |
| `/containers/{id}/logs` | GET | M2 | 8 字节帧复用；TTY 时原始流 |
| `/containers/{id}/json` | GET | M2 | inspect 最小字段 |
| `/containers/json` | GET | M2 | `all`、`State`、`Status` |
| `DELETE /containers/{id}` | DELETE | M2 | `force` |
| `/containers/{id}/stop` | POST | M2 | `t` 秒后 SIGKILL |
| `/containers/{id}/kill` | POST | M2 | 立即 SIGKILL |
| `/images/create` | POST | M2 | 流式 JSON 行（原型为完成后一次性输出） |
| `/images/json` | GET | M2 | 来自 index 反查 |
| `/containers/{id}/attach` | POST | M3 | `docker run` / `-it` 必需，需 hijack |
| `/exec/*` | POST | M3 | 需 `setns` + pty |
| `/networks/*`、`/volumes/*` | * | M3+ | Compose 依赖 |
| `/build` | POST | 不做 | 交给 buildx/BuildKit |

## 7. 启动时序

```mermaid
sequenceDiagram
    participant C as docker CLI
    participant E as pyctr engine
    participant K as kernel
    participant P as container PID 1
    C->>E: POST /containers/create
    E->>E: 查/拉镜像，建 upper/work
    E-->>C: 201 {"Id": ...}
    C->>E: POST /containers/{id}/start
    E->>K: mkdir cgroup + 写限额
    E->>K: clone3(NEWNS|NEWPID|...|CLONE_INTO_CGROUP)
    K-->>P: 子进程（新命名空间）
    P->>K: mount overlay / pivot_root / mount proc
    P->>K: sethostname / no_new_privs / seccomp / exec
    E-->>C: 204
    C->>E: POST /containers/{id}/wait
    E->>K: waitpid
    K-->>E: exit status
    E-->>C: {"StatusCode": 0}
    C->>E: GET /containers/{id}/logs
    E-->>C: 复用帧流
```

## 8. 代码骨架（节选）

完整可运行骨架见 `prototype/pyctr/`，以下只展示三处关键实现。

**8.1 一次 clone3 进入命名空间**

```python
args = CloneArgs(
    flags=flags | (CLONE_INTO_CGROUP if cgroup_fd >= 0 else 0),
    exit_signal=signal.SIGCHLD,
    cgroup=cgroup_fd,
)
pid = libc().syscall(c_long(435), byref(args), c_size_t(sizeof(args)))
if pid == 0:
    _enter_container(...)   # 子进程：mount/pivot_root/exec
    os._exit(127)
```

**8.2 overlay + pivot_root**

```python
linux.mount("", "/", None, MS_REC | MS_PRIVATE)
linux.mount("overlay", merged, "overlay", 0,
            f"lowerdir={lower},upperdir={upper},workdir={work}")
old = merged / ".oldroot"
linux.mount(merged, merged, None, MS_BIND | MS_REC)
linux.pivot_root(merged, old)
os.chdir("/")
linux.umount2("/.oldroot", MNT_DETACH)
linux.mount("proc", "/proc", "proc", MS_NOSUID | MS_NODEV | MS_NOEXEC)
os.execvpe(argv[0], argv, env)
```

**8.3 层解包的白化语义**

```python
if base == ".wh..wh..opq":
    _clear_directory(root / parent)          # 目录整体清空
elif base.startswith(".wh."):
    _remove(root / parent / base[4:])        # 删除单个条目
else:
    extract_member(member)                   # 普通文件/目录/链接
```

## 9. 性能预算与验收

| 指标 | Kiri 官方 | pyctr 目标 | 测量方式 |
|---|---|---|---|
| API 启动 p50 | 2.55 ms | ≤ 100 ms | `bench --runs 30`，镜像已缓存 |
| CLI 启动 p50 | 14.2 ms | ≤ 150 ms | `bench/suite.sh` 同口径 |
| 冷启动（VM/引擎） | 112 ms | ≤ 300 ms | 首次 daemon 启动到 `_ping` 可用 |
| 引擎 idle RSS | ~15 MB | ≤ 80 MB | `/proc/<pid>/status` VmRSS |
| 每容器常驻进程 | 0 | 0 | `ps` 计数 |
| 每容器额外 RSS | 0 | ~0（仅内核结构） | 100 容器空转对比 |
| `run --rm alpine true` | 188 ms（Linux） | ≤ 400 ms | 与 Docker Engine 同机对比 |

> 这些是预算不是承诺：必须在目标机实测后回填。任何"更快"的表述都必须附镜像、缓存状态、并发度与 p99。

## 10. 里程碑

| 里程碑 | 内容 | 验收命令 | 预计 |
|---|---|---|---|
| M0 | 命名空间 + overlay + pivot_root + exec `/bin/sh` | `sudo python -m pyctr run --memory 64M alpine /bin/sh -c 'echo ok'` | 1 天 |
| M1 | 镜像拉取 + 白化解包 + overlay 链 + cgroup 限额 | 同上，`cat /sys/fs/cgroup/pyctr/<id>/memory.max` | 3 天 |
| M2 | API 子集 + 官方 CLI 冒烟 | `docker -H unix:///run/pyctr/docker.sock create ... && ... start && ... wait && ... logs && ... rm` | 4 天 |
| M3 | attach/hijack、bridge 网络、/etc/hosts、DNS | `docker run --rm -p 8080:80 nginx` 返回页面 | 4 天 |
| M4 | bench + 1000 次 soak + 安全基线 | `bench --runs 30`；连续 1000 次无 fd/进程泄漏 | 2 天 |

## 11. 测试策略

| 层级 | 内容 | 运行环境 |
|---|---|---|
| 单元 | 引用解析、whiteout、opaque、路径逃逸、cgroup 路径 | 任意 OS |
| 集成 | M0/M1 真实 namespace + overlay + cgroup | Linux root，内核 ≥5.7 |
| 兼容 | 官方 `docker` CLI 冒烟矩阵（create/start/wait/logs/ps/rm/stop） | Linux |
| 泄漏 | 1000 次 run，检查 fd、僵尸进程、cgroup 残留、磁盘增长 | Linux |
| 安全 | socket 权限、seccomp 生效、无 root 时降级行为 | Linux |

## 12. 风险与缓解

| ID | 风险 | 影响 | 缓解 |
|---|---|---|---|
| R1 | 宿主内核 <5.7，`CLONE_INTO_CGROUP` 不可用 | 启动失败 | 显式报错；降级路径写 cgroup.procs（有竞态，仅开发用） |
| R2 | rootless 下 overlayfs 不可用 | 无法启动 | 使用 fuse-overlayfs；或退化为目录复制（慢但可用） |
| R3 | seccomp 黑名单被绕过 | 安全误判 | 文档标注"非安全边界"；生产改用 libseccomp 白名单 |
| R4 | PID 1 忽略 SIGTERM | stop 超时 | 超时后 SIGKILL；文档说明与 Docker 一致的行为差异 |
| R5 | fd/管道泄漏 | 长时间运行后耗尽 | M4 soak；`os.close` 用 try/finally 统一管理 |
| R6 | 日志读放大 | 大日志拖慢 API | 分块读 + 偏移量；后续可加环形缓冲 |
| R7 | zstd 层不支持 | 部分镜像拉取失败 | 依赖 `zstandard`，或明确报错 |
| R8 | registry token/重定向 | 私库拉取失败 | 仅支持 HTTPS + Bearer；私库列入 M3 |
| R9 | Python 启动导入开销 | 首次启动慢 | `-X importtime` 优化；预编译 `.pyc`；延迟导入 |
| R10 | API socket 权限过宽 | 本机提权 | `0660` + 专用组；文档写明等价 root |
| R11 | 符号链接逃逸 | 宿主文件被写 | 解包时校验；`foreign_links()` 审计 |
| R12 | 误把原型用于生产 | 安全/数据事故 | README 与文档首屏声明"教学原型" |

## 13. 与 Kiri / Docker / runc 对照

| 维度 | Kiri | pyctr（本方案） | Docker Engine | runc |
|---|---|---|---|---|
| 语言 | Rust | Python | Go | Go |
| 每容器常驻进程 | 0 | 0 | shim + runc 生命周期进程 | 自身即进程 |
| 启动路径 | 1 跳 | 1 跳 | 5 跳 | 1 跳（但需上层编排） |
| API 兼容 | Docker API 子集 | Docker API 子集 | 原生 | 无（OCI 运行时） |
| 引擎内存 | ~15 MB | 40–80 MB | 100 MB+ | 不适用 |
| 启动延迟 | 2.5 ms | 目标 ≤100 ms | ~200–700 ms | ~10–30 ms |
| 隔离强度 | 单 VM + ns/cgroup | ns/cgroup（共享内核） | ns/cgroup | ns/cgroup |
| 适用 | 开发机 | 教学/CI | 通用 | 生产编排底层 |

## 14. 不该抄的部分

1. **10 MB 内核**：需要内核裁剪、补丁与跨平台构建链，收益只在 VM 场景。
2. **手写 rtnetlink/nf_tables**：Python 侧用 pyroute2 或直接调 `nft`，可读性优先。
3. **自研 VMM 集成**：Virtualization.framework 绑定是 macOS 专属工程。
4. **自研 host↔guest 协议**：单机方案不需要 vsock 协议栈。
5. **Rosetta / binfmt 跨架构**：与运行时核心无关，属平台集成。

## 15. F/V 衔接说明

本节方案由 A1–A6 自下而上推导，未引用"Kiri 这么做所以对"的权威论证；推导中的隐含假设（内核版本、root 权限、单机规模、可信负载）已在 05-adversarial-review 的 V 阶段逐条攻击，并据此收缩了目标（见修正 C1–C6）。
