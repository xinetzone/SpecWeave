---
type: Report
id: "retrospective-kiri-container-runtime-20261127-actions"
title: "C 阶段：六个原子行动项"
source: "https://github.com/libracoder/kiri | https://docs.runkiri.com"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-kiri-container-runtime-20261127/06-actions.toml"
---
# C 阶段：六个原子行动项

> 原子标准：单一职责、可独立验证、有 Owner、有时间、可独立交付/回滚。
> 当前状态：A1–A6 均未执行（本会话只交付设计与原型骨架）。

| ID | 行动 | Owner | 期限 | 验收标准 | 依赖 |
|---|---|---|---|---|---|
| A1 | 在 Linux 6.x 机器跑通 M0：clone3 + overlay + pivot_root + exec `/bin/sh` | 我 | 2026-11-29 | `sudo python -m pyctr run --memory 64M alpine /bin/sh -c 'echo ok'` 输出 `ok`，退出码 0，日志落盘 | Linux root、内核 ≥5.7 |
| A2 | 用官方 `docker` CLI 对 pyctr 跑冒烟矩阵，输出失败端点清单 | 我 | 2026-12-03 | `create/start/wait/logs/ps/rm/stop` 七项全绿；未实现端点均返回 501 且有 message | A1 |
| A3 | 建立基准脚本：冷/热两档 + alpine/nginx，30 次 p50/p99，与 Docker Engine 同机对比 | 我 | 2026-12-05 | 产出 `bench.md`：每格含镜像、缓存状态、p50、p99、RSS；结论分维度表述 | A2 |
| A4 | 安全基线评审：seccomp 白名单草案、socket 权限、rootless 降级路径、威胁模型 1 页 | 我 | 2026-12-06 | 文档列明"可抵御/不可抵御"清单；socket 权限 0660；rootless 行为有明确定义 | A1 |
| A5 | 网络方案 ADR：root 下 nftables DNAT vs 用户态代理，二选一并记录吞吐代价 | 我 | 2026-12-08 | ADR 含吞吐实测、故障模式、回滚方案；与 04 D7 一致 | A3 |
| A6 | 生产路径决策：继续 pyctr 还是"Python 控制面 + youki/runc 数据面" | 我 | 2026-12-10 | 一页对比：启动、内存、安全、维护成本；给出明确选型 | A3/A4 |

## 每个行动项的原子性检查

| ID | 单一职责 | 可独立验证 | 有 Owner | 有时间 | 可独立回滚 |
|---|---|---|---|---|---|
| A1 | ✅ 只验证 M0 执行链 | ✅ 一条命令 | ✅ | ✅ | ✅ 删除容器目录 |
| A2 | ✅ 只做 API 兼容验收 | ✅ 七项矩阵 | ✅ | ✅ | ✅ 不改引擎代码 |
| A3 | ✅ 只做基准 | ✅ bench.md | ✅ | ✅ | ✅ 删除报告 |
| A4 | ✅ 只做安全评审 | ✅ 清单 | ✅ | ✅ | ✅ 文档回滚 |
| A5 | ✅ 只做网络选型 | ✅ ADR | ✅ | ✅ | ✅ 决策可复议 |
| A6 | ✅ 只做生产路径决策 | ✅ 对比页 | ✅ | ✅ | ✅ 不影响原型 |

## 建议执行顺序

```mermaid
flowchart LR
    A1["A1 M0 跑通"] --> A2["A2 CLI 冒烟"]
    A1 --> A4["A4 安全基线"]
    A2 --> A3["A3 基准"]
    A3 --> A5["A5 网络 ADR"]
    A3 --> A6["A6 生产路径"]
    A4 --> A6
```

## 交付状态

| 项 | 状态 |
|---|---|
| 文档 7 篇（README + 01–06） | ✅ 已落盘 |
| 原型骨架（7 模块 + 9 单测） | ✅ 语法/导入通过，单测 8 通过 1 跳过 |
| Linux 实机验证 | ⬜ 未执行（A1） |
| git 提交 | ⬜ 未提交，等待确认 |

> G4 结论：通过。6 个行动项均为单一职责、可独立验收、含 Owner 与期限；未把"写文档"和"跑验证"混在同一项里。
