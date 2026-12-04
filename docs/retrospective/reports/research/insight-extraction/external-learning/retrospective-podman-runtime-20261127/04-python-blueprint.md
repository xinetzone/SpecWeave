---
type: Report
id: "retrospective-podman-runtime-20261127-python-blueprint"
title: "F+方案：用 Python 实现 Podman 形状的运行时（pyctr-podman）"
source: "https://github.com/containers/podman | https://github.com/containers/conmon | https://docs.podman.io"
x-toml-ref: "../../../../../../../.meta/toml/docs/retrospective/reports/research/insight-extraction/external-learning/retrospective-podman-runtime-20261127/04-python-blueprint.toml"
---
# F+方案：用 Python 实现 Podman 形状的运行时（pyctr-podman）

## 0. 结论先行

把上一份 Kiri 方案的"单进程引擎"换成"无全局 daemon + 每容器 monitor"，就得到 Podman 形状。Python 适合做**CLI、状态层、monitor 编排、可选 API 服务**；不适合做 monitor 本体（解释器内存会吃掉 daemonless 的收益）。因此推荐组合：

- 默认：Python CLI + **系统 conmon** 作为每容器 monitor + 复用 Kiri 原型的 `clone3/overlay/cgroup` 执行层。
- 无 conmon 环境：退化为 Python monitor，明示每个容器 20–30 MB 的代价。
- 可选：`pyctr system service` 提供 Docker API 子集，socket activation，空闲 5 秒退出。

一句话取舍：**用 Python 买"无 daemon 的开发体验"，用 conmon 买"每容器低内存"，两者都不牺牲正确性。**

## 1. 目标与非目标

| 类型 | 内容 |
|---|---|
| G1 | 空闲时全局相关进程数 = 0；每个运行容器恰好 1 个 monitor |
| G2 | CLI 高频命令可用：run/ps/logs/exec/stop/rm/pull/images |
| G3 | 状态可并发：50 个 CLI 并行操作后记录全部可解析 |
| G4 | 可选 API 服务：`DOCKER_HOST=unix://...` 后 create/start/logs 可用 |
| G5 | rootless 链路可用：非 root 用户 run/ps/rm，端口 ≥1024 |
| N1 | 不实现 CRI、checkpoint/restore、跨主机编排 |
| N2 | 不追求启动毫秒数或固定内存上限 |
| N3 | 不实现完整 kube YAML 字段 |
| N4 | 不用 Python 重写图像/存储的完整生态，只做最小可用 |

## 2. 第一性原理：六条公理

| 公理 | 内容 | 约束 |
|---|---|---|
| A1 | 容器的本质不变：进程 + 命名空间 + cgroup + rootfs + 安全标签 | 执行层可复用 Kiri 原型 |
| A2 | 无全局 daemon 时，状态必须持久化到磁盘，任何 CLI 调用都能恢复上下文 | 需要文件锁与原子写 |
| A3 | 容器需要一个父进程来收尸、持日志、转发信号 | 每容器至少一个 monitor |
| A4 | monitor 的常驻内存直接乘容器数 | 解释型 monitor 在高密度下不可接受 |
| A5 | 兼容有两类用户：交互用户认 CLI，自动化认 API | 状态层共享，入口分开 |
| A6 | rootless 的能力边界由内核与 sysctl 决定，不由代码决定 | 先列限制，再写实现 |

由 A3 + A4 得到本方案最重要的决定：**monitor 不用 Python 写默认路径**。Python 只负责"生成并监督 monitor"，monitor 本体用 conmon。

## 3. 架构

```mermaid
flowchart LR
    U["用户 / 脚本"] --> CLI["pyctr CLI<br/>每次执行即进程"]
    CLI -->|"flock + 原子写"| ST["状态目录<br/>containers/<id>/"]
    CLI -->|"fork/exec"| MON["conmon（或 pyctr-monitor）"]
    MON -->|"clone3"| C["容器 PID 1"]
    MON -->|"日志/退出码"| ST
    API["pyctr system service<br/>按需启动"] --> ST
    API -->|"create/start"| MON
    DOCKER["docker CLI"] -->|"DOCKER_HOST"| API
```

关键点：CLI 与 API 不各自维护状态，都通过同一 `Store` 读写；monitor 不解析高层语义，只负责"看住一个容器"。

## 4. 状态布局与并发

```text
<data_dir>/
├── images/                  # 复用 Kiri 原型的镜像与层
└── containers/
    ├── .lock                # 全局 flock
    └── <id>/
        ├── container.json   # 记录：id/name/spec/status/pid/monitor_pid/exit_code
        ├── image            # image_id
        ├── stdout.log
        ├── stderr.log
        ├── exit.json        # 可选：monitor 写出的退出详情
        └── rootfs/{upper,work,merged}
```

并发规则：

1. 所有写操作持有 `fcntl.flock(LOCK_EX)`。
2. 写入先写 `.tmp`，`os.replace` 原子替换。
3. 读操作允许无锁，但必须容忍"读到上一版"；解析失败重试一次。
4. `rm` 先标记 `removing`，再删目录，避免并发 `start` 把容器拉回来。

