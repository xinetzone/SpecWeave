# xmnn-deploy-kit 交付包运行支撑叠加层（Podman rootless + compose）

> 一句话：在镜像消费端 `localhost/jupyter-podman-client:latest` 之上做一层
> 极薄叠加（只补装 xmflow 解压硬依赖 `zstd`），运行期 bind 挂载
> `xmnn_deploy_kit` 交付包整目录；容器内自带 podman 经宿主 daemon 直通，
> 用于**无法 `pip install -e tasks/pyproject.toml` 装出 xmsdk 的受限服务器**
> ——把交付包挂进容器，用容器内 podman 跑 `xmsdk setup` / `xmsdk compile`
> 等 xmflow 流程。这是 **client-overlay-scaffold 形态 A 的极薄变体**。

- **镜像**：`localhost/xmnn-deploy-kit:latest`（极薄叠加；FROM client）
- **Python**：容器默认解释器为 main env `/opt/conda/envs/main/bin/python`
  （cp314t；PATH 首位、`CONDA_DEFAULT_ENV=main`，Jupyter 与 `xmsdk` 免安装即用均在
  此）；base env `/opt/conda/bin/python`（cp314 GIL，未装 `invoke`）供构建期能力
  守卫校验基底 ABI 指纹。交付包 `xmnn` wheel（cp314-cp314）仅用于栈内合成 xmflow
  运行镜像，外层不 import。
- **工具链**：基底自带 podman / podman-compose / podman-py；本层补装 `zstd`
- **服务**：SSH（2225）+ JupyterLab（8893）+ supervisord，沿用基底 entrypoint
- **编排**：podman-compose；AI 硬约束见
  [../../.agents/rules/deploykit-overlay.md](../../.agents/rules/deploykit-overlay.md)
- **交付包**：运行时挂载 `/workspace/xmnn_deploy_kit`（镜像构建期零接触）

## 前置条件

1. podman machine（WSL2 后端）已运行；本地已有
   `localhost/jupyter-podman-client:latest`（本栈基底；缺则先构建 client 或
   `invoke load`）。
2. 本地存在 `xmnn_deploy_kit` 交付包，且**宿主路径为原生 Linux 绝对路径或
   本机固定盘路径**（⚠️ 不可为 UNC 网络路径，见下「排障」）。
3. **Windows 原生自动桥接**：Windows 原生 CPython 自动桥接到 WSL 发行版
   （默认 `podman-machine-default`；`COMPOSE_WSL_DISTRO` 可指定、`none`
   关闭回退门禁）；也可手动在 WSL2 发行版内运行，或进入 client 自举容器。

## 路径一：invoke deploykit.*（推荐）

```bash
pip install -e ".[compose]"          # 一次性（WSL2/Linux/macOS）

invoke deploykit.build                # 构建极薄叠加镜像（含守卫）
invoke deploykit.up --skip-build      # 用上一步镜像起栈（up 恒 --no-build，C16）
invoke deploykit.ps
invoke deploykit.smoke                # 守卫 + 挂载/宿主 podman/xmsdk 运行期校验
invoke deploykit.save                 # 导出本栈镜像归档（tar.gz + manifest/SHA256）
# 无网受限服务器：invoke deploykit.load --path <归档.tar.gz> && invoke deploykit.up --offline
# 进栈跑交付流程（示例）：
podman exec -it -u devuser xmnn-deploy-kit bash
#   容器内：
#   python -c 'from xmsdk.cli import main; main()' --list     # PYTHONPATH 已含交付包
#   或 pip install -e /workspace/xmnn_deploy_kit/tasks && xmsdk setup
invoke deploykit.down
```

> `DEPLOYKIT_SRC_PATH` 跨仓缺省值较深，强烈建议在 client `.env` 显式写
> 绝对路径：`DEPLOYKIT_SRC_PATH=/media/pc/data/ai/notebook/libs/xmapps/apps/xmnn_deploy_kit`。

## 路径二：裸 podman-compose

```bash
cp .env.example .env               # 按需改 DEPLOYKIT_SRC_PATH / HOST_PODMAN_SOCK
podman-compose up -d               # 依赖宿主 podman.socket 已运行
podman-compose exec deploykit bash
podman-compose down
```

## 离线镜像分发（save / load）

本栈声明 `supports_offline=True`，工厂额外生成 `save`/`load` 两任务，供**无网受限
服务器**分发本栈镜像：

```bash
# 联网机器：导出 localhost/xmnn-deploy-kit:latest 归档（.image-cache/ 下）
invoke deploykit.save
#   产物：<镜像名末段>-<short_id>-<YYYYMMDD-HHMMSS>.tar.gz + manifest.txt（SHA256）
#         + *-latest.tar.gz 软链

# 无网机器：导入归档后以离线模式起栈（离线拒绝构建，要求本地已有镜像）
invoke deploykit.load --path <归档.tar.gz>
invoke deploykit.up --offline
```

> 归档缓存目录默认 `.env` 的 `IMAGE_CACHE_DIR` / 当前执行目录下 `.image-cache`
> （`save`/`load` 均可用 `--cache-dir` 覆盖）；`load` 省略 `--path` 时自动选取
> 缓存目录中最新归档，并做 manifest 完整性校验。产品级客户离线交付骨架
> （底座/载荷分离 + relpack + `xmnnctl`）另见独立应用
> [../../offline-delivery/](../../offline-delivery/README.md)。

