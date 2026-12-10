"""镜像消费端 invoke 任务入口。

提供面向用户的 6 个核心命令：
  load    - 从本地 tar.gz 加载镜像（默认自动搜索构建端缓存）
  images  - 列出本地 podman 镜像
  run     - 启动容器（自动填充密码/token，rootless 三必需参数内置）
  stop    - 停止并删除容器
  status  - 查看容器状态
  clean   - 清理容器/卷/镜像

配置优先级：命令行参数 > .env 环境变量 > ContainerConfig 默认值。

Windows WSL 支持（OKF v0.2 podman-py §8 三路径）：
  本模块在读取 .env 时会把**非空值同步写入 os.environ**（默认不覆盖
  shell 已有变量；空占位键不注入），因此以下 SDK 专属变量既可以写在终端
  ``export`` / ``$env:``，也可以直接放到本应用根目录 ``.env`` 里：

  .. code-block:: bash

     # ---- 写到 apps/containers/client/.env 即可，不需要手动 export ----

     # [可选·逃生舱] 连接候选策略  auto|legacy|wsl|machine  （默认 auto）
     PODMAN_CLIENT_SDK_STRATEGY=auto

     # [可选·策略=wsl 或 auto 时] 显式指定 WSL2 发行版名
     # 不设时自动探测（默认发行版 → Running 首个）
     WSL_DISTRO_NAME=Ubuntu

     # [可选·最高优先级] 直接指定 podman-py base_url（6 scheme 合法）
     # 未设时按 P0→P3 自动探测。例：
     #   unix:///mnt/wsl/Ubuntu/run/user/1000/podman/podman.sock
     #   tcp://127.0.0.1:8888
     CONTAINER_HOST=unix:///mnt/wsl/Ubuntu/run/user/1000/podman/podman.sock
     # DOCKER_HOST=...  # docker 兼容兜底，优先级低于 CONTAINER_HOST
"""
import os
from pathlib import Path

from dotenv import dotenv_values
from invoke import Context, task
from invoke.exceptions import Exit

from .client_core import (
    clean_container,
    image_exists,
    image_inspect_info,
    list_images,
    load_image,
    run_container,
    save_image,
    status_container,
    stop_container,
)
from .utils import (
    ContainerConfig,
    check_runtime_ready,
    clean_stale_host_keys,
    default_build_cache_dir,
    find_latest_image_tar,
    normalize_path_str,
    refresh_host_keys,
    validate_manifest_integrity,
)


def _load_env_overrides(project_root: Path) -> dict:
    """读取 .env（若存在），覆盖 ContainerConfig 默认值。

    关键副作用（Windows WSL 支持必须）：
      用真值过滤后的逐键写入（等价 load_dotenv(override=False) 但跳过空值）
      把 .env 中的键值同步到 ``os.environ``，保证 utils 层读取 ``os.environ``
      的逻辑（SDK 策略、WSL 发行版名、CONTAINER_HOST 显式 URL 等）也能拿到
      .env 里写的值。shell 中用户已 ``export`` / ``$env:`` 的变量优先级更高，
      不会被 .env 覆盖，符合"命令行 > .env > 默认"约定；空值按"未设置"处理。
    """
    env_path = project_root / ".env"
    if env_path.exists():
        vals = dict(dotenv_values(str(env_path)))
        # 仅把**非空**值同步到 os.environ（shell 已设置的键不覆盖，等同
        # load_dotenv(override=False) 的优先级）。空占位键（如模板里的
        # CONTAINER_HOST=）不得注入：podman CLI 5.7 看到空串会从本地 fork
        # 模式误入 REST 模式（连接 XDG 下不存在的 socket，exit 125）——
        # 无 systemd/无 REST socket 的 WSL 发行版内 compose 子进程层会因此
        # 把"镜像存在"误判为缺失；未设置键则正确回退本地模式（2026-09-14 实证）。
        for k, v in vals.items():
            if v and k not in os.environ:
                os.environ[k] = v
        # 再拿 dict 供 _merge_config 合并 ContainerConfig 专用字段
        return {k: v for k, v in vals.items() if v}
    return {}


