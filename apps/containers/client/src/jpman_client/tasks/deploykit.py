"""xmnn-deploy-kit 交付包运行支撑叠加栈的 podman-compose 编排任务（opt-in 命名空间）。

声明式栈：唯一事实源 ``DEPLOYKIT_SPEC``；八任务
（build/up/down/ps/logs/smoke + save/load）全部由 overlay_core.make_stack_tasks
工厂生成，门控/argv/环境解析/残留自愈/冒烟双路径均不在本模块重复
（无栈内 exec 长任务）。save/load 由 ``supports_offline=True`` 触发：导出/导入
本栈镜像归档（tar.gz + manifest/SHA256），供无网受限服务器分发；``up`` 追加
``--offline/--no-offline``（离线模式拒绝构建，要求本地已有镜像）。

驱动 ``overlays/xmnn-deploy-kit`` 叠加栈：基底是 jupyter-podman-client
（镜像消费端，podman + podman-compose + podman-py 已在基底就位），本层只补装
xmflow 运行期硬依赖 zstd；xmnn_deploy_kit 交付包整目录在**运行期** bind 挂载，
镜像构建期零接触交付资产。

目标场景：无法在宿主 ``pip install -e tasks/pyproject.toml`` 装出 xmsdk 的
受限服务器——把交付包挂进容器，用容器内自带 podman 跑 xmflow 合成运行镜像
/ 编译模型（xmsdk setup / compile 等）。两条硬约束：① 宿主交付包路径不可为
UNC 网络路径（容器引擎 unsupported UNC path，xmflow 亦显式拒绝前导 ``\\\\``）
② 需 zstd（xmflow 解压基座归档的硬依赖，本叠加层已补装）。

定位（红线）：
  - 本模块**禁止 import podman**，只通过子进程驱动 podman-compose；
  - 与根 SDK→CLI 两层平行，禁止回流 invoke run；
  - 内核 overlay_core 零栈知识，栈差异只能经 SPEC 字段注入。

提供 8 个命令：
  invoke deploykit.build / up / down / ps / logs / smoke / save / load
"""

from .overlay_core import SmokeSpec, SourceMount, StackSpec, TaskDocs, make_stack_tasks

DEPLOYKIT_SPEC = StackSpec(
    namespace="deploykit",
    project="xmnn-deploy-kit",
    service="deploykit",
    overlay_subdir="xmnn-deploy-kit",
    containerfile="Containerfile.xmnn-deploy-kit",
    default_image_tag="localhost/xmnn-deploy-kit:latest",
    # 关键偏差：基底是 client 消费端（podman 栈已在基底就位），非 rootless 构建端
    default_base_image="localhost/jupyter-podman-client:latest",
    env_prefix="DEPLOYKIT",
    docs=TaskDocs(
        build="构建 xmnn-deploy-kit 叠加镜像（构建期能力守卫失败即失败）。",
        up="渲染并启动 xmnn-deploy-kit 栈（podman-compose up -d，默认随带构建）。",
        down="停止并删除 xmnn-deploy-kit 栈容器与网络（bind 数据不受影响）。",
        ps="查看 xmnn-deploy-kit 栈服务状态。",
        logs="跟踪 xmnn-deploy-kit 栈服务日志（Ctrl+C 退出，不影响容器运行）。",
        smoke="运行 xmnn-deploy-kit 冒烟：能力守卫（始终）+ 交付包挂载/宿主 podman/xmsdk 冒烟（栈运行时）。",
    ),
    down_volumes_help="同时删除 deploykit-userlocal / deploykit-jupyter / "
    "deploykit-ssh-host-keys 命名卷（默认保留：pip --user 安装包 + Jupyter 登录态 + SSH 主机指纹）",
    ssh_default="2225",
    jupyter_default="8893",
    gpu_override=False,
    conda_mirror=False,
    apt_mirror=True,  # 仅 .env/构建期生效（本层补装 zstd 需 apt）；无 CLI 旗标
    auto_shortflags=False,
    # 交付包整目录（含 tasks/ 的 xmsdk 源码树、xmflow_assets/ 基座归档与 wheel、
    # cpp_examples/、doc/）运行期 bind 到 /workspace/xmnn_deploy_kit。
    # 缺省锚仓库根（AI/）上溯 3 级到 notebook/ 再进 libs/xmapps/apps/…；
    # 换检出布局或仅 UNC 可达时须在 .env 显式设原生 Linux 绝对路径。
    source_mounts=(
        SourceMount(
            "DEPLOYKIT_SRC_PATH",
            "../../../libs/xmapps/apps/xmnn_deploy_kit",
            "xmnn_deploy_kit 交付树",
        ),
    ),
    smoke=SmokeSpec(
        # base env cp314 GIL：与本栈运行的 xmnn wheel（cp314-cp314）ABI 一致
        python="/opt/conda/bin/python",
        smoke_dir="/opt/xmnn-deploy-kit-smoke",
        exec_scripts=("_guards.py", "smoke_runtime.py"),
        standalone_scripts=("_guards.py",),
        running_note="检测到运行中的栈，经 compose exec 执行能力守卫与运行期冒烟：",
        standalone_note="栈未运行，使用一次性容器仅执行能力守卫（运行期冒烟需先 up）：",
        done_message="冒烟通过",
    ),
    bridge_env_keys=(
        "DEPLOYKIT_IMAGE_TAG", "DEPLOYKIT_CONTAINER_NAME", "DEPLOYKIT_WORKSPACE",
        "DEPLOYKIT_SSH_PORT", "DEPLOYKIT_JUPYTER_PORT", "DEPLOYKIT_SRC_PATH",
        # 离线三态键：显式旗标由 resolve_offline 回写 os.environ；.env 侧
        # DEPLOYKIT_OFFLINE 亦须入桥接键集，才能在 Windows→WSL 桥接后生效
        # （桥接只透传环境变量、不转发 CLI 参数）。
        "DEPLOYKIT_OFFLINE",
    ),
    not_running_hint="deploykit 栈未运行，请先：invoke deploykit.up"
    "（默认随带构建；本地已有镜像可加 --skip-build）",
    # 离线镜像归档（复用 overlay_core 工厂）：额外生成 save/load 两任务，
    # up 追加 --offline/--no-offline。供受限服务器分发本栈镜像；产品级客户
    # 离线交付骨架（底座/载荷分离）仍由独立应用 offline-delivery 承担。
    supports_offline=True,
)

TASKS = make_stack_tasks(DEPLOYKIT_SPEC)
build = TASKS["build"]
up = TASKS["up"]
down = TASKS["down"]
ps = TASKS["ps"]
logs = TASKS["logs"]
smoke = TASKS["smoke"]
save = TASKS["save"]    # supports_offline：导出本栈镜像归档（tar.gz + manifest）
load = TASKS["load"]    # supports_offline：从归档导入本栈镜像（供无网机器）
