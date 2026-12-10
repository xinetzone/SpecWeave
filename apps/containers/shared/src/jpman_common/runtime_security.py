"""容器运行安全基线的跨端唯一事实源。

这些参数只约束当前容器。经宿主 Podman Socket 创建的兄弟容器由宿主
Podman 负责，不继承本容器的 cgroup 限制。CPU 限制未纳入基线：当前
rootless user slice 未开放 cpu controller，配置后容器无法创建。
"""

from __future__ import annotations

import os
from collections.abc import Mapping

DEFAULT_BIND_ADDR = "127.0.0.1"
DEFAULT_PIDS_LIMIT = 1024
DEFAULT_MEMORY_LIMIT = "32g"

# entrypoint 需要初始化账户、SSH 与挂载属主，sshd/Jupyter 需要降权。
# 不含 SYS_ADMIN、NET_ADMIN、SYS_PTRACE、SYS_MODULE 等高风险能力。
CONTAINER_CAP_DROP = ("ALL",)
CONTAINER_CAP_ADD = (
    "CHOWN",
    "DAC_OVERRIDE",
    "FOWNER",
    "FSETID",
    "KILL",
    "SETGID",
    "SETUID",
    "SETPCAP",
    "NET_BIND_SERVICE",
    "SYS_CHROOT",
)
CONTAINER_SECURITY_OPT = ("label=disable", "no-new-privileges")


def port_binding(host_port: int | str, bind_addr: str = DEFAULT_BIND_ADDR) -> tuple[str, str]:
    """返回 SDK 所需的 (宿主地址, 宿主端口)；CLI 另行格式化。"""
    return bind_addr, str(host_port)


def bind_addr_from_env(environ: Mapping[str, str] | None = None) -> str:
    """读取端口发布地址；未配置时仅发布到回环地址。"""
    env = os.environ if environ is None else environ
    return env.get("JPUMAN_BIND_ADDR", DEFAULT_BIND_ADDR).strip() or DEFAULT_BIND_ADDR


def _pids_limit_from_env(value: str) -> int:
    try:
        limit = int(value)
    except ValueError as exc:
        raise ValueError(f"JPUMAN_PIDS_LIMIT 必须是整数，实际为 {value!r}") from exc
    if limit == 0 or limit < -1:
        raise ValueError("JPUMAN_PIDS_LIMIT 必须为正整数，或 -1 表示不限制")
    return limit


def security_kwargs_from_env(
    environ: Mapping[str, str] | None = None,
    *,
    allow_sudo: bool = False,
) -> dict:
    """从环境读取资源覆盖，并生成 podman-py 可用的安全参数。"""
    env = os.environ if environ is None else environ
    pids_limit = _pids_limit_from_env(env.get("JPUMAN_PIDS_LIMIT", str(DEFAULT_PIDS_LIMIT)))
    mem_limit = env.get("JPUMAN_MEMORY_LIMIT", DEFAULT_MEMORY_LIMIT).strip()
    if not mem_limit:
        raise ValueError("JPUMAN_MEMORY_LIMIT 不能为空")
    return container_security_kwargs(
        pids_limit=pids_limit, mem_limit=mem_limit, allow_sudo=allow_sudo,
    )


def security_options(*, allow_sudo: bool = False) -> list[str]:
    """sudo 需要 setuid 提权；只有显式兼容模式才移除 no-new-privileges。"""
    options = list(CONTAINER_SECURITY_OPT)
    if allow_sudo:
        options = [item for item in options if item != "no-new-privileges"]
    return options


def container_security_kwargs(
    *,
    pids_limit: int = DEFAULT_PIDS_LIMIT,
    mem_limit: str = DEFAULT_MEMORY_LIMIT,
    allow_sudo: bool = False,
) -> dict:
    """生成 podman-py ``containers.run`` 的独立参数副本。"""
    return {
        "cap_drop": list(CONTAINER_CAP_DROP),
        "cap_add": list(CONTAINER_CAP_ADD),
        "security_opt": security_options(allow_sudo=allow_sudo),
        "pids_limit": pids_limit,
        "mem_limit": mem_limit,
    }


def security_cli_args(
    *,
    pids_limit: int = DEFAULT_PIDS_LIMIT,
    mem_limit: str = DEFAULT_MEMORY_LIMIT,
    allow_sudo: bool = False,
) -> list[str]:
    """生成与 :func:`container_security_kwargs` 等价的 Podman CLI 参数。"""
    args: list[str] = []
    for capability in CONTAINER_CAP_DROP:
        args.extend(["--cap-drop", capability])
    for capability in CONTAINER_CAP_ADD:
        args.extend(["--cap-add", capability])
    for option in security_options(allow_sudo=allow_sudo):
        args.extend(["--security-opt", option])
    args.extend(["--pids-limit", str(pids_limit), "--memory", mem_limit])
    return args