## 开发调试工作流

- 交付包 `xmsdk` 源码经 `PYTHONPATH=/workspace/xmnn_deploy_kit/tasks/python`
  直连，改源码即时生效（免安装）。也可 `pip install -e` 后直接用 `xmsdk` 命令。
- `xmsdk setup` 会用容器内 podman（经宿主 socket）`load` 基座归档并
  `build` 合成 `xmflow-release:1.2.1-torch` 运行镜像；随后 `xmsdk compile -n
  <模型>` 等在**运行镜像**内执行（与外套容器无关）。
- **重建不丢环境**：`pip install --user`/`pip install -e` 落点 `~/.local`
  由命名卷 `deploykit-userlocal` 持久化；Jupyter cookie/notebook 密钥由嵌套卷
  `deploykit-jupyter` 持久化；SSH 主机指纹由 `deploykit-ssh-host-keys`
  持久化。普通 `down/up` 重建容器后均保留；仅 `down --volumes` 清除。

## 参数表

| 键 | 默认 | 用途 |
|---|---|---|
| DEPLOYKIT_IMAGE_TAG/CONTAINER_NAME | localhost/xmnn-deploy-kit:latest / xmnn-deploy-kit | 镜像/容器 |
| DEPLOYKIT_SSH_PORT / JUPYTER_PORT | 2225 / 8893 | 宿主端口（错开 quant 2222/8888、native 2223/8890、monetize 2224/8892） |
| DEPLOYKIT_WORKSPACE | ../../workspace | → /workspace |
| DEPLOYKIT_SRC_PATH | ../../../libs/xmapps/apps/xmnn_deploy_kit（repo 锚；裸 compose 上 8 级） | xmnn_deploy_kit 交付包宿主路径（invoke 存在性硬校验；须为原生 Linux 绝对路径） |
| USER_PASSWORD / JUPYTER_TOKEN / SSH_PUBLIC_KEY / GRANT_SUDO | 空/空/空/yes | 凭证 |
| HOST_PODMAN_SOCK（注释态） | 空（默认关闭） | B-scheme 宿主 daemon socket 直通**显式 opt-in**：留空=不挂载（零暴露）；设 `auto` 或绝对路径后 invoke 追加 `compose.host-sock.yaml`。显式开启属高风险，长期收敛为白名单代理 |
| PIP_MIRROR | official | pip 源；**无前缀构建参数单一事实源（C15）**（本层暂未消费，留作扩展） |
| APT_MIRROR | official | apt 源（**无 CLI 旗标**，仅 shell/.env）：official=沿用基底内置源；aliyun/tuna=构建期替换，用于装 `zstd` |
| BASE_IMAGE（注释态） | client latest | 基底覆盖（同样被 invoke build/up 读取，C15） |
| DEPLOYKIT_OFFLINE | 空 | 离线三态键（`--offline`/`--no-offline` > 本键 > 默认关）；置 1 则 `up` 拒绝构建，要求本地已有镜像 |
| IMAGE_CACHE_DIR | 当前目录 `.image-cache` | `save`/`load` 归档缓存目录（CLI `--cache-dir` 优先） |

## 与相关栈的关系

| 维度 | 本栈（deploykit） | monetize / native |
|---|---|---|
| 基底 | **client**（消费端，已含 podman） | rootless 构建端 |
| 叠加内容 | 仅补 `zstd` | apt clang / LLVM / Nuitka 等完整工具链 |
| 作用 | 用宿主 daemon 跑交付包 xmflow（合成运行镜像/编译模型） | 栈内编译原生扩展 / 打包 |
| 交付包 | 运行期挂载 `xmnn_deploy_kit` 整目录 | 运行期挂载各自源码树 |

## 排障

| 现象 | 处理 |
|---|---|
| 起栈报 UNC / unsupported UNC path | `DEPLOYKIT_SRC_PATH` 指向了 `\\host\share` 网络路径；改为原生 Linux 绝对路径或先复制到本机固定盘 |
| 起栈报交付包目录不存在 | 检查 `DEPLOYKIT_SRC_PATH`（须含 `tasks/pyproject.toml` 与 `xmflow_assets/`）；invoke 做存在性硬校验 |
| `xmsdk setup` 报「需要 zstd 解压」 | 镜像缺 zstd（不该发生）；重跑 `invoke deploykit.build`（本层已固化 zstd） |
| `podman info` 在容器内失败 | 宿主 `systemctl --user start podman.socket`；`HOST_PODMAN_SOCK` 与宿主实际路径不符时在 `.env` 覆盖 |
| `podman-compose up` 因 socket 源缺失失败 | 有意保护（`create_host_path: false`）；确认 `HOST_PODMAN_SOCK` 指向真实 socket，勿让 podman 误建目录 |
| `xmsdk` 命令找不到 | 未安装；用 `PYTHONPATH` 免安装调用，或 `pip install -e /workspace/xmnn_deploy_kit/tasks` |
| `invoke deploykit.load` 报未找到归档 | 先在联网机器 `invoke deploykit.save`；或 `--path` 显式指定归档 tar.gz |
| `invoke deploykit.up --offline` 报镜像不存在 | 离线模式不构建；先 `invoke deploykit.load` 导入归档，或去掉 `--offline` 让 `up` 内联构建 |
| `invoke deploykit.load` 报归档校验失败 | 归档损坏；重新 `invoke deploykit.save` 后再 load |
