---
type: Report
id: "retrospective-podman-runtime-20261127-extraction"
title: "E 阶段：四个可迁移模式与 Python 可行性矩阵"
source: "https://github.com/containers/podman | https://github.com/containers/conmon | https://docs.podman.io"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-podman-runtime-20261127/03-extraction.toml"
---
# E 阶段：四个可迁移模式与 Python 可行性矩阵

> 与 Kiri 报告的区别：Kiri 萃取"单跳运行时"，Podman 萃取"无全局守护 + 单容器 monitor"。两者不冲突，对应不同约束：
> 需要极致启动与零常驻选 Kiri 形状；需要无 root 全局 daemon、按需服务、systemd 集成选 Podman 形状。
> 四个模式均以 Podman 为单案例，标记 L1-draft。

## 模式 1：无全局守护 + 单容器 monitor

| 字段 | 内容 |
|---|---|
| ID | `pattern-daemonless-single-monitor` |
| 一句话 | 去掉全局守护进程，把"看住容器"的职责降为每容器一个最小 monitor。 |

**适用于**：桌面开发、CI runner、边缘设备、希望避免 root 常驻服务的场景。
**不适用于**：需要全局调度、集中审计、跨容器强协调的平台；需要毫秒级启动且不能接受每容器进程的场景（那是 Kiri 形状）。

**核心步骤**

1. CLI 进程即引擎：每条命令打开状态目录、执行、退出，不启动常驻服务。
2. 状态落盘：容器记录、日志、退出码写入固定目录；并发用文件锁保护。
3. 启动时 fork 一个 monitor，monitor 再创建容器（monitor 成为容器的父进程）。
4. monitor 持有标准流、写日志、转发停止信号、`waitpid` 后写退出码；CLI 可以先退出。
5. monitor 用 C 或静态小二进制实现，把每容器内存压到 MB 级；不要用解释型语言写。
6. 查询类命令只读状态目录，不唤醒 monitor。

**反模式**

- 把 monitor 写成 Python/Node 脚本，每容器多 20–30 MB，"低资源"目标当场失效。
- 状态只存在内存或临时文件，CLI 退出后容器失联。
- CLI 退出时顺手 kill 容器，把 detach 做成"后台但短命"。
- 并发 CLI 不加锁，两个 `run` 同时写同一记录导致状态损坏。

**检验标准**

- 空闲时全局相关进程数 = 0；每个运行容器恰好 1 个 monitor。
- 100 个空转容器的 monitor 总内存有实测值，且低于同规模全局 daemon 方案。
- 50 个并发 CLI 操作后状态文件全部可解析，无丢失记录。

**迁移示例（非容器领域）**

- CI runner：每个 job 一个 monitor，runner 本身无常驻调度 daemon。
- 边缘设备：本地服务由 systemd 拉起，设备不跑全局管理服务。
- 桌面数据库：每次 CLI 连接即进程，空闲时零服务。

## 模式 2：双轨兼容（CLI 映射 + 可选 API 服务）

| 字段 | 内容 |
|---|---|
| ID | `pattern-dual-track-compatibility` |
| 一句话 | 用 CLI 兼容服务交互用户，用按需 API 服务服务工具链，两者共享同一状态层。 |

**适用于**：已有强势 CLI 与 API 双生态的基础设施替代品。
**不适用于**：只有单一入口的产品；或 API 协议私有、无法子集化。

**核心步骤**

1. 列出目标 CLI 的高频命令（run/ps/logs/exec/rm/build），做参数映射与输出兼容。
2. 状态层只实现一次，CLI 与 API 都读写同一份记录。
3. API 作为可选子命令启动，支持 unix socket 与 systemd socket activation。
4. 设置空闲超时（如 5 秒），无请求即退出；不把 API 变成新的常驻 daemon。
5. 未实现端点返回 501 与 `{"message": ...}`；版本协商诚实。
6. 用真实客户端验收：`alias docker=podman` 与 `DOCKER_HOST=unix://...` 各跑一遍。

**反模式**

- 只做 API，交互式用户没有顺手的命令。
- 只做 CLI，CI/Compose 无法接入。
- API 服务默认常驻，违背"无 daemon"的初衷。
- CLI 与 API 各写一套状态，出现"ps 看不到 API 创建的容器"。

**检验标准**

- CLI 冒烟：run/ps/logs/rm 全通过；输出字段与目标 CLI 对齐到脚本可用。
- API 冒烟：`DOCKER_HOST` 指向 socket 后，create/start/logs 可用。
- 空闲 10 秒后 API 进程数为 0（socket activation 或超时退出）。

**迁移示例（非容器领域）**

- 对象存储：CLI 工具 + S3 兼容 API 双入口。
- 包管理器：命令行 + 仓库协议，共享索引。
- 数据库：psql 客户端 + wire protocol 服务。

## 模式 3：rootless-first

| 字段 | 内容 |
|---|---|
| ID | `pattern-rootless-first` |
| 一句话 | 先按"从未拥有 root"设计能力边界，再把 rootful 当作附加能力。 |

**适用于**：多用户主机、企业桌面、CI 共享机、合规要求最小权限的场景。
**不适用于**：必须绑定低端口、必须创建设备节点、必须 CRIU 的场景（这些需要 root 或额外授权）。

**核心步骤**

