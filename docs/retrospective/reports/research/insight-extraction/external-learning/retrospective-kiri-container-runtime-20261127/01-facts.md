---
type: Report
id: "retrospective-kiri-container-runtime-20261127-facts"
title: "R 阶段：Kiri 事实清单（35 条）"
source: "https://github.com/libracoder/kiri | https://docs.runkiri.com | https://runkiri.com/container-runtime/ | https://hn.algolia.com/api/v1/items/50504077"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-kiri-container-runtime-20261127/01-facts.toml"
---
# R 阶段：Kiri 事实清单

> 记录规则：只写可验证的客观陈述，不写推断与评价。数字均为官方口径，未独立复测。

## 一、定位与平台

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| F-001 | Kiri 是 Apache-2.0 许可的开源容器运行时，主体用 Rust 编写，定位为 Docker Desktop 的轻量替代 | Apache-2.0 | S1 |
| F-002 | 支持 macOS 14+、Windows 10/11（经 WSL 2）、Linux（.deb/.rpm，systemd） | 3 类宿主 | S1/S3 |
| F-003 | 名称取自伊博语 *ntakịrị*（"小"） | — | S1 |
| F-004 | 运行时路径为 `docker CLI → kiri daemon → vsock → guest agent(PID 1) → clone3 → container` | 4 段 | S1/S2 |
| F-005 | macOS 上由 Apple Virtualization.framework 驱动单个 Linux VM，承载全部容器 | 1 VM | S2/S4 |
| F-006 | Linux 上不使用 VM，daemon 作为 systemd 服务运行在宿主内核 | 0 VM | S2/S3 |
| F-007 | Windows 上引擎运行在 WSL 2 内，Docker API 经命名管道 `npipe:////./pipe/kiri` 暴露 | 1 管道 | S3 |

## 二、实现结构

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| F-008 | guest 内核为定制构建：allnoconfig 基线 + 4 个补丁（virtio-pci reset 等待、TCP GSO 下放、FUSE 新文件属主可读、上游 GRO 修复） | 4 补丁 | S2 |
| F-009 | guest agent 是约 900 KB 的静态 Rust 二进制，作为 PID 1，用单个 `poll()` 循环服务宿主、回收子进程、转发输出、转发端口、应答 DNS、运行 DHCP | ~900 KB，1 循环 | S2 |
| F-010 | 容器由一次 `clone3` 创建，进入新命名空间并通过 `CLONE_INTO_CGROUP` 进入容器 cgroup | 1 次系统调用 | S2 |
| F-011 | 容器 rootfs 由 ext4 数据盘上的已解包层 + overlayfs 组合，随后 `pivot_root` | — | S2 |
| F-012 | 网络由手写 rtnetlink 与 nf_tables 消息配置 | — | S2 |
| F-013 | 运行时不使用 runc、containerd、shim 或 dockerd | 0 依赖 | S1/S2/S4 |
| F-014 | 镜像在宿主侧拉取与推送，流式送入 guest 后解包 | — | S2 |
| F-015 | 仓库分 6 个 crate：`kiri`、`kiri-vmm`、`kiri-init`、`kiri-proto`、`kiri-image`、`guest/kernel` | 6 模块 | S2 |
| F-016 | 宿主↔guest 协议为 `no_std`、单消息零分配设计 | — | S2 |
| F-017 | 测试脚本 `tests/e2e.sh` 经真实 `docker` CLI 执行约 350 项检查，并含泄漏 soak | ~350 项 | S2 |

