---
id: "jupyter-podman-client-deploykit-overlay"
title: "工作负载叠加层：xmnn-deploy-kit（deploykit.*）"
source: "README.md#工作负载叠加层xmnn-deploy-kitdeploykit-命令"
---
# 工作负载叠加层：xmnn-deploy-kit（deploykit.* 命令）

第四个声明式栈 **`deploykit.*`** 是 client-overlay-scaffold **形态 A 的极薄
变体**：在镜像消费端 `localhost/jupyter-podman-client:latest`（**基底已自带
podman + podman-compose + podman-py**）之上只补装 xmflow 解压硬依赖 `zstd`，
运行期把 `xmnn_deploy_kit` 交付包**整目录** bind 挂载进容器（镜像构建期零接触
交付资产）。

> **目标场景**：无法在宿主 `pip install -e tasks/pyproject.toml` 装出 `xmsdk`
> 的**受限服务器**——把交付包挂进容器，用容器内自带 podman 跑 `xmsdk setup` /
> `xmsdk compile` 等 xmflow 流程（合成运行镜像、编译模型）。

```bash
# apps/containers/client
pip install -e ".[compose]"           # 与 quant/native/monetize 同一个可选依赖
invoke deploykit.build                # 构建极薄叠加镜像（补装 zstd，含能力守卫）
invoke deploykit.up --skip-build      # 用上一步镜像起栈（up 恒 --no-build，C16）
invoke deploykit.smoke                # 守卫 + 挂载/宿主 podman/xmsdk 运行期校验
invoke deploykit.save                 # 导出本栈镜像归档（tar.gz + manifest/SHA256）
# 无网受限服务器：invoke deploykit.load --path <归档.tar.gz> && invoke deploykit.up --offline
# 进栈跑交付流程：
podman exec -it -u devuser xmnn-deploy-kit bash
#   容器内（PYTHONPATH 已含交付包，默认解释器 main env 免安装即用）：
#   python -c 'from xmsdk.cli import main; main()' --list
#   或 pip install -e /workspace/xmnn_deploy_kit/tasks && xmsdk setup
invoke deploykit.down
```

- **极薄叠加**：本层只补 `zstd`；podman 栈全部来自基底 client，镜像增量极小。
- **交付包运行期挂载**：`DEPLOYKIT_SRC_PATH`（默认整目录
  `xmnn_deploy_kit/`，含 `tasks/` 的 xmsdk 源码树、`xmflow_assets/` 基座归档与
  wheel、`cpp_examples/`、`doc/`）经 bind 挂到 `/workspace/xmnn_deploy_kit`；
  `PYTHONPATH=/workspace/xmnn_deploy_kit/tasks/python` 使 `import xmsdk` 免安装生效。
- **构建参数单一事实源（C15）**：pip 源、apt 源与基底走 `.env` 的 `PIP_MIRROR` /
  `APT_MIRROR` / `BASE_IMAGE`，与 `up` 内联构建、compose 段同键（见
  [02-invoke-reference.md](02-invoke-reference.md#参数契约)）。
- **构建执行者唯一（C16）**：`deploykit.up` 恒 `up -d --no-build`，镜像只由内核构建。
  默认 `deploykit.up` 内联构建一次即起容器；`--skip-build` 不做任何构建，故要求本地
  已有镜像（缺失立即 Exit 1，指引 `deploykit.up` / `deploykit.build`）。
- **离线镜像归档（`supports_offline`）**：`invoke deploykit.save` 导出
  `localhost/xmnn-deploy-kit:latest` 归档（`<镜像名末段>-<short_id>-<时间戳>.tar.gz`
  + `manifest.txt` SHA256，`gzip -t` 完整性校验）；受限服务器
  `invoke deploykit.load --path <归档.tar.gz>` 导入后 `invoke deploykit.up --offline`
  （离线模式拒绝构建，要求本地已有镜像；`DEPLOYKIT_OFFLINE` 为三态单一事实源）。
  产品级客户离线交付骨架（底座/载荷分离 + relpack + `xmnnctl`）另见独立应用
  [../../offline-delivery/](../../offline-delivery/README.md)。
- 端口默认 **2225/8893**（与 quant 2222/8888、native 2223/8890、monetize 2224/8892 错开）。
- compose 公共段（rootless 三必需、凭证四变量、公共 labels/restart、
  `network_mode: bridge`、`logging: k8s-file`）由四栈共享的
  [../_shared/base-rootless.yaml](../overlays/_shared/base-rootless.yaml)
  经 extends 单一提供，栈 compose.yaml 只写 deploykit 专属字段
  （image/build/ports/两个必选 bind + 可选 socket opt-in/`PYTHONPATH`/组件 label）。
- **B-scheme 宿主 daemon 直通（默认关闭、显式 opt-in）**：默认不挂载宿主
  `/run/user/<UID>/podman/podman.sock`。需要 `xmsdk setup` 的 `podman load` /
  `podman build` 复用宿主 daemon 时，在 `.env` 设 `HOST_PODMAN_SOCK=auto`（invoke
  按运行期 UID 推导真实路径）或绝对路径，invoke 据此追加
  `compose.host-sock.yaml` 并注入实际路径；socket 源缺失**硬失败**
  （`create_host_path: false`，禁止误建目录冒充 socket）。显式开启属高风险：
  容器内任意进程可全权控制宿主 rootless daemon，长期收敛方向为宿主侧白名单
  代理（仅放行 `images/load|tag|save|inspect|json`、`_ping`，禁 `build`/`run`）。
- **SSH host key 持久化**：命名卷 `deploykit-ssh-host-keys` 挂
  `/var/lib/jpman/ssh-host-keys`，`down/up` 重建容器**不再轮换主机指纹**；仅
  `down --volumes` 清除。`deploykit-userlocal`（`~/.local`，pip --user/editable
  落点）与 `deploykit-jupyter`（登录态）同为持久卷，且后者是前者的嵌套子挂载。
- **两条硬约束**：① 宿主交付包路径不可为 **UNC 网络路径**（容器引擎
  `unsupported UNC path`，xmflow 亦显式拒绝前导 `\\`）；② 需 **zstd**（xmflow
  解压基座归档的硬依赖，本叠加层已补装）。
- Windows 原生自动桥接同 quant/native（`COMPOSE_WSL_DISTRO` 可指定发行版 / `none` 关闭回退门禁）。
- 完整说明：[overlays/xmnn-deploy-kit/README.md](../overlays/xmnn-deploy-kit/README.md)；
  AI 硬约束 [.agents/rules/deploykit-overlay.md](../.agents/rules/deploykit-overlay.md)。