def _project_root() -> Path:
    """定位应用根目录（含 .env 和 pyproject.toml 的目录）。

    以 pyproject.toml 为锚点向上查找（比硬编码 parent 层数更稳健：
    无论 src/ 布局如何调整、子包嵌套多深，锚点不变）。
    找不到锚点（如 pip install 后 site-packages 场景）退回 Path.cwd()，
    保证 ``.env`` 读取逻辑不会抛错。
    """
    cur = Path(__file__).resolve().parent
    # 安全上限：避免在极深层嵌套结构下退化成 O(n)
    for _ in range(12):
        if (cur / "pyproject.toml").exists():
            return cur.resolve()
        if cur.parent == cur:  # 文件系统根 / Windows 盘符根
            break
        cur = cur.parent
    return Path.cwd().resolve()


def _env_bool(env: dict, key: str, default: bool) -> bool:
    """把 .env 中的布尔文本解析为 ``bool``。

    修复既有缺陷：原实现用 ``bool(env_val)``，非空字符串恒为真，导致
    ``GRANT_SUDO=no`` 被判为 True（.env 模板中「opt-out 写 no」的承诺失效）。
    此处显式识别 yes/no 系写法，未识别的值回退 ``default``。
    """
    if key not in env:
        return default
    raw = str(env[key]).strip().lower()
    if raw in {"yes", "true", "1", "on", "y"}:
        return True
    if raw in {"no", "false", "0", "off", "n"}:
        return False
    return default


def _resolve_bool(
    on_val: bool,
    off_val: bool,
    env: dict,
    env_key: str,
    default: bool,
    flag: str,
) -> bool:
    """三态布尔解析：显式开 > 显式关 > .env > 默认；同开同关视为参数冲突。

    为什么不能用单个 bool 参数（invoke 3.0.3 实测约束）：
      1. ``Argument`` 的 ``kind`` 仅由 ``type(default)`` 推断（tasks.py:223-231），
         把默认值写成 ``None`` 会让 kind 退化为 ``str``，旗标变成「需要取值」而非开关；
      2. ``value`` 属性在未赋值时回落 ``default``，**无法区分「未指定」与「显式 False」**；
      3. 反向旗标 ``--no-<flag>`` 仅在 ``default is True`` 时才自动生成（context.py:150）。

    因此每个布尔项拆成 ``--<flag>`` 与 ``--no-<flag>`` 一对：两者皆为 False 表示"未指定"，
    此时才回落到 ``.env``；这样 ``--no-gpu`` 才能真正覆盖 ``.env`` 中已开启的
    ``PASSTHROUGH_GPU=yes``（此前 False 与未指定不可区分，CMD 无法关闭 .env 开启项）。
    """
    if on_val and off_val:
        raise Exit(f"参数冲突：--{flag} 与 --no-{flag} 不能同时使用")
    if off_val:
        return False
    if on_val:
        return True
    return _env_bool(env, env_key, default)


def _merge_config(
    name,
    tag,
    ssh_port,
    jupyter_port,
    workspace,
    user_password,
    jupyter_token,
    ssh_public_key,
    grant_sudo,
    no_grant_sudo,
    host_network=False,
    no_host_network=False,
    wayland=False,
    no_wayland=False,
    gpu=False,
    no_gpu=False,
    usb=False,
    no_usb=False,
    dbus=False,
    no_dbus=False,
    video=False,
    no_video=False,
) -> ContainerConfig:
    """根据 args > .env > 默认 的优先级合并配置。"""
    project_root = _project_root()
    env = _load_env_overrides(project_root)

    def pick(arg_val, env_key, default):
        if arg_val is not None and arg_val not in ("", False):
            return arg_val
        if env_key in env:
            return env[env_key]
        return default

    cfg = ContainerConfig(
        image=str(pick(tag, "IMAGE_TAG", ContainerConfig.image)),
        name=str(pick(name, "CONTAINER_NAME", ContainerConfig.name)),
        ssh_port=int(pick(ssh_port, "SSH_PORT", ContainerConfig.ssh_port)),
        jupyter_port=int(pick(jupyter_port, "JUPYTER_PORT", ContainerConfig.jupyter_port)),
        workspace=str(
            pick(workspace, "WORKSPACE", ContainerConfig.workspace)
        ),
        user_password=str(pick(user_password, "USER_PASSWORD", "")),
        jupyter_token=str(pick(jupyter_token, "JUPYTER_TOKEN", "")),
        ssh_public_key=str(pick(ssh_public_key, "SSH_PUBLIC_KEY", "")),
        # 布尔项一律走三态解析（--x / --no-x / .env / 默认）
        grant_sudo=_resolve_bool(
            grant_sudo, no_grant_sudo, env, "GRANT_SUDO",
            ContainerConfig.grant_sudo, "grant-sudo",
        ),
        # 运行时透传开关（.env 键统一加 PASSTHROUGH_ 前缀，避免与通用变量名冲突；
        # 默认 False = 默认隔离，资源路径由 utils.passthrough_paths() 从环境变量读取）
        host_network=_resolve_bool(
            host_network, no_host_network, env, "PASSTHROUGH_HOST_NETWORK", False, "host-network"
        ),
        wayland=_resolve_bool(
            wayland, no_wayland, env, "PASSTHROUGH_WAYLAND", False, "wayland"
        ),
        gpu=_resolve_bool(gpu, no_gpu, env, "PASSTHROUGH_GPU", False, "gpu"),
        usb=_resolve_bool(usb, no_usb, env, "PASSTHROUGH_USB", False, "usb"),
        dbus=_resolve_bool(dbus, no_dbus, env, "PASSTHROUGH_DBUS", False, "dbus"),
        video=_resolve_bool(video, no_video, env, "PASSTHROUGH_VIDEO", False, "video"),
    )
    return cfg


