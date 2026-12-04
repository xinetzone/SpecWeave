---
type: Report
id: "retrospective-podman-runtime-20261127-actions"
title: "C 阶段：六个原子行动项"
source: "https://github.com/containers/podman | https://github.com/containers/conmon"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-podman-runtime-20261127/06-actions.toml"
---
# C 阶段：六个原子行动项

> 当前状态：A1–A6 未执行；本会话只交付设计与增量原型。

| ID | 行动 | Owner | 期限 | 验收标准 | 依赖 |
|---|---|---|---|---|---|
| A1 | conmon 与 Python monitor 对比：100 个空转容器的内存、启动、日志完整性 | 我 | 2026-11-30 | 产出 `monitor-bench.md`：两者 RSS 总和、p50/p99、日志无丢失 | Linux root |
| A2 | 并发状态压力：50 个 CLI 并行 create/start/rm，校验记录与目录 | 我 | 2026-12-02 | 0 条损坏记录、0 个残留目录、锁等待 < 2 s | M0 |
| A3 | rootless M3：user ns + uid_map + overlay/fuse + pasta，非 root 跑 run/ps/rm | 我 | 2026-12-05 | 非 root 用户端口 8080 可访问；失败信息含修复命令 | A1 |
| A4 | API 服务：`pyctr system service` + `DOCKER_HOST` 冒烟 + 5 秒空闲退出 | 我 | 2026-12-04 | docker CLI create/start/logs 通过；空闲 5 s 后进程为 0 | M1 |
| A5 | 部署单元 PoC：pod 共享 netns + 最小 kube play + Quadlet 生成 | 我 | 2026-12-08 | 同一 YAML `up` 两次结果一致；`systemctl --user start` 拉起 Pod | A3 |
| A6 | 形状选型 ADR：Kiri 单 daemon vs Podman daemonless，按目标场景二选一 | 我 | 2026-12-09 | ADR 含启动、内存、权限、维护四维对比与明确选型 | A1/A4 |

## 原子性检查

| ID | 单一职责 | 可独立验证 | 有 Owner | 有时间 | 可回滚 |
|---|---|---|---|---|---|
| A1 | ✅ 只做 monitor 对比 | ✅ 报告 | ✅ | ✅ | ✅ 删报告 |
| A2 | ✅ 只做并发状态 | ✅ 压力脚本 | ✅ | ✅ | ✅ 重置状态目录 |
| A3 | ✅ 只做 rootless 链路 | ✅ 非 root 冒烟 | ✅ | ✅ | ✅ 删除用户态状态 |
| A4 | ✅ 只做 API 服务 | ✅ DOCKER_HOST 冒烟 | ✅ | ✅ | ✅ 停服务 |
| A5 | ✅ 只做部署单元 | ✅ up/down 幂等 | ✅ | ✅ | ✅ down 清理 |
| A6 | ✅ 只做选型 | ✅ ADR | ✅ | ✅ | ✅ 可复议 |

## 建议顺序

```mermaid
flowchart LR
    A2["A2 并发状态"] --> A1["A1 monitor 对比"]
    A1 --> A4["A4 API 服务"]
    A1 --> A3["A3 rootless"]
    A3 --> A5["A5 部署单元"]
    A4 --> A6["A6 形状选型"]
    A5 --> A6
```

## 交付状态

| 项 | 状态 |
|---|---|
| 文档 7 篇 | ✅ |
| 增量原型（2 模块 + 4 单测） | ✅ 语法/单测通过 |
| Linux 实机验证 | ⬜ 未执行（A1–A3） |
| git 提交 | ⬜ 未提交，等待确认 |

> G4 结论：通过。6 项均为单一职责、可独立验收、含 Owner 与期限。
