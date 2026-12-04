---
type: Report
id: "retrospective-kiri-container-runtime-20261127-extraction"
title: "E 阶段：三个可迁移模式与 Python 可行性矩阵"
source: "https://github.com/libracoder/kiri | https://docs.runkiri.com | https://runkiri.com/container-runtime/"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-kiri-container-runtime-20261127/03-extraction.toml"
---
# E 阶段：三个可迁移模式与 Python 可行性矩阵

> 萃取原则：去场景化，回答"下次遇到同类问题怎么做"，而不是"Kiri 是怎么写的"。
> 成熟度：三个模式均只有 Kiri 一个直接案例，标记为 L1-draft（单案例待验证）。跨案例验证计划见 06-actions A6。

## 模式 1：单跳运行时（Single-Hop Runtime）

| 字段 | 内容 |
|---|---|
| ID | `pattern-single-hop-runtime` |
| 成熟度 | L1-draft（单案例：Kiri；待第二案例验证） |
| 一句话 | 把"创建容器"从多进程流水线改成一次系统调用，容器之外的常驻进程数降到 0。 |

> 术语澄清：Kiri 是**引擎级替代**（Docker Engine 的位置），不是 runc 那样的 OCI runtime；它内部连 runc 都不使用。

**适用于**：本机开发环境、CI runner、函数/任务沙箱、需要低冷启动与低常驻内存的单机运行时。
**不适用于**：强多租户隔离（应选 microVM/gVisor）、需要完整 OCI hook/CRI 生态、依赖 runc 特有行为的场景。

**核心步骤**

1. 画出当前一次 `run` 的进程链与 IPC 次数（Docker 为 CLI→dockerd→containerd→shim→runc→容器）。
2. 列出中间层实际承担的职责：命名空间、cgroup、rootfs 挂载、`pivot_root`、特权降级、`exec`、日志与退出码回收。
3. 用一个引擎进程直接完成上述职责：`clone3(CLONE_INTO_CGROUP)` → 子进程 mount overlay → `pivot_root` → `exec`。
4. 去掉每容器 supervisor：日志由引擎持有的 pipe 读取，退出由 `waitpid`/`pidfd` 回收，端口由引擎转发。
5. 保留逃生口：配置项可切回 runc/chroot 路径，便于对比与回滚。
6. 用冷缓存 + 真实镜像做基准，同时报 p50/p99。

**反模式**

- 保留 shim "为了以后兼容"，结果常驻进程与内存目标同时失效。
- 每容器一个 supervisor/agent 进程，把省下的启动时间换成稳态开销。
- 启动路径上同步拉镜像、解包、校验证书，把网络抖动放大成启动抖动。
- `clone3` 失败时静默降级为 `fork`，掩盖"内核版本不足/权限不足"的真实原因。

**检验标准**

- 一次 `run` 创建的进程数 ≤ 2（引擎 + 容器 PID 1）。
- 镜像已缓存时，API 启动 p50 ≤ 同机 Docker 的 1/3，p99 ≤ 3×p50。
- 容器退出后无残留进程；连续 1000 次运行后引擎 RSS 波动 < 10%。

**迁移示例（非容器领域）**

- 函数计算冷启动：去掉每次调用的 sidecar，把初始化放进宿主进程池。
- 测试框架沙箱：pytest 插件直接 `clone3` 起隔离进程，不再经过容器 CLI。
- 边缘推理：宿主进程直接 `setns` + `exec` 模型进程，避免每请求起一个 supervisor。

## 模式 2：API 契约替代工具替代（API-First Compatibility）

| 字段 | 内容 |
|---|---|
| ID | `pattern-api-first-compatibility` |
| 成熟度 | L1-draft（单案例：Kiri；Podman/containerd 可作待验证类比） |
| 一句话 | 兼容生态时实现服务端 API，而不是重写客户端工具。 |

**适用于**：已有强势 CLI/SDK 的基础设施替代品（容器、数据库代理、消息队列、对象存储）。
**不适用于**：上游 API 私有且随版本漂移、协议有状态难以子集化、客户端依赖未公开私有端点。

**核心步骤**

1. 用抓包或客户端日志记录真实调用的最小请求序列（`/_ping` → create → attach → start → wait → logs → delete）。
2. 先实现版本协商：`/_ping` 返回 `Api-Version`、`Ostype`、`Docker-Experimental`；`/version` 返回 `MinAPIVersion`。
3. 实现四件套：`create`、`start`、`wait`、`logs`，再补 `ps`、`inspect`、`rm`、`stop`。
4. 用官方 CLI 做验收，不用自研客户端验收。
5. 未实现端点返回 501 + `{"message": ...}`，不返回伪造的成功响应。

**反模式**

- 先写自家 CLI，再做 API，最后发现官方客户端仍不可用。
- 只实现自己 SDK 用到的端点，忽略 CLI 的前置探测请求。
- 忽略版本协商，客户端降级到旧 API 后字段缺失。
- 用 200 空响应掩盖未实现能力，调用方在后续步骤才失败。

**检验标准**

- 官方 CLI 零改动完成 smoke 流程（create/start/wait/logs/rm）。
- 未支持端点的响应码与错误体符合 Docker 约定。
- 客户端版本从 `MinAPIVersion` 到当前版本各跑一次，行为一致。

**迁移示例（非容器领域）**

