# deploykit.* xmnn_deploy_kit 交付包运行支撑栈规则

> 单一职责：本文件只约束 `overlays/xmnn-deploy-kit/` 叠加镜像与
> `src/jpman_client/tasks/deploykit.py` 编排任务。同族通用红线继承
> [quant-overlay.md](quant-overlay.md) 与 [client-overlay-scaffold](../../../../../.agents/skills/client-overlay-scaffold/SKILL.md)；
> 形态 A（简单运行时栈）范式真源为 [quant-overlay.md](quant-overlay.md)，
> 形态 B（工具链挂载栈）真源为 [native-overlay.md](native-overlay.md)。

## 1. 架构边界（四层不可混）

| 层 | 载体 | 职责 |
|---|---|---|
| 根/`container.*` | podman-py SDK → CLI fallback | 单容器生命周期（零回归对象） |
| `env.*` | podman CLI 子进程 | client SDK 自举镜像 |
| 根/`quant.*` `native.*` `monetize.*` | 既有工作负载栈 | 不改动 |
| **`deploykit.*`** | **podman-compose 子进程** | **在基底 client 之上极薄叠加，运行期挂载 xmnn_deploy_kit 交付包整目录，用容器内自带 podman 跑 xmflow** |

- `deploykit.py` **禁止 `import podman`**；禁回流根 `invoke run`。
- deploykit.py 是 **纯 StackSpec 声明**：唯一事实源 `DEPLOYKIT_SPEC`，八任务
  全部由 `overlay_core.make_stack_tasks(DEPLOYKIT_SPEC)` 工厂生成；**无栈内
  exec 长任务**（对比 native 的 build-tvm/wheel、monetize 的 build-native/wheel）。
  红线：overlay_core 与 jpman_common 零栈知识，栈模块零 podman。
- 复用 `[compose]` extra，不新增 Python 依赖。

## 2. 双门禁 / WSL 桥接（同 C11/C12）

Windows 原生 CPython 先过 `overlay_core.gate_platform(DEPLOYKIT_SPEC)`
——**自动桥接优先**：经
`utils.run_in_wsl_bridge(extra_env_keys=DEPLOYKIT_SPEC.bridge_env_keys)`
转发到 WSL 发行版（默认 podman-machine-default；`COMPOSE_WSL_DISTRO` 可覆盖，
`none` 显式关闭）内执行，实时透传、返回码原样上抛、成功即 Exit(0)；桥接不可用
才回退 Exit(1)。POSIX 缺 podman-compose 由 `overlay_core.gate_compose_binary`
Exit(1)；build/up/smoke 过 daemon 预检（`overlay_core.ensure_runtime_ready`）。
栈专属透传键由 `DEPLOYKIT_SPEC.bridge_env_keys`（6 个 DEPLOYKIT_* 键）声明，
utils 只内置 `_BRIDGE_COMMON_ENV_KEYS` 通用键集。

## 3. compose 三必需 / bridge / 标签（extends 单一事实源）

三必需（devices `/dev/fuse`、security_opt `label=disable`、cgroupns `host`）、
凭证四变量、`network_mode: bridge`、`logging: {driver: k8s-file}` 与公共
labels/restart 已**上移 `../_shared/base-rootless.yaml`**，本栈 compose.yaml 以
`extends: {file: ../_shared/base-rootless.yaml, service: rootless-base}` 继承，
**栈文件禁止重复声明**，只保留栈专属 image/build/ports/两个必选 bind
volumes/`deploykit-userlocal`/`deploykit-jupyter`/`deploykit-ssh-host-keys`
三个命名卷/栈 env（PYTHONPATH）/`labels.component`；严禁
privileged。宿主 podman socket 直通**默认关闭**，仅由同目录
`compose.host-sock.yaml` opt-in 覆盖层提供（`HOST_PODMAN_SOCK=auto` 时 invoke
追加），原因与契约见 [native-overlay.md](native-overlay.md) §11.8。命名卷契约
与 native/monetize 同构：① `deploykit-userlocal` 挂
`/home/devuser/.local` 持久化 pip --user/editable 落点；② `deploykit-jupyter`
挂 `~/.local/share/jupyter` 持久化登录态，是 userlocal 的【嵌套子挂载】，compose
卷列表必须排在 userlocal 之后；③ `deploykit-ssh-host-keys` 挂
`/var/lib/jpman/ssh-host-keys` 持久化 SSH host key，entrypoint 以
`mountpoint -q` 分流。三卷均 down 默认保留、`--volumes` 删除。extends 合并语义
（rec_merge / L2844-L2849 路径解析 / volumes 长短语法差异）见
[quant-overlay.md](quant-overlay.md) §4.1。