1. 用 user namespace 把容器 root 映射到当前用户；写 `uid_map/gid_map`，`/proc/self/setgroups` 置 deny。
2. 依赖 `/etc/subuid`、`/etc/subgid`；缺失时给出可操作的修复提示。
3. 存储：内核 ≥5.12 用原生 overlay，否则 fuse-overlayfs；只承诺 overlay/VFS。
4. 网络：rootless 用 pasta 或 slirp4netns；端口转发用 rootlessport 或用户态代理；明确不能绑 <1024。
5. cgroup v2 委派；cgroup v1 上明确"无资源限制"。
6. 维护一张"rootless 能力/限制表"，每条限制给出替代做法。

**反模式**

- 先做 rootful，再"顺便支持 rootless"，结果网络与存储到处特判。
- 假设容器内可以 `mknod`、可以绑 80、可以用 NFS home。
- 把 65536 UID 映射当成无限，镜像里高 UID 直接失败。
- 错误信息只写 "permission denied"，不告诉用户缺 subuid 还是缺端口权限。

**检验标准**

- 非 root 用户完成 run/ps/logs/rm/端口≥1024 的完整链路。
- 资源限制在 cgroup v2 上生效，cgroup v1 上有明确告警。
- 每条失败信息含"原因 + 修复命令"。

**迁移示例（非容器领域）**

- 桌面应用沙箱：默认无特权，按需申请能力。
- 企业代理：以用户身份运行，不装 setuid root 服务。
- 插件系统：插件默认无宿主权限，能力白名单授予。

## 模式 4：声明式部署单元

| 字段 | 内容 |
|---|---|
| ID | `pattern-declarative-deployment-unit` |
| 一句话 | 运行时的竞争力从"启动容器"上移到"描述并拉起一组容器"。 |

**适用于**：单机开发环境、边缘部署、需要 systemd 托管的服务。
**不适用于**：已有成熟 K8s 控制面、或只需要一次性任务的场景。

**核心步骤**

1. 定义 Pod：共享网络命名空间的容器组，先实现共享 netns 与生命周期。
2. 支持最小 Kubernetes YAML 子集（Pod/ConfigMap/Secret/PVC），提供 `up` 与 `down`，保证幂等。
3. 提供 systemd 集成：生成 unit 或用 generator 读取声明文件；rootless 用 user unit。
4. 声明文件与运行时状态分离：文件是期望态，状态目录是实际态。
5. 明确"未支持的字段"：忽略并告警，不静默改变语义。

**反模式**

- 自研一套 YAML 方言，用户无法复用现有清单。
- 只支持 compose，systemd 集成缺失，开机自启要靠手写 unit。
- `up` 不幂等，重复执行产生重复容器/卷。
- 生成 unit 时把密码写进命令行参数。

**检验标准**

- 同一份 YAML 连续 `up` 两次，结果一致；`down` 后无残留容器/网络/卷。
- `systemctl --user start` 能拉起 Pod，`stop` 能清理。
- 未支持字段有告警日志，不改变已声明行为。

**迁移示例（非容器领域）**

- 本地开发栈：一份声明拉起数据库、缓存、应用。
- 边缘网关：systemd unit 描述服务与依赖。
- CI 环境：声明式准备测试依赖，幂等重建。

## Python 可行性矩阵（Podman 形状）

| 子系统 | Podman 做法 | Python 做法 | 可行性 | 关键约束 |
|---|---|---|---|---|
| 无 daemon CLI | Go 二进制每次执行 | Python CLI 每次启动 | ✅ 高 | 解释器启动 20–50 ms，短命令体感明显 |
| 状态持久化 | containers/storage + boltdb | JSON + `fcntl.flock` + 原子 replace | ✅ 高 | 并发规模有限，需压测 |
| 单容器 monitor | conmon（C，低内存） | 复用系统 conmon；或 Python monitor | ⚠️ 中 | Python monitor 20–30 MB/容器 |
| 容器创建 | crun/runc | 复用 Kiri 原型 `clone3` 路径 | ✅ 中 | 内核 ≥5.7；rootless 需 user ns |
| 镜像/层 | containers/image + storage | `urllib` + `tarfile` + overlay | ✅ 高 | zstd 层需额外依赖 |
| rootless | user ns + pasta + rootlessport | unshare + uid_map + 外部 pasta | ⚠️ 中 | 端口、overlay 内核版本、subuid |
| 双轨兼容 | Docker CLI 映射 + API 服务 | argparse 子命令 + 现有 `api.py` | ✅ 高 | 命令面广，先做 8 个高频命令 |
| Pod | 共享 netns + infra 容器 | 状态层记录 pod + 共享 netns | ⚠️ 中 | 生命周期与清理复杂度 |
| kube play | 8 类资源、5 种卷 | 最小 Pod/ConfigMap/Secret | ⚠️ 中低 | 字段兼容是长期工作 |
| Quadlet | systemd generator | 生成 `.service` 文件 | ✅ 高 | 幂等与转义 |
| API 服务 | `podman system service` | `pyctr system service` + socket activation | ✅ 高 | 空闲超时与权限 |
| 性能数字 | 官方未发布 | 自测 | — | 不引用未经验证的对比 |

## G3 质量门检查

- [x] 4 个模式，名称可记忆
- [x] 每个含"适用于/不适用于"
- [x] 每个 5–6 步可执行步骤
- [x] 每个 ≥3 个反模式，来自真实限制（Python monitor 内存、状态竞争、rootless 边界、YAML 方言）
- [x] 每个含检验标准
- [x] 每个含非容器领域迁移示例
- [x] 成熟度标 L1-draft，未冒充已验证
- [x] 可行性矩阵区分可实现、需权衡、不可实现，未编造性能对比

> G3 结论：通过。四个模式可与 Kiri 的三个模式组合使用：Kiri 管"单跳执行"，Podman 管"无全局守护 + 部署单元"。