# ---------------------------------------------------------------------------
# 基底指纹陈旧检测（预防闭环，2026-09-11）
#
# 根因事故：inv load 更新 rootless 基底 tag 后，已构建的 client 叠加层不会
# 随之移动（FROM 在构建时固化），run 启动的容器仍跑旧基底——当日 rootless
# 已修复 toolbox wrapper，client 容器里仍裸报 "Error: TOOLBOX_PATH not set"。
# 机制：env.build-layer 把构建时刻基底 digest 烤进 LABEL，run 前与本地基底
# 当前 digest 比对，不一致即警告。只警告不阻断（可能有意使用旧基底）。
# ---------------------------------------------------------------------------

_CLIENT_COMPONENT_LABEL = "org.specweave.component"
_CLIENT_COMPONENT_VALUE = "jupyter-podman-client"
_BASE_IMAGE_LABEL = "org.specweave.base-image"
_BASE_DIGEST_LABEL = "org.specweave.base-digest"
_DEFAULT_BASE_IMAGE = "localhost/jupyter-podman-rootless:latest"


def _warn_if_layer_stale(c: Context, image: str) -> bool:
    """启动前检测 client 叠加镜像的基底是否陈旧（详见上方注释）。

    返回 True = 检测到基底陈旧/无指纹（建议重建叠加层）；
    返回 False = 基底新鲜 / 非叠加镜像 / 已通过 JPUMAN_SKIP_BASE_CHECK 跳过。

    任何 inspect 失败都静默降级（返回 False），不得影响 run 主流程；
    ``JPUMAN_SKIP_BASE_CHECK=1``（或 yes/true/on）可静默警告。
    """
    if os.getenv("JPUMAN_SKIP_BASE_CHECK", "").strip().lower() in (
        "1",
        "yes",
        "true",
        "on",
    ):
        return False
    info = image_inspect_info(c, image)
    if not info:
        return False
    labels = info.get("labels") or {}
    if labels.get(_CLIENT_COMPONENT_LABEL) != _CLIENT_COMPONENT_VALUE:
        # --tag 指定的非叠加镜像不做基底检测
        return False
    base_ref = labels.get(_BASE_IMAGE_LABEL) or _DEFAULT_BASE_IMAGE
    baked = (labels.get(_BASE_DIGEST_LABEL) or "").strip()
    if not baked:
        print(f"[Run] ⚠ 叠加镜像 {image} 未携带基底指纹（构建于指纹机制上线前），")
        print(f"[Run]   无法确认基底 {base_ref} 是否最新；如刚 load 过新基底镜像，")
        print("[Run]   请重建叠加层: invoke env.build-layer")
        return True
    base_info = image_inspect_info(c, base_ref)
    current = (base_info.get("digest") or "").strip()
    if current and current != baked:
        print(f"[Run] ⚠ 叠加层基底陈旧：{image} 固化的基底 digest 为")
        print(f"[Run]     {baked}")
        print(f"[Run]   但本地 {base_ref} 当前为")
        print(f"[Run]     {current}")
        print("[Run]   本次仍以旧基底启动；要获得基底更新（如 toolbox wrapper 修复），")
        print("[Run]   可自动重建: invoke run --rebuild-layer")
        return True
    return False