## 三、性能数字（官方口径）

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| F-018 | macOS 上经 Docker Engine API 的容器创建到删除 p50 / p99 | 2.55 ms / 4.72 ms | S1 |
| F-019 | 同机经 `docker` CLI 的 p50 / p99 | 14.2 ms / 17.4 ms | S1 |
| F-020 | 同机 Docker Desktop / OrbStack 的 API p50 | 213 ms / 380 ms | S1 |
| F-021 | VM 冷启动到就绪、内核到 PID 1、干净关机、休眠唤醒 | 112 ms / 8 ms / 2.2 ms / ~150 ms | S1 |
| F-022 | daemon 在 VM 休眠时的内存、每容器 shim 内存、空闲 CPU | ~15 MB / 0 MB / 0.0% | S1 |
| F-023 | 宿主到 guest 的 vsock 往返 p50 / p99 | 31 µs / 62 µs | S1 |
| F-024 | Linux 16 核 Ubuntu 24.04 上 `run --rm alpine true` | Kiri 188 ms；Docker Engine 697 ms；Podman 1105 ms；nerdctl 631 ms；Colima 635 ms；Docker Desktop 714 ms | S1 |
| F-025 | 同机 bind mount 读写与 200 MB 容器→宿主吞吐 | 读 3851 MB/s、写 1467 MB/s、导出 209 MB/s（Docker 分别 1307、819、56） | S1 |
| F-026 | 同机发布端口吞吐 | Kiri 10.3 Gbit/s；Docker Engine 100.7 Gbit/s | S1 |
| F-027 | Windows 11 / WSL 2 上 `run --rm alpine true` 与 `exec` | Kiri 78 ms / 57 ms；Docker Desktop 491 ms / 89 ms | S1 |
| F-028 | 200 MB 容器→宿主吞吐（Windows） | Kiri 255 MB/s；Docker Desktop 40 MB/s | S1 |

## 四、兼容与边界

| ID | 事实 | 关键数值 | 来源 |
|---|---|---|---|
| F-029 | 通过注册 `kiri` Docker context 复用现有 `docker` CLI、Compose、buildx | — | S1 |
| F-030 | 容器命令覆盖 run/create/start/stop/kill/rm/exec/logs/attach/wait/rename/pause/update/stats/top/diff/export/commit/cp/ps/inspect | 20+ 子命令 | S1/S3 |
| F-031 | 安全默认值包含 Docker 默认 capabilities 与默认 seccomp；支持 `--cap-add/drop`、`--privileged`、`--read-only`、`no-new-privileges` | — | S1/S3 |
| F-032 | privileged 与 seccomp=unconfined 容器仍被禁止访问 vsock 与 io_uring | 2 项限制 | S3 |
| F-033 | 已知限制：无 CIFS/SMB 卷；buildx 不支持多平台 manifest list；`--add-host host-gateway` 在 BuildKit 下失败；构建无法访问 registry 时提示为 not found | 4 项 | S3 |
| F-034 | 发布物经 Developer ID 签名与公证；自更新校验 SHA-256 与签名 | — | S1/S3 |
| F-035 | HN 讨论（2026-11-15）95 分、37 条评论；评论含"两周约 20 万行""基准使用热缓存镜像""与 Podman/Colima 对比不足"三类质疑 | 95 / 37 | S5 |

## 五、缺口（本报告未取得的事实）

| 编号 | 缺口 | 影响 |
|---|---|---|
| GAP-01 | 未给出最低宿主内核版本与必需内核配置项清单 | Python 方案无法据此设定前置检查 |
| GAP-02 | 未说明 rootless / 非 root 运行方式 | 影响权限模型与 overlay 方案 |
| GAP-03 | 未给出多租户或强隔离场景的定位 | 影响"是否可替代生产 Docker"的判断 |
| GAP-04 | 未提供真实负载（nginx/postgres/build）的启动与稳态数据 | 2.55 ms 的适用范围未知 |
| GAP-05 | guest 内核 10 MB 的逐项构成未公开在文档中 | 无法验证"删出来"的具体比例 |
| GAP-06 | 未说明 Docker API 版本覆盖范围与未实现端点 | Python 兼容层的验收边界需自行定义 |

## G1 质量门检查

- [x] 事实 35 条（≥20）
- [x] 每条事实带来源编号（S1–S5）
- [x] 数字、版本、命令完整，未做四舍五入以外的加工
- [x] 未使用因果推断词（正文已用脚本扫描，仅"缺口/检查"段落含规则说明）
- [x] 官方自述与第三方评论分列（F-001~F-034 为官方口径，F-035 为 HN 评论）
- [x] 缺口单列，不用推测填补

> G1 结论：通过。事实层不含"因为/所以/导致"等因果连接，因果判断全部下沉到 02-insights。
