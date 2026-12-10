"""Print machine-readable evidence and fail when free-threading is unavailable."""

import json
import os
import platform
import sys
import sysconfig


def read_first(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read().strip()
    except OSError:
        return None


def main():
    gil_enabled = sys._is_gil_enabled() if hasattr(sys, "_is_gil_enabled") else None
    result = {
        "python": platform.python_version(),
        "executable": sys.executable,
        "version": sys.version,
        "build_supports_ft": sysconfig.get_config_var("Py_GIL_DISABLED") == 1,
        "gil_enabled": gil_enabled,
        "abi_suffix": sysconfig.get_config_var("EXT_SUFFIX"),
        "machine": platform.machine(),
        "uid": os.getuid() if hasattr(os, "getuid") else None,
        "cgroup_cpu_max": read_first("/sys/fs/cgroup/cpu.max"),
        "cgroup_memory_max": read_first("/sys/fs/cgroup/memory.max"),
    }
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    assert result["build_supports_ft"] is True, result
    assert gil_enabled is False, result


if __name__ == "__main__":
    main()