# ---------------------------------------------------------------------------
# 镜像命令
# ---------------------------------------------------------------------------


@task(
    help={
        "path": "镜像 tar.gz 路径。未指定时自动从 --cache-dir / .env 的 IMAGE_CACHE_DIR / cwd/.image-cache 里找最新文件",
        "cache-dir": "镜像缓存目录，默认：命令行 > IMAGE_CACHE_DIR (.env / export) > ./ .image-cache（当前执行目录）",
    }
)
def load(c: Context, path: str | None = None, cache_dir: str | None = None) -> None:
    """从本地 tar.gz 加载镜像（SDK 优先，CLI fallback）。"""
    # 先读取 cwd/.env → 把 IMAGE_CACHE_DIR 同步到 os.environ，utils.default_build_cache_dir 才能感知
    _load_env_overrides(_project_root())
    cache_path = Path(cache_dir) if cache_dir else default_build_cache_dir()

    if path:
        tar_path = Path(path).resolve()
    else:
        tar_path = find_latest_image_tar(cache_path)
        if tar_path is None:
            print(f"[Load] 缓存目录中未找到 tar.gz: {cache_path}")
            print("[Load] 请先在构建端执行: cd ../jupyter-podman-rootless && bash bin/jpman save")
            raise Exit(1)
        print(f"[Load] 自动选择最新缓存: {tar_path}")

    # 镜像缓存完整性校验（防止 Compress-Archive ZIP 误标 .tar.gz 等问题）
    integrity_err = validate_manifest_integrity(cache_path, tar_path)
    if integrity_err:
        print(f"[Load] ⚠ {integrity_err}")
        raise Exit(1, f"镜像文件校验失败，请重新执行 save 后再次 load。")

    result = load_image(c, tar_path)
    if not result.loaded:
        raise Exit(1, result.message)

    # 基底更新事件：tag 移动不传导给已固化的 client 叠加层（run 前还有
    # digest 级陈旧检测兜底，这里提前给出一次性动作提示）。
    print("[Load] 提示：基底已更新；如使用 jupyter-podman-client 叠加层，请重建: invoke env.build-layer")


@task
def images(c: Context) -> None:
    """列出本地所有容器镜像。"""
    rows = list_images(c)
    if not rows:
        print("(本地镜像列表为空)")
        return
    print(f"{'ID':<14} {'SIZE':<12} TAGS")
    print("-" * 72)
    for r in rows:
        tags = ", ".join(r["tags"]) if r["tags"] else "<none>"
        size = r.get("size") or ""
        print(f"{r['id']:<14} {str(size):<12} {tags}")


@task(
    help={
        "tag": "要保存的镜像 tag（默认 .env 的 IMAGE_TAG / client 叠加层）",
        "cache-dir": "镜像缓存目录，默认：命令行 > IMAGE_CACHE_DIR (.env / export) > ./ .image-cache（当前执行目录）",
    }
)
def save(c: Context, tag: str | None = None, cache_dir: str | None = None) -> None:
    """导出镜像到缓存目录（备份 / VM 崩溃恢复用；产物含 manifest+SHA256+gzip 完整性校验）。"""
    env = _load_env_overrides(_project_root())
    target = tag or env.get("IMAGE_TAG", ContainerConfig.image)
    cache_path = Path(cache_dir) if cache_dir else default_build_cache_dir()
    print(f"[Save] 保存镜像: {target}")
    ok = save_image(c, str(target), cache_path)
    if not ok:
        raise Exit(1, "镜像保存失败")


# ---------------------------------------------------------------------------
# 容器生命周期命令
# ---------------------------------------------------------------------------


