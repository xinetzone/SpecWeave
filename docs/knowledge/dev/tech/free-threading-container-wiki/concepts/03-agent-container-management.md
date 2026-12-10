---
type: Example
title: "Agent 容器管理接口与最小生命周期"
category: tech
status: verified
date: 2026-12-10
source: "https://docs.docker.com/reference/cli/docker/ | https://docs.podman.io/en/latest/markdown/podman-run.1.html"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/dev/tech/free-threading-container-wiki/concepts/03-agent-container-management.toml"
---
# 03 Agent 管理接口：宿主机侧 CLI 与最小生命周期

> 读完你会知道：如何让 agent 用同一套命令管理 Docker/Podman 容器，而不把容器 socket 暴露给任务代码。

## 3.1 控制面与执行面分开

```mermaid
flowchart LR
    Agent["Agent / 编排器（宿主机进程）"] --> CLI["agent_container.py（参数数组与子命令适配）"]
    CLI --> Runtime["Docker 或 Podman（宿主机控制面）"]
    Runtime --> Container["Python 3.15t 容器（UID 65532 / 只读根）"]
    Container --> Workspace["独立 workspace 卷"]
    Container --> Home["独立 home 卷"]
```

图中 Agent 与 CLI 之间的边界是**本机进程调用**，不是网络 API。这里的“固定子命令”只减少了任意 shell 拼接，**不是资源授权白名单**：调用者仍可通过 `run --image`、`--workspace`、`--network` 与 `cp` 指定其他镜像、宿主路径或网络。CLI 也不提供远程认证、多租户授权、任务排队或审计持久化；如果要把它做成服务，必须在外层固定允许的名称/镜像/挂载/网络、补身份认证、策略校验、配额、审计与审批，不能直接把 argparse 暴露到网络，也不能让不可信 agent 在无外层策略时直接调用。

## 3.2 准备

宿主机需要：

- Python 3.10+（仅运行管理 CLI；它不依赖容器内的 3.15t）；
- 可用的 Docker CLI + Engine，或 Podman CLI + 已启动的连接/机器；
- 已按 [最小镜像构建](02-minimal-image-build.md) 构建镜像。

CLI 默认按 `docker`、`podman` 顺序查找。也可显式指定：

```bash
python agent_container.py --runtime podman ps
```

或设置：

```bash
export FT_CONTAINER_RUNTIME=podman   # PowerShell: $env:FT_CONTAINER_RUNTIME="podman"
```

全局 `--runtime` 要写在子命令之前。

## 3.3 最小操作闭环

以下示例假设当前位于 `examples/`，容器名使用默认 `py315t-agent`。

### 构建

```bash
python agent_container.py build --variant slim
python agent_container.py build --variant distroless
```

`slim` 默认标签为 `localhost/py315t-agent:3.15.3-slim`；`distroless` 自动使用对应 distroless 标签。可用 `--image` 覆盖。

### 创建并后台启动

```bash
# 使用命名卷保存 /workspace 与 /home/nonroot
python agent_container.py run --name py315t-agent

# 或将一个宿主机目录挂到 /workspace
python agent_container.py run --name py315t-agent \
  --workspace /absolute/path/to/project
```

默认策略：

| 项 | 默认值/行为 |
|---|---|
| CPU / 内存 / PID | 2 CPU、1 GiB、256；可按任务调整 |
| 根文件系统 | `--read-only` |
| Linux capabilities | `--cap-drop ALL` |
| 权限提升 | `no-new-privileges` |
| init | `--init`，帮助回收僵尸进程 |
| `/tmp` | 64 MiB tmpfs，可写，mode 1777 |
| `/workspace` | 命名卷 `<name>-workspace`，或用户指定 bind mount |
| `/home/nonroot` | 命名卷 `<name>-home`，用于 pip 用户安装与缓存 |
| 网络 | `bridge`；可用 `--network none` 完全断网 |
| 端口 | 不发布任何端口 |

### 执行命令

`exec` 后用 `--` 分隔容器命令与 CLI 参数：

```bash
python agent_container.py exec py315t-agent -- python3.15t -VV
python agent_container.py exec py315t-agent -- python3.15t /usr/local/bin/verify_runtime.py
python agent_container.py exec py315t-agent -- python3.15t -c "import sys; print(sys._is_gil_enabled())"
```

需要交互式 TTY 时加 `--tty`；自动化任务不要分配 TTY。`exec` 不经过 shell，因此管道、重定向、通配符不会由宿主机或容器 shell 解释。需要这些能力时，显式执行：

```bash
python agent_container.py exec py315t-agent -- sh -c 'python3.15t script.py > result.json'
```

但这只适用于你信任的固定脚本；不要把未转义的用户输入拼进 `sh -c`。

### 文件交换

```bash
# 宿主机 → 容器
python agent_container.py cp ./input.py py315t-agent:/workspace/input.py

# 容器 → 宿主机
python agent_container.py cp py315t-agent:/workspace/result.json ./result.json
```

`cp` 直接转发给 Docker/Podman，不解析或改写路径。agent 应把交换范围限制在 `/workspace`，避免复制 `/etc`、`/opt/python` 或宿主机路径。

### 状态、日志、停止与删除

```bash
python agent_container.py verify py315t-agent
python agent_container.py status py315t-agent
python agent_container.py logs py315t-agent --tail 100
python agent_container.py stop py315t-agent --time 10
python agent_container.py start py315t-agent
python agent_container.py restart py315t-agent
python agent_container.py stop py315t-agent --time 10   # 非强制 rm 前先停止
python agent_container.py rm py315t-agent
```

`status` 输出精简 JSON，包括 running、exit code、CPU/内存/PID、只读根、网络模式。`logs` 不持续 follow，避免阻塞 agent。`rm` 默认不强制删除运行中的容器，也不删除数据卷。

如确认不再需要数据，再由人或更高层策略显式删除：

```bash
docker volume rm py315t-agent-workspace py315t-agent-home
# 或 podman volume rm ...
```

## 3.4 一次可验收的 agent 任务

建议把任务协议固定为四步：

1. **前置检查**：`status` 确认容器 running；`verify` 确认 FT/GIL。
2. **输入投递**：`cp` 到 `/workspace`，或直接挂载受控项目目录。
3. **执行与收集**：`exec` 运行固定入口，将结果写到 `/workspace`；`cp` 取回结果与日志。
4. **状态回收**：再次 `status`，按策略 `stop` 或 `rm`；保留卷直到明确清理。

验收条件不是“命令退出 0”这么简单，还应包括：

- 输出文件存在且格式可解析；
- `verify` 在依赖导入后仍为 GIL off，或明确记录回退；
- 容器没有因 OOM/段错误退出；
- 结果只来自 `/workspace`，没有读取宿主机敏感路径；
- 停止后容器不再 running，删除后名称可重新创建。

## 3.5 与 Compose 的关系

固定长期运行的服务更适合使用 {download}`compose.yaml <../examples/compose.yaml>`：

```bash
docker compose up -d
docker compose exec py315t-agent python3.15t /usr/local/bin/verify_runtime.py
docker compose logs --tail=100
docker compose down          # 默认保留命名卷
```

Podman 可使用 `podman compose`，但实际 provider（docker-compose、podman-compose 等）和版本需单独验证。Compose 文件中的 `healthcheck` 在支持它的引擎/格式中运行；Podman OCI 构建可能忽略镜像内 HEALTHCHECK 的问题，不会影响这里显式定义的探针命令。

---

- 上一篇 [最小镜像构建](02-minimal-image-build.md)｜下一篇 [安全边界与运维](04-security-and-operations.md)
- 返回 [知识包总览](../index.md)