## 5. 模块：复用 + 增量

| 模块 | 来源 | 作用 | 增量 |
|---|---|---|---|
| registry.py | Kiri 原型 | 拉取 manifest/layers | 无 |
| layers.py | Kiri 原型 | 解包 + whiteout | 无 |
| linux.py | Kiri 原型 | clone3/mount/pivot_root | 无 |
| cgroup.py | Kiri 原型 | cgroup v2 限额 | 无 |
| runtime.py | Kiri 原型 | 单跳执行与 `_enter_container` | 抽出可复用函数 |
| api.py | Kiri 原型 | Docker API 子集 | 作为 `system service` 挂载 |
| **daemonless.py** | 本报告新增 | Store、detach、ps/logs/stop/rm | 新增 |
| **monitor.py** | 本报告新增 | conmon 形状的 Python 兜底 monitor | 新增 |
| cli.py | Kiri 原型改造 | 子命令：run/ps/logs/rm/pull/system | 增加 detach 与 service |

代码量预算：复用约 1100 行，新增约 350 行，总规模仍在 1500 行量级。

## 6. 双轨兼容

**CLI（第一优先）**

| 命令 | 行为 | 里程碑 |
|---|---|---|
| `pyctr run [-d] IMAGE CMD` | 创建 + 启动；`-d` 时 CLI 退出、monitor 留下 | M1 |
| `pyctr ps [-a]` | 读状态目录 | M1 |
| `pyctr logs [-f] ID` | 读日志文件，`-f` 轮询 | M1 |
| `pyctr stop/kill/rm ID` | 信号 + 清理 | M1 |
| `pyctr pull/images` | 复用镜像层 | M1 |
| `pyctr exec ID CMD` | setns + fork + pty | M3 |
| `pyctr system service` | 启动 API 服务 | M2 |

**API（第二优先，按需）**

| 端点 | 说明 | 里程碑 |
|---|---|---|
| `/_ping`、`/version`、`/info` | 版本协商与最小信息 | M2 |
| `/containers/create|start|wait|logs|json` | 复用 Kiri 的 `api.py` | M2 |
| `/images/create|json` | 拉取/列表 | M2 |
| 其他 | 501 + message | M2 |

**兼容验收**：`alias docker=pyctr` 跑通 run/ps/logs/rm；`DOCKER_HOST=unix://$XDG_RUNTIME_DIR/pyctr/pyctr.sock docker compose up` 至少 create/start 成功（Compose 的网络端点可能 501，M3 再补）。

## 7. 启动时序（detach）

```mermaid
sequenceDiagram
    participant U as 用户
    participant CLI as pyctr CLI
    participant S as 状态目录
    participant M as conmon/monitor
    participant K as kernel
    U->>CLI: pyctr run -d alpine sleep 100
    CLI->>S: 创建记录（status=created）
    CLI->>M: fork/exec monitor --id ...
    M->>K: mkdir cgroup + clone3
    K-->>M: 容器 PID 1
    M->>S: 原子写 status=running, pid, monitor_pid
    CLI->>S: 轮询到 running
    CLI-->>U: 输出容器 ID（CLI 退出）
    Note over M: 持日志、转发信号、waitpid
    M->>S: 写 status=exited, exit_code
```

## 8. 代码骨架（节选）

**8.1 原子更新 + 文件锁**

```python
with store.locked():                     # fcntl.flock(LOCK_EX)
    record = json.loads(path.read_text())
    record.update(status="running", pid=pid)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, indent=2))
    os.replace(tmp, path)                # 原子替换
```

**8.2 detach 启动**

```python
process = subprocess.Popen(
    [sys.executable, "-m", "pyctr.monitor", "--data-dir", data_dir, "--id", cid],
    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL, start_new_session=True, close_fds=True,
)
store.update(cid, monitor_pid=process.pid, status="starting")
```

**8.3 monitor 的职责边界**

```python
pid = linux.spawn(flags, cgroup_fd, entry)   # 只做一次
write_state(status="running", pid=pid, monitor_pid=os.getpid())
forward SIGTERM/SIGINT/SIGHUP → os.kill(pid, signum)
_, status = os.waitpid(pid, 0)
write_state(status="exited", exit_code=os.waitstatus_to_exitcode(status))
```

**8.4 选 conmon 而不是 Python monitor**

```python
if shutil.which("conmon"):
    argv = ["conmon", "--cid", cid, "--log", str(directory / "stdout.log"),
            "--exit-dir", str(directory), "--runtime", "crun", ...]
else:
    argv = [sys.executable, "-m", "pyctr.monitor", ...]
```

## 9. rootless 路径

| 步骤 | 做法 | 失败时的提示 |
|---|---|---|
| 用户命名空间 | `unshare(CLONE_NEWUSER)`；父进程写 `uid_map/gid_map`；`setgroups=deny` | 检查内核 `CONFIG_USER_NS` 与发行版限制 |
| 从属 UID | 读 `/etc/subuid`、`/etc/subgid` | 给出 `usermod --add-subuids` 命令 |
| 存储 | 内核 ≥5.12 用原生 overlay；否则 fuse-overlayfs；仅 overlay/VFS | 检测并明确降级路径 |
| 网络 | 默认 pasta；端口转发 rootlessport；容器互连按 pasta 规则 | 说明不能绑 <1024，给出 sysctl 或代理方案 |
| cgroup | cgroup v2 + systemd 委派；v1 明确无限制 | `systemd-run --user --scope` 检查 |
| 设备节点 | 不支持 `mknod` | 建议 rootful 或挂载已有设备 |

