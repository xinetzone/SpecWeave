"""xmnn-deploy-kit 运行期冒烟（仅栈运行时经 compose exec 执行）。

运行方式（栈内 base env cp314 GIL 解释器，PYTHONPATH 已含交付包 xmsdk）：
  /opt/conda/bin/python /opt/xmnn-deploy-kit-smoke/smoke_runtime.py

校验（依赖运行期 bind 挂载，故不进构建期）：
  1. 交付包整目录已挂载 /workspace/xmnn_deploy_kit（含 tasks/pyproject.toml）
  2. xmsdk 源码经 PYTHONPATH 免安装可导入（判容器默认解释器 = main env）
  3. 【可选】HOST_PODMAN_SOCK 直通：默认关闭时整段跳过（并打印提示）；
     显式开启时校验 socket 就位且容器内 podman 经宿主 daemon 可用
     （见 compose.host-sock.yaml；未开启属预期状态，不算失败）。
任何断言失败即非零退出。

注：本脚本经 smoke 规格以 base env 解释器（/opt/conda/bin/python）启动，
但第 4 项判「默认解释器」——镜像 ENV 的 CONDA_DEFAULT_ENV=main 且 PATH 首位为
/opt/conda/envs/main/bin，用户实际敲 `python` 得到的即 main env。xmsdk 的唯一
第三方依赖 invoke 随基底烘焙在 main env，base env 未装；故免安装即用须对
默认解释器成立（与 _guards.py 用 MAIN_PYTHON 子进程探测同型）。
"""

import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

PKG_ROOT = Path("/workspace/xmnn_deploy_kit")
# 直通默认关闭：仅显式 HOST_PODMAN_SOCK 时校验 socket/连通性。
HOST_SOCK = (os.environ.get("HOST_PODMAN_SOCK") or "").strip()

failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    mark = "  [OK]" if ok else "  [FAIL]"
    print(f"{mark} {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        failures.append(name)


print("== 1. 交付包整目录挂载 ==")
check("xmnn_deploy_kit 目录存在", PKG_ROOT.is_dir(), str(PKG_ROOT))
check("tasks/pyproject.toml 就位", (PKG_ROOT / "tasks" / "pyproject.toml").is_file(),
      str(PKG_ROOT / "tasks" / "pyproject.toml"))
check("xmflow_assets/containers 基座归档目录存在",
      (PKG_ROOT / "xmflow_assets" / "containers").is_dir())

print("\n== 2. 宿主 podman socket 直通（可选，默认关闭）==")
if not HOST_SOCK:
    print("  [SKIP] HOST_PODMAN_SOCK 未设置（默认不直通宿主 daemon；")
    print("         需要时在 .env 设 HOST_PODMAN_SOCK=auto 并重建容器）")
else:
    try:
        mode = os.stat(HOST_SOCK).st_mode
        is_sock = stat.S_ISSOCK(mode)
    except OSError as exc:  # noqa: BLE001
        is_sock = False
        detail = f"stat 失败：{exc}"
    else:
        detail = HOST_SOCK
    check(f"UNIX socket 就位（{HOST_SOCK}）", is_sock, detail)

    print("\n   -- 容器内 podman 经宿主 daemon 可用 --")
    podman = shutil.which("podman")
    check("podman 可执行", bool(podman))
    if podman:
        # B-scheme 契约：显式开启时容器内 CLI 一律经 CONTAINER_HOST 复用宿主
        # daemon。2026-12-10 安全加固后本地嵌套 rootless 模式被有意关闭（能力集
        # 不再含 SYS_ADMIN 等），同源 A/B 结论：旧基线本地 `podman info` 成功
        # （rootless=false）；新基线本地失败于 `write /proc/<pid>/uid_map:
        # operation not permitted`，而显式 CONTAINER_HOST 成功（rootless=true，
        # 图根为宿主存储）。故此处按设计路径（宿主 socket）校验。
        proc_env = dict(os.environ)
        proc_env["CONTAINER_HOST"] = f"unix://{HOST_SOCK}"
        proc = subprocess.run(
            [podman, "info", "--format", "json"],
            capture_output=True, text=True, timeout=60, env=proc_env,
        )
        ok = proc.returncode == 0
        tail = (proc.stderr or proc.stdout).strip().splitlines()
        check("podman info 成功（引擎连通）", ok, tail[-1] if tail else "")

print("\n== 3. 交付包 xmsdk 源码经 PYTHONPATH 免安装可导入 ==")
# 判默认解释器（PATH 首位 = main env）而非本脚本运行所在的 base env：
# invoke 随基底烘焙在 main env（CONDA_DEFAULT_ENV=main），base env 未装；
# 用户实际使用的即默认 python，故以此为准。
default_python = shutil.which("python") or "/opt/conda/envs/main/bin/python"
proc = subprocess.run(
    [default_python, "-c", "import xmsdk; print(xmsdk.__version__)"],
    capture_output=True, text=True, timeout=60,
)
out = (proc.stdout or proc.stderr).strip()
check(f"import xmsdk（默认解释器 {default_python}）", proc.returncode == 0,
      out.splitlines()[-1] if out else "")

print("")
if failures:
    print(f"[FAIL] 运行期冒烟未通过：{len(failures)} 项 — {failures}")
    sys.exit(1)
print("[OK] xmnn-deploy-kit runtime smoke all passed (mount + host podman + xmsdk)")