## 4. 交付包仅运行时挂载（2 个必选 bind + 1 个可选 socket bind）

- `DEPLOYKIT_SRC_PATH`（**整目录** `apps/xmnn_deploy_kit/`）与 workspace 两
  bind 均长语法 bind；invoke 解析绝对 POSIX 路径，交付包路径做**存在性硬校验**
  （挂载规格在 `DEPLOYKIT_SPEC.source_mounts`，由
  `overlay_core.prepare_env` 统一解析，缺失 Exit 1）。
- 宿主 podman socket 是**可选**第三 bind：仅 `HOST_PODMAN_SOCK` 显式非空时由
  `compose.host-sock.yaml` 追加，默认不挂载（零暴露）。显式开启时
  `xmsdk setup` 的 `podman load`/`build` 才能复用宿主 daemon；长期收敛方向为
  宿主侧白名单代理（禁 `build`/`run`）。
- 镜像构建上下文 = overlay 目录；Containerfile 构建期**零接触交付资产**
  （无 BuildKit bind），只拷入 `smoke/` 守卫脚本。
- `PYTHONPATH=/workspace/xmnn_deploy_kit/tasks/python` 令 `import xmsdk` 免安装
  生效（`tasks/pyproject.toml` 为纯 Python 分发包，`wheel.cmake = false`）；
  也可 `pip install -e /workspace/xmnn_deploy_kit/tasks` 后直接用 `xmsdk` 命令。
- **checkpoint 可写性契约**：与三栈同族（共享 client/workspace）；invoke 侧
  `overlay_core.prepare_env(DEPLOYKIT_SPEC)` mkdir 工作区后**必须**调用
  `utils.ensure_workspace_checkpoint_writable()`。

## 5. 本栈特有契约（两条硬约束 + 基底即消费端）

- **基底是 client 消费端（非 rootless 构建端）**：`default_base_image =
  localhost/jupyter-podman-client:latest`（**关键偏差**，与三栈默认
  `jupyter-podman-rootless` 不同）。podman / podman-compose / podman-py 全部
  来自基底，本层只做极薄叠加。
- **硬约束 ①：宿主交付包路径不可为 UNC 网络路径**。容器引擎报
  `podman: unsupported UNC path`；xmflow `runtime.py::mount_source_hint()` 亦对
  前导 `\\` 的路径显式 `raise Exit`。故 `DEPLOYKIT_SRC_PATH` 必须是【原生 Linux
  绝对路径】或本机固定盘路径；仅 UNC 可达时须先复制到固定盘。
- **硬约束 ②：`zstd` 是 xmflow 运行期硬依赖**。xmflow `setup.py` 以
  `shutil.which("zstd")` 检测，缺则 `raise Exit("需要 zstd 解压 …")`；基底镜像
  **不含** zstd，故本叠加层 Layer 1 经 apt 补装（`apt_mirror=True`，见 §9）。
- **跨仓路径**：交付包在 `notebook/libs/xmapps/apps/xmnn_deploy_kit`，不在
  client 应用树内。`SourceMount` 默认 `anchor="repo"` + `default_rel =
  "../../../libs/xmapps/apps/xmnn_deploy_kit"`（自 `AI/` 上 3 级到 `notebook/`）；
  compose 裸相对路径自 `overlays/xmnn-deploy-kit/` 上 8 级。两者均建议改用
  `.env` 显式原生 Linux 绝对路径（越界守卫 + UNC 拒绝双向风险）。
- **双 cp314 ABI（本栈角色与 native/monetize 相反）**：容器**默认解释器**是 main
  env `/opt/conda/envs/main/bin/python`（cp314t；`CONDA_DEFAULT_ENV=main`、PATH
  首位），Jupyter 与 `xmsdk` 免安装即用均在此——`xmsdk` 是纯 Python 编排（唯一
  第三方依赖 `invoke` 只烘焙在 main），**不**在宿主侧 import `xmnn` wheel，故外层
  无 ABI 约束；交付包 `xmnn` wheel（`cp314-cp314`）仅用于栈内合成 xmflow
  **运行镜像**。base env `/opt/conda/bin/python`（cp314 GIL，未装 `invoke`）供
  构建期/冒烟能力守卫校验基底 ABI 指纹（守卫①）。

## 6. 冒烟双路径