## 10. 性能预算（自测回填，不引用官方）

| 指标 | 目标 | 测量方式 |
|---|---|---|
| CLI `run --rm`（镜像已缓存） | ≤ 300 ms | 20 次 p50/p99 |
| detach 启动返回 ID | ≤ 150 ms | 20 次 p50/p99 |
| 空闲全局进程 | 0 | `pgrep -f pyctr` |
| 每运行容器进程 | 1 | `ps` 计数 |
| monitor RSS（conmon） | 实测回填（预期个位数 MB） | `/proc/<pid>/status` |
| monitor RSS（Python 兜底） | ≤ 30 MB，且文档标明 | 同上 |
| 100 容器空转内存 | 实测回填 | 两者对比 |
| `ps` 100 容器 | ≤ 100 ms | 状态目录读取 |

## 11. 里程碑

| 里程碑 | 内容 | 验收 | 预计 |
|---|---|---|---|
| M0 | Store + 原子写 + 并发单测 | 4 项单测通过（已达成） | 0.5 天 |
| M1 | detach 启动 + conmon 接入 + logs/ps/rm | `pyctr run -d alpine sleep 100` 后 CLI 退出、容器仍在 | 2 天 |
| M2 | CLI 8 命令 + 可选 API 服务 | `alias docker=pyctr` 冒烟；`DOCKER_HOST` 冒烟 | 3 天 |
| M3 | rootless + exec + 端口 ≥1024 | 非 root 用户完整链路 | 3 天 |
| M4 | pod 共享 netns + 最小 kube play + Quadlet 生成 | `systemctl --user start` 拉起 Pod；`up` 幂等 | 3 天 |

## 12. 测试策略

| 层级 | 内容 | 环境 |
|---|---|---|
| 单元 | 状态并发、原子写、CLI 参数映射 | 任意 OS |
| 集成 | detach/monitor/logs/stop/rm | Linux root |
| rootless | user ns + subuid + overlay/fuse | Linux 非 root |
| 兼容 | docker CLI + DOCKER_HOST | Linux |
| 压力 | 100 容器 + 50 并发 CLI | Linux |
| 幂等 | kube play up/down ×2 | Linux |

## 13. 风险与缓解

| ID | 风险 | 缓解 |
|---|---|---|
| R1 | Python monitor 内存吃掉 daemonless 收益 | 默认 conmon；Python 仅兜底并标注 |
| R2 | 并发 CLI 状态损坏 | flock + 原子 replace + 压力测试 |
| R3 | rootless 限制被低估 | 能力表 + 可操作错误信息；M3 单独验收 |
| R4 | API 服务重新引入常驻 daemon | 可选子命令 + socket activation + 5 秒超时 |
| R5 | CLI 命令面太广做不完 | 只承诺 8 个高频命令，其余 501/未实现 |
| R6 | 镜像/存储生态差异 | 复用 Kiri 原型，限定 overlay/VFS |
| R7 | pod/kube 范围蔓延 | 只做 Pod/ConfigMap/Secret/PVC 最小集 |
| R8 | 依赖 conmon 版本差异 | 检测版本；不支持时回退 Python monitor |
| R9 | Python 启动慢影响短命令 | 延迟导入、`-X importtime` 优化、`ps` 只读 JSON |
| R10 | socket 权限过大 | 0660 + 专用组；禁止默认 TCP |

## 14. 与 Kiri / Podman / Docker 对照

| 维度 | Kiri | Podman | pyctr-podman | Docker |
|---|---|---|---|---|
| 全局 daemon | 1 | 0 | 0 | 1（dockerd） |
| 每容器进程 | 0 | 1（conmon） | 1（conmon/兜底） | shim + runtime 生命周期进程 |
| 兼容入口 | Docker API | CLI 优先 + API 可选 | CLI 优先 + API 可选 | 原生 |
| rootless | 无（单 VM/宿主） | 默认 | M3 起支持 | 需 root daemon |
| 部署单元 | 无 | Pod/kube/Quadlet | M4 最小 Pod + Quadlet | Compose |
| 语言 | Rust | Go | Python + C(conmon) | Go |

## 15. 不该抄的部分

1. **用 Python 重写 conmon**：C 的 2 MB 与 Python 的 25 MB 是数量级差异。
2. **完整 Netavark/Aardvark 栈**：M3 先用 pasta/rootlessport，自研网络后置。
3. **CRIU checkpoint/restore**：需要 root 与内核支持，超出原型范围。
4. **完整 kube YAML 兼容**：字段长期漂移，只做最小子集并告警。
5. **Podman machine**：macOS/Windows 的 VM 管理是独立工程。
6. **Buildah 级构建**：构建交给 buildx/BuildKit 或 Podman 本身。
