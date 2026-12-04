---
type: Report
id: "retrospective-podman-runtime-20261127-facts"
title: "R 阶段：Podman 事实清单（35 条）"
source: "https://github.com/containers/podman | https://github.com/containers/conmon | https://docs.podman.io"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-podman-runtime-20261127/01-facts.toml"
---
# R 阶段：Podman 事实清单

> 记录规则：只写可验证的客观陈述。数字与表述来自官方仓库、man page 与 releases API，未独立复测。

## 一、定位与版本

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| P-001 | Podman 是 Apache-2.0 许可的开源容器与 Pod 管理工具，主体用 Go 编写 | Apache-2.0 | S1 |
| P-002 | 最新发布版本为 v6.2.1，发布于 2026-11-24 | v6.2.1 | S8 |
| P-003 | 每年 2/5/8/11 月第二周发布 4 次 major/minor，补丁版本随时发布；所有发布物 PGP 签名 | 4 次/年 | S1 |
| P-004 | 上游仅支持最新版本，LTS 作为例外 | — | S1 |
| P-005 | 基于 libpod 库管理容器、Pod、镜像与卷 | — | S1 |
| P-006 | 支持 OCI 与 Docker 镜像格式、容器生命周期、checkpoint/restore（CRIU） | — | S1 |

## 二、进程模型与组件

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| P-007 | README 明确列出 "No manager daemon, for improved security and lower resource utilization at idle" | 0 全局 daemon | S1 |
| P-008 | 提供 Docker 兼容 CLI，可在本地或远程运行容器 | — | S1 |
| P-009 | 提供 REST API，分为 Docker v1.40 兼容层与 Podman 原生 libpod 层 | v1.40 | S4 |
| P-010 | `podman system service` 创建 API 服务，支持 systemd socket activation；默认 5 秒无请求后退出，0 表示不超时 | 5 s / 0 | S4 |
| P-011 | 默认 socket：rootful `/run/podman/podman.sock`；rootless `$XDG_RUNTIME_DIR/podman/podman.sock` | 2 条路径 | S4 |
| P-012 | API 文档声明：API 授予全部 Podman 功能，等价于以服务用户身份执行任意代码；安全依赖 unix socket 文件权限，TCP 需 mTLS | — | S4 |
| P-013 | conmon 是 OCI 容器运行时 monitor，Podman 与 CRI-O 共用 | — | S1/S2 |
| P-014 | conmon 启动后通常 double-fork 脱离父进程，再把 OCI runtime 作为子进程拉起 | double-fork | S2 |
| P-015 | conmon 为单容器提供 attach socket、保持标准流、写日志或 journal、记录退出时间与退出码 | 4 项职责 | S2 |
| P-016 | conmon 用 C 编写、低内存，官方描述为 "the smallest daemon a container can have" | — | S2 |
| P-017 | OCI runtime 使用 crun 或 runc，运行时配置由 OCI runtime-tools 生成 | 2 种 runtime | S1 |
| P-018 | 镜像用 containers/image，存储用 containers/storage，构建用 Buildah | 3 个库 | S1 |
| P-019 | 网络用 Netavark 与 Aardvark-DNS；rootless 网络用 pasta | — | S1 |
| P-020 | seccomp 策略由 Podman、Buildah、CRI-O 共用一份 | 1 份策略 | S1 |
| P-021 | 支持 OCI hooks | — | S1 |

## 三、rootless

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| P-022 | rootless 不需要 setuid 二进制；容器 root 映射为启动用户 | 0 setuid | S1 |
| P-023 | rootless 容器权限不超过启动它的用户；`--privileged` 也不突破该边界 | — | S1 |
| P-024 | rootless 不能绑定 1024 以下端口，除非调整 `net.ipv4.ip_unprivileged_port_start` | 1024 | S3 |
| P-025 | cgroup v1 系统上 rootless 无资源限制 | — | S3 |
| P-026 | 非特权原生 overlayfs 需 Podman ≥3.1 且内核 ≥5.12，否则使用 fuse-overlayfs；rootless 仅支持 overlay 与 VFS 存储驱动 | 5.12 | S3 |
| P-027 | 默认 rootless 映射 65536 个 UID/GID，镜像中更高的 UID 无法使用 | 65536 | S3 |
| P-028 | rootless 不能创建设备节点；CRIU checkpoint/restore 需要 root | — | S3 |
| P-029 | rootless 要求 `/etc/subuid` 与 `/etc/subgid` 配置，缺失时命令易失败 | — | S3 |
| P-030 | rootless 不支持 NFS 或并行文件系统 home；home 需可写且不能是 noexec/nodev | — | S3 |
| P-031 | Podman 5.0 起 pasta 为默认网络工具；pasta 复制主接口 IP，容器访问该 IP 上的其他容器受限 | 5.0 | S3 |

## 四、编排与平台

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| P-032 | Pod 是共享资源并被一起管理的容器组 | — | S1 |
| P-033 | `podman kube play` 从 Kubernetes YAML 创建 Pod、容器与卷；支持 Pod/Deployment/PVC/ConfigMap/Secret/DaemonSet/Job；支持 5 种卷类型；默认 restart 策略为 always | 8 类资源 | S6 |
| P-034 | Quadlet 通过 systemd generator 把 `.container/.pod/.kube/.network/.volume/.build/.image/.artifact` 转成 systemd unit，支持 rootful 与 rootless 搜索路径 | 8 种单元 | S7 |
| P-035 | macOS/Windows 通过 `podman machine` 管理的虚拟机运行；Podman Desktop 提供 GUI；CRI 接口不在范围（由 CRI-O 负责） | — | S1 |

## 五、缺口

| 编号 | 缺口 | 影响 |
|---|---|---|
| GAP-01 | 官方未发布统一启动/内存基准 | 本报告不使用"比 Docker 快/慢"的数字 |
| GAP-02 | conmon 的实际 RSS 未公开 | 只能按 C 实现与官方"低内存"表述定性 |
| GAP-03 | Docker API 兼容层未列出完整端点差异 | Python 方案需自定义 501 边界 |
| GAP-04 | kube play 的 YAML 字段覆盖范围未逐项核对 | 方案只承诺最小子集 |
| GAP-05 | rootless 在各发行版/内核上的行为差异未逐一验证 | 需要目标机验收 |

## G1 质量门检查

- [x] 事实 35 条（≥20）
- [x] 每条带来源（S1–S8）
- [x] 版本、端口、内核版本、UID 数量等数字完整
- [x] 官方表述与限制清单分列，未混入评价
- [x] 缺口单列，不用推测填补

> G1 结论：通过。事实层只陈述"是什么"，因果与取舍判断在 02-insights。