@task(
    help={
        "name": "容器名（默认 jupyter-podman）",
        "tag": "镜像标签（默认 localhost/jupyter-podman-client:latest，可指定任意本地镜像）",
        "ssh-port": "SSH 端口（host 网络模式下同时作为容器内 sshd 的 SSHD_PORT）",
        "jupyter-port": "Jupyter 端口（host 网络模式下不生效，Jupyter 固定 8888）",
        "workspace": "工作区路径，支持 Windows/WSL 自动转换",
        "user-password": "devuser 登录密码（未指定自动生成 16 位）",
        "jupyter-token": "Jupyter token（未指定自动生成 32 位）",
        "ssh-public-key": "注入的 SSH 公钥字符串",
        "grant-sudo": "显式开启容器内 NOPASSWD sudo（默认关闭；开启时须移除 no-new-privileges）",
        "no-grant-sudo": "显式关闭容器内 sudo（覆盖 .env 的 GRANT_SUDO=yes）",
        "no-detach": "前台运行而非后台",
        "host-network": "① Host 网络模式：共享宿主网络栈且不发布端口（SSH=localhost:<ssh-port>，Jupyter=localhost:8888）",
        "no-host-network": "显式关闭 Host 网络模式（覆盖 .env 的 PASSTHROUGH_HOST_NETWORK）",
        "wayland": "② Wayland 套接字透传（需 daemon 宿主存在该 socket，缺失时按 C-I3 指引处理）",
        "no-wayland": "显式关闭 Wayland 透传（覆盖 .env 的 PASSTHROUGH_WAYLAND）",
        "gpu": "③ GPU 透传 /dev/dri（可用 GPU_DEVICE 覆盖路径，缺失时按 C-I3 指引处理）",
        "no-gpu": "显式关闭 GPU 透传（覆盖 .env 的 PASSTHROUGH_GPU）",
        "usb": "⑤ USB 透传 /dev/bus/usb（可用 USB_DEVICE 覆盖路径，缺失时按 C-I3 指引处理）",
        "no-usb": "显式关闭 USB 透传（覆盖 .env 的 PASSTHROUGH_USB）",
        "dbus": "④ D-Bus 会话总线透传（需 daemon 宿主存在会话总线，缺失时按 C-I3 指引处理）",
        "no-dbus": "显式关闭 D-Bus 透传（覆盖 .env 的 PASSTHROUGH_DBUS）",
        "video": "⑥ UVC 摄像头字符设备透传（默认 /dev/video0-3，可用 VIDEO_DEVICES 指定，摄像头采集需 v4l2/OpenCV）",
        "no-video": "显式关闭 Video 透传（覆盖 .env 的 PASSTHROUGH_VIDEO）",
        "rebuild-layer": "检测到 client 叠加层基底陈旧时，自动重建叠加层（invoke env.build-layer 复用）后继续启动；重建失败回退旧基底启动（不因构建失败阻断容器）",
    },
    # 关闭自动短选项：invoke 的短名是「逐字符取首个未被占用字符」，对参数多的任务会产生
    # 顺序敏感且误导的短名（实测 ssh_public_key 抢走 -h 致 `invoke run -h` 报错；
    # host_network 退化到短名 `-`）。本任务只承诺长选项契约，短名不再作为公开 API。
    auto_shortflags=False,
)
def run(
    c: Context,
    name: str | None = None,
    tag: str | None = None,
    ssh_port: int | None = None,
    jupyter_port: int | None = None,
    workspace: str | None = None,
    user_password: str | None = None,
    jupyter_token: str | None = None,
    ssh_public_key: str | None = None,
    grant_sudo: bool = False,
    no_grant_sudo: bool = False,
    no_detach: bool = False,
    host_network: bool = False,
    no_host_network: bool = False,
    wayland: bool = False,
    no_wayland: bool = False,
    gpu: bool = False,
    no_gpu: bool = False,
    usb: bool = False,
    no_usb: bool = False,
    dbus: bool = False,
    no_dbus: bool = False,
    video: bool = False,
    no_video: bool = False,
    rebuild_layer: bool = False,
) -> None:
    """启动容器（SDK 优先，CLI fallback）。默认镜像 localhost/jupyter-podman-client:latest，可通过 --tag 指定其他镜像。

    运行时透传默认全关（默认隔离）；6 个开关与构建端 docs/07-toolbx-passthrough.md
    的分层覆盖逐项对应，可任意组合。

    所有布尔项均为 `--x` / `--no-x` 三态：两者都不给 = 未指定（看 .env），
    因此 `--no-gpu` 可覆盖 .env 中已开启的 `PASSTHROUGH_GPU=yes`。
    """
    cfg = _merge_config(
        name=name,
        tag=tag,
        ssh_port=ssh_port,
        jupyter_port=jupyter_port,
        workspace=workspace,
        user_password=user_password,
        jupyter_token=jupyter_token,
        ssh_public_key=ssh_public_key,
        grant_sudo=grant_sudo,
        no_grant_sudo=no_grant_sudo,
        host_network=host_network,
        no_host_network=no_host_network,
        wayland=wayland,
        no_wayland=no_wayland,
        gpu=gpu,
        no_gpu=no_gpu,
        usb=usb,
        no_usb=no_usb,
        dbus=dbus,
        no_dbus=no_dbus,
        video=video,
        no_video=no_video,
    )
    cfg.detach = not no_detach

    # 运行时就绪预检须先于 image_exists：Podman machine 未运行时，镜像查询同样
    # 失败，若先查镜像会误报「本地未找到镜像」并误导用户去 load 镜像。
    ready, hint = check_runtime_ready()
    if not ready:
        print(f"[Run] ⚠ {hint}")
        raise Exit(1)

    if not image_exists(c, cfg.image):
        print(f"[Run] ⚠ 本地未找到镜像: {cfg.image}")
        print("[Run]   先执行: invoke load    （从构建端缓存加载）")
        print("[Run]   或执行: cd ../jupyter-podman-rootless && bash bin/jpman rebuild-all")
        raise Exit(1)

    # 基底指纹陈旧检测（返回 True=陈旧/无指纹；JPUMAN_SKIP_BASE_CHECK=1 静默）
    stale = _warn_if_layer_stale(c, cfg.image)

    # B 档：--rebuild-layer 自动重建叠加层（复用 env.build-layer 核心逻辑）。
    # 构建失败不阻断：回退旧基底继续启动（可能有意使用旧基底 / 网络失败），
    # 且重建仅对「client 叠加镜像」有意义（非叠加镜像 _warn 已返回 False）。
    if stale and rebuild_layer:
        from .env_in_container import rebuild_client_layer

        print("[Run] --rebuild-layer：自动重建叠加层以跟随基底更新...")
        rebuilt = rebuild_client_layer(c, tag=cfg.image)
        if rebuilt:
            print("[Run] ✅ 叠加层已重建；现在基于新基底启动容器")
        else:
            print("[Run] ⚠ 叠加层重建失败，回退使用旧基底启动（可稍后重试 invoke env.build-layer）")

    # 启动前清理 known_hosts 过期 host key（防 HAS CHANGED 报错）；
    # 新容器的 host key 须在启动后由 refresh_host_keys 获取，避免抓取到
    # 仍在运行的旧容器 key（时序陷阱）。
    clean_stale_host_keys(cfg)
    cfg = run_container(c, cfg)
    if cfg.detach:
        refresh_host_keys(cfg)