- `smoke/_guards.py`（镜像烤入，构建期 root+devuser 双跑，run --rm 可独立跑）：
  ① base python cp314 GIL；② podman；③ podman-compose；④ zstd；⑤ 基底指纹——
  `jpman_client`/`jpman_common` 在 **main env** 可导入（经 `MAIN_PYTHON` 子进程
  探测，因 client editable 安装落在 `/opt/conda/envs/main`，base env 的
  `find_spec` 会假失败）；⑥ main cp314t 解释器存在性记录。
- `smoke/smoke_runtime.py`（仅栈运行态经 compose exec）：① 交付包整目录
  （`tasks/pyproject.toml` + `xmflow_assets/containers`）；② 【可选】显式
  `HOST_PODMAN_SOCK` 时校验其为 socket（`stat.S_ISSOCK`）且 `podman info
  --format json` 成功，未设置时整段跳过并打印提示（默认关闭属预期，非失败）；
  ③ `import xmsdk` 成功——经 PATH 首位**默认解释器**（main env，含 `invoke`）
  子进程探测，非本脚本所在的 base env（base env 未装 `invoke`，免安装即用只对
  默认解释器成立）。

## 7. 8 任务与选型

| 命令 | 职责 |
|---|---|
| build / up / down / ps / logs | 镜像与声明式栈生命周期（全部工厂生成） |
| smoke | 守卫（栈未运行 run --rm）+ 挂载/宿主 podman/xmsdk（运行时 exec） |
| save / load | 本栈镜像归档导出/导入（`supports_offline=True` 工厂生成，供无网受限服务器分发） |

> `supports_offline=True`：工厂额外生成 `save`/`load`，`up` 追加
> `--offline/--no-offline` 三态（`DEPLOYKIT_OFFLINE` 单一事实源，须在桥接键集内
> 才能在 Windows→WSL 桥接后生效）；离线模式拒绝构建（要求本地已有镜像）。
> 归档契约与产物规范（`<repo>-<short_id>-<YYYYMMDD-HHMMSS>.tar.gz` + manifest/SHA256
> 完整性校验）与 native 同源，真源见 [native-overlay.md](native-overlay.md) §10。
> 无栈内 exec 长任务。build 与 monetize 同签（四参
> `tag/base_image/pip_mirror/no_cache`），up 同签（`skip_build` + offline 三态），
> smoke 无参。

## 8. 选型与边界

- 在栈内**编译原生扩展 / 打 xmnn whl** → [native-overlay.md](native-overlay.md)。
- ONNX 量化分析 → [quant-overlay.md](quant-overlay.md)。
- agent-monetize tvm-ffi 原生编译 → [monetize-overlay.md](monetize-overlay.md)。
- **两个归档通道边界**：① **本栈运行镜像分发**（`localhost/xmnn-deploy-kit:latest`
  的 `save`/`load` 归档 → 受限服务器 `load` + `up --offline`）由本栈
  `supports_offline` **自持**；② **产品级客户离线交付骨架**（底座/载荷分离 + relpack
  + `xmnnctl`）→ 独立应用 `apps/containers/offline-delivery`，不在本栈范围。
- 改 `xmnn_deploy_kit` 业务（xmsdk/xmflow 逻辑）走该应用自身规范。

## 9. Gotchas（本栈实测新增）

- **zstd 缺失会到运行期才炸**：`xmsdk setup` 解压基座归档时报「需要 zstd 解压」。
  本层已在构建期补装并以守卫⑤兜底；改 Containerfile 时勿删 Layer 1。
- **UNC 路径**：`\\host\share` 直接导致 compose 起栈失败或 xmflow `raise Exit`；
  症状与「交付包目录不存在」高度相似，先看路径形态再查存在性。
- **`DEPLOYKIT_SRC_PATH` 跨仓缺省值较深**（repo 锚上 3 级 / 裸 compose 上 8 级）：
  换检出布局即失配，务必在 client `.env` 显式写绝对路径。
- **基底必须已是 client**：若本地只有 `jupyter-podman-rootless`，本栈 `FROM`
  会失败；先构建/`invoke load` client 基底。
- **裸 compose 相对 source 副产物**：与 native/monetize 同族（G1）；
- **tuna apt 源偶发 403**：Containerfile 支持 `APT_MIRROR` build-arg（official
  默认零回归；aliyun/tuna 构建期 sed 换源），经 StackSpec `apt_mirror=True`
  开关透传——**无 CLI 旗标**，只在 shell/.env 设 `APT_MIRROR=aliyun`（C15 同序）。
