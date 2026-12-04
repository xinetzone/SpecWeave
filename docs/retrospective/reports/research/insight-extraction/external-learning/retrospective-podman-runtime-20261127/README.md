---
type: Report
id: "retrospective-podman-runtime-20261127-readme"
title: "Podman 运行时：学习、洞察与 Python 可实现方案（Kiri 对照版）"
source: "https://github.com/containers/podman | https://github.com/containers/conmon | https://docs.podman.io"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-podman-runtime-20261127/README.toml"
---
# Podman 运行时：学习、洞察与 Python 可实现方案（Kiri 对照版）

> 上一份报告拆的是 Kiri（单 daemon、零 shim、API 优先）。这一份把对象换成 Podman：**无全局 daemon、每容器一个 conmon、CLI 优先、rootless 优先**。
> 目标不变：萃取可迁移模式，并回答"用 Python 能落地到什么程度"。

## 一句话结论

Podman 的 "daemonless" 不是"没有常驻进程"，而是**把全局守护进程换成每容器一个最小 monitor（conmon）**。它真正可复制的四个决定是：无全局 daemon + 状态落盘、每容器单 monitor、CLI 与 API 双轨兼容、rootless 作为默认路径。Python 能复刻状态层、CLI、monitor 与 API 服务；但 Python 写的 monitor 每个约 20–30 MB，"省内存"这一条必须靠复用系统 conmon，而不是自己再写一个 Python 守护进程。

| 维度 | Kiri | Podman | Python 取舍 |
|---|---|---|---|
| 进程模型 | 1 个全局 daemon，0 shim | 0 全局 daemon，1 conmon/容器 | 二选一，或混合（CLI 无 daemon + 外部 conmon） |
| 兼容策略 | Docker API 优先 | Docker 兼容 CLI 优先，API 服务可选 | CLI 映射成本低，API 子集复用 Kiri 原型 |
| 权限模型 | 单 VM / 宿主 root | rootless 默认 | rootless 优先，rootful 作为补充 |
| 编排单元 | 无（只有容器） | pod / kube play / Quadlet | 先做 pod 共享 netns，Quadlet 后置 |
| 体积/启动 | 10 MB 内核、2.5 ms | 无官方数字 | 不设定毫秒目标，先保证正确性与空闲零进程 |

## 阅读顺序

1. [01-facts.md](01-facts.md)：35 条 Podman 事实（含 conmon、API、rootless 限制）。
2. [02-insights.md](02-insights.md)：4 条洞察（daemonless 的真实含义、双轨兼容、rootless-first、部署单元）。
3. [03-extraction.md](03-extraction.md)：4 个模式 + Python 可行性矩阵。
4. [04-python-blueprint.md](04-python-blueprint.md)：**核心交付物**，pyctr-podman 方案（daemonless + monitor + 可选 API）。
5. [05-adversarial-review.md](05-adversarial-review.md)：14 条攻击、7 条采纳修正。
6. [06-actions.md](06-actions.md)：6 个原子行动项。
7. [prototype/](prototype/)：增量原型（`daemonless.py` + `monitor.py`，4 项单测通过）。
8. [Kiri 报告](../retrospective-kiri-container-runtime-20261127/README.md)：共享的 registry/layers/linux/cgroup/api 模块与单跳执行模型。

## 方法论执行摘要

| 项 | 值 |
|---|---|
| 会话 | `sc-20261127-podman-runtime` |
| 场景 | 知识沉淀（外部技术学习）+ 方案设计 |
| 链路 | R → I → E → F（Python 边界）→ V → C |
| 质量门 | G1 35 条事实 ✅ / G2 4 条四元组 ✅ / G3 4 个模式 ✅ / G4 6 个行动项 ✅ / V 14 条采纳 7 条 ✅ |

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261127-podman-runtime | msg=同一方法论换对象：Podman 运行时 | ctx={"scenario":"knowledge","topic":"podman-runtime","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261127-podman-runtime | msg=与 Kiri 报告同链路，差异在对象与 Python 方案 B | ctx={"chain":"R-I-E-F-V-C"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E0 | event=CONCEPT_COMPLETED | session=sc-20261127-podman-runtime | msg=萃取 4 模式：无全局守护/单容器 monitor/双轨兼容/rootless-first/声明式单元 | ctx={"patterns":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=C0 | event=CHAIN_COMPLETED | session=sc-20261127-podman-runtime | msg=交付 7 篇文档 + 增量原型 | ctx={"files":12}
```

## 来源清单

| ID | 来源 | 用途 | 抓取时间 |
|---|---|---|---|
| S1 | https://github.com/containers/podman （README） | 范围、无 daemon、组件、rootless、发布节奏 | 2026-11-27 16:26 |
| S2 | https://github.com/containers/conmon （README） | conmon 的 double-fork、日志、退出码职责 | 2026-11-27 16:26 |
| S3 | https://github.com/containers/podman/blob/main/rootless.md | rootless 的硬限制清单 | 2026-11-27 16:26 |
| S4 | https://docs.podman.io/en/latest/markdown/podman-system-service.1.html | API 服务、socket activation、安全模型 | 2026-11-27 16:26 |
| S5 | https://github.com/containers/podman/blob/main/transfer.md | docker → podman 命令映射 | 2026-11-27 16:26 |
| S6 | https://docs.podman.io/en/latest/markdown/podman-kube-play.1.html | kube play 支持的资源与卷类型 | 2026-11-27 16:26 |
| S7 | https://docs.podman.io/en/latest/markdown/podman-systemd.unit.5.html | Quadlet 单元类型与搜索路径 | 2026-11-27 16:26 |
| S8 | https://api.github.com/repos/containers/podman/releases/latest | 最新版本 v6.2.1（2026-11-24） | 2026-11-27 16:26 |

## 未核验清单

1. 未阅读 Podman/Go 源码，实现细节来自官方 README、man page 与文档。
2. 未在自己的机器上复跑 Podman 基准；Podman 官方未发布统一性能数字，本报告不编造。
3. conmon 的实际 RSS 未实测；"低内存"来自官方自述与 C 实现。
4. 未验证 kube play/Quadlet 的全部资源类型，只按 man page 记录。
5. 增量原型只在 Windows 做语法与状态层单测；Linux 路径未实机验证。

## 目录结构

```text
retrospective-podman-runtime-20261127/
├── README.md                  # 本文件
├── index.md
├── 01-facts.md                # 35 条事实
├── 02-insights.md             # 4 条洞察
├── 03-extraction.md           # 4 个模式 + 矩阵
├── 04-python-blueprint.md     # pyctr-podman 方案
├── 05-adversarial-review.md   # V 阶段
├── 06-actions.md              # 6 个行动项
└── prototype/
    ├── README.md
    ├── pyctr/daemonless.py    # 无 daemon 前端 + 状态层
    ├── pyctr/monitor.py       # conmon 形状的 monitor
    └── tests/test_daemonless.py
```