- S3 兼容层（MinIO 实现 S3 API，复用 aws-cli）。
- PostgreSQL wire protocol 代理（复用 psql/驱动）。
- Kafka 协议兼容网关（复用现有客户端）。

## 模式 3：胖宿主瘦客体（Fat Host, Thin Guest）

| 字段 | 内容 |
|---|---|
| ID | `pattern-fat-host-thin-guest` |
| 成熟度 | L1-draft（单案例：Kiri） |
| 一句话 | 客体只保留跑负载必需的内核能力，其余全部上移宿主。 |

**适用于**：本地 VM/沙箱、边缘设备、宿主可控且可频繁更新的场景。
**不适用于**：客体需离线自治、合规要求客体独立完整、宿主本身不可信。

**核心步骤**

1. 列客体"必须有"的 syscall 与驱动清单（namespace、cgroup、overlay、virtio、vsock、ext4）。
2. 其余能力外移：镜像拉取与解包、DNS、证书、UI、更新、端口转发、日志聚合。
3. 内核从 allnoconfig 开始逐项加回，每加一项记录体积与启动时间。
4. 定义宿主↔客体协议：长度前缀、单消息零分配、错误码显式。
5. 客体只保留一个事件循环（poll/epoll），不为管理功能引入第二个守护进程。

**反模式**

- 客体里跑 systemd、包管理器、完整发行版用户态。
- "以防万一"打开大量驱动与文件系统，体积回到几十 MB。
- 在客体里解包镜像、跑证书签发，把宿主职责下沉。
- 协议用大 JSON 消息，宿主与客体各解析一遍。

**检验标准**

- 客体镜像 ≤ 15 MB；客体启动到 PID 1 ≤ 50 ms；客体常驻进程数 = 1。
- 新增一项客体能力时，体积与启动时间增量有记录。
- 宿主升级不要求客体重启（协议向后兼容）。

**迁移示例（非容器领域）**

- 边缘推理设备：宿主做模型分发与证书轮换，设备只跑推理循环。
- 车载沙箱：宿主负责 OTA 与策略，客体只跑应用。
- 浏览器 sandbox helper：渲染进程只保留最小 IPC 与内存管理。

## Python 可行性矩阵

| 子系统 | Kiri 做法 | Python 做法 | 可行性 | 关键约束 |
|---|---|---|---|---|
| Engine API | Rust daemon 内实现 | `http.server` + `AF_UNIX`，标准库 | ✅ 高 | 需支持版本协商与错误体 |
| 镜像拉取 | `kiri-image` crate | `urllib` + token 认证 + 摘要校验 | ✅ 高 | zstd 层需 `zstandard` 或 Python 3.14 |
| 层解包 | guest 内 Rust | `tarfile` + whiteout/opaque 处理 | ✅ 高 | 符号链接逃逸需审计 |
| overlayfs | ext4 + overlay + pivot_root | ctypes `mount(2)` | ✅ root / ⚠️ rootless | rootless 需 fuse-overlayfs |
| 容器创建 | 一次 `clone3` | ctypes `syscall(435, ...)` | ✅ 中 | 内核 ≥5.7 才支持 `CLONE_INTO_CGROUP` |
| cgroup v2 | 内核 + 直接写 | 写 `memory.max/cpu.max/pids.max` | ✅ 高 | 需 systemd 委派或 root |
| seccomp | 默认白名单 | libseccomp via ctypes | ⚠️ 中 | 原型仅黑名单，不构成安全边界 |
| capabilities | 精细 capset | `prctl` drop bounding set | ⚠️ 中 | 完整 capset 需 ctypes 结构体 |
| 网络 | rtnetlink + nf_tables | pyroute2 + nft/iptables 或用户态代理 | ⚠️ 中低 | 代码量大，原型先用 host 网络 |
| 日志/等待 | 单 poll 循环 | pipe + 线程 + `waitpid`/`pidfd` | ✅ 高 | 注意 fd 生命周期 |
| exec/attach | 单循环内 fork | `setns` + `fork` + pty | ⚠️ 中 | `docker run` 依赖 attach（M2） |
| 10 MB 内核 | allnoconfig + 4 补丁 | 不适用 | ❌ 不可 | 属内核构建，不是运行时语言问题 |
| <1 MB PID 1 | 静态 Rust | 不适用 | ❌ 不可 | CPython 最小 RSS 约 8–15 MB |
| 2.5 ms 启动 | 单跳 + 微内核 | 不适用 | ❌ 不可 | 目标改为 API p50 ≤ 100 ms |

## G3 质量门检查

- [x] 模式名称 4–8 字，可记忆（单跳运行时、API 契约替代、胖宿主瘦客体）
- [x] 每个模式含"适用于/不适用于"边界
- [x] 每个模式 5–6 个可执行步骤
- [x] 每个模式 ≥3 个反模式，且来自真实约束（shim、CLI 重写、客体 systemd、热缓存基准等）
- [x] 每个模式含可勾选检验标准
- [x] 每个模式含 ≥1 个非容器领域迁移示例
- [x] 成熟度诚实标注 L1-draft（单案例），未冒充已验证
- [x] Python 可行性矩阵区分"可实现/需权衡/不可实现"，未把内核指标混入应用目标

> G3 结论：通过。三个模式可迁移到边缘、CI、协议兼容网关等场景；不可迁移的部分（内核体积、解释器基线）已显式排除。
