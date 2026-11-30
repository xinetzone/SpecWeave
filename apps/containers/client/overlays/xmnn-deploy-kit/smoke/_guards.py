"""xmnn-deploy-kit 叠加层能力守卫（构建期 + podman run --rm 双路径）。

运行方式（基底镜像 base env cp314 GIL 解释器）：
  /opt/conda/bin/python /opt/xmnn-deploy-kit-smoke/_guards.py

守卫集合（全部为镜像内烘焙能力，不依赖任何运行期 bind 挂载）：
  1. base 解释器 cp314 GIL enabled（Py_GIL_DISABLED=0 且 _is_gil_enabled）
  2. podman / podman-compose 可执行（基底 client 已装，走 PATH 不写死目录）
  3. zstd 可执行（本叠加层补装，xmflow 解压基座归档的硬依赖）
  4. client 消费端源码树在 main env 解释器路径上（jpman_client 可导入）
     ——证明基底确为 jupyter-podman-client；client 源码落在
     /opt/apps/containers/client/src（main env 经 .pth/PYTHONPATH 纳管），
     故经 MAIN_PYTHON 子进程探测，不能用 base env 的 find_spec（会假失败）。
     jpman_common 是组内共享包（apps/containers/shared），是否随基底烘焙
     取决于基镜构建面，且 deploykit 运行期不使用 client SDK，故仅记录不判定。
  5. main cp314t 解释器存在性记录（Jupyter 服务由它跑）
任何断言失败即非零退出（构建期 RUN 失败、run --rm 冒烟失败）。
"""

import shutil
import subprocess
import sys
import sysconfig
from pathlib import Path

MAIN_PYTHON = Path("/opt/conda/envs/main/bin/python")

failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    mark = "  [OK]" if ok else "  [FAIL]"
    print(f"{mark} {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def run_version(binary: str, *args: str) -> str:
    try:
        proc = subprocess.run(
            [binary, *args], capture_output=True, text=True, timeout=30,
        )
        return (proc.stdout or proc.stderr).strip().splitlines()[0]
    except Exception as exc:  # noqa: BLE001
        return f"error: {exc}"


print("== 1. base 解释器 GIL ABI ==")
gil_disabled = sysconfig.get_config_var("Py_GIL_DISABLED")
check("base python: cp314 GIL enabled",
      gil_disabled == 0 and sys._is_gil_enabled() is True,
      f"Py_GIL_DISABLED={gil_disabled}, _is_gil_enabled={sys._is_gil_enabled()}")

if MAIN_PYTHON.exists():
    code = (
        "import sys,sysconfig;"
        "print(sys.version.split()[0], sysconfig.get_config_var('Py_GIL_DISABLED'))"
    )
    proc = subprocess.run(
        [str(MAIN_PYTHON), "-S", "-c", code],
        capture_output=True, text=True, timeout=30,
    )
    print(f"  (main cp314t 存在，仅记录: {proc.stdout.strip()})")
else:
    check("main cp314t 解释器存在", False, str(MAIN_PYTHON))

print("\n== 2. 容器引擎（基底 client 已装，走 PATH）==")
for tool in ("podman", "podman-compose"):
    resolved = shutil.which(tool)
    first = run_version(resolved, "--version") if resolved else ""
    check(f"{tool} 可执行", bool(resolved), first)

print("\n== 3. xmflow 解压依赖 zstd（本叠加层补装）==")
zstd = shutil.which("zstd")
check("zstd 可执行", bool(zstd),
      run_version(zstd, "--version") if zstd else "未找到 zstd")

print("\n== 4. 基底指纹：client 消费端源码树在 main env 解释器路径上 ==")
if MAIN_PYTHON.exists():
    proc = subprocess.run(
        [str(MAIN_PYTHON), "-c",
         "import jpman_client; print(jpman_client.__file__)"],
        capture_output=True, text=True, timeout=30,
    )
    out = (proc.stdout or proc.stderr).strip()
    check("jpman_client 可导入（client 源码树在解释器路径上）",
          proc.returncode == 0, out.splitlines()[-1] if out else "")
    probe = subprocess.run(
        [str(MAIN_PYTHON), "-c", "import jpman_common; print(jpman_common.__file__)"],
        capture_output=True, text=True, timeout=30,
    )
    print("  (记录: jpman_common "
          + ("可导入" if probe.returncode == 0
             else "未随基底烘焙（组内共享包，不影响 deploykit 运行）") + ")")
else:
    check("main env 解释器存在（供 SDK 导入探测）", False, str(MAIN_PYTHON))

print("")
if failures:
    print(f"[FAIL] 能力守卫未通过：{len(failures)} 项 — {failures}")
    sys.exit(1)
print("[OK] xmnn-deploy-kit guards all passed (podman + podman-compose + zstd + client)")