@task(help={"name": "容器名（默认 jupyter-podman）"})
def stop(c: Context, name: str | None = None) -> None:
    """停止并删除容器（不删镜像和工作区数据）。"""
    env = _load_env_overrides(_project_root())
    target = name or env.get("CONTAINER_NAME", ContainerConfig.name)
    stop_container(c, str(target))


@task(help={"name": "容器名（默认 jupyter-podman）"})
def status(c: Context, name: str | None = None) -> None:
    """查看容器运行状态。"""
    env = _load_env_overrides(_project_root())
    target = name or env.get("CONTAINER_NAME", ContainerConfig.name)
    status_container(c, str(target))


@task(
    help={
        "name": "容器名",
        "tag": "需要删除的镜像标签（--image 时使用）",
        "volume": "同时清理未使用的卷",
        "image": "同时删除本地镜像（谨慎使用）",
    }
)
def clean(
    c: Context,
    name: str | None = None,
    tag: str | None = None,
    volume: bool = False,
    image: bool = False,
) -> None:
    """清理容器资源（谨慎使用 --image）。"""
    env = _load_env_overrides(_project_root())
    target_name = str(name or env.get("CONTAINER_NAME", ContainerConfig.name))
    target_tag = str(tag or env.get("IMAGE_TAG", ContainerConfig.image))
    clean_container(c, target_name, target_tag, volume=volume, image=image)
