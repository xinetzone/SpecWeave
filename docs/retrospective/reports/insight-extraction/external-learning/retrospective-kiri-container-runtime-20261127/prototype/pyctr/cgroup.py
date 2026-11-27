"""cgroup v2 helpers: one leaf cgroup per container, limits from the spec."""

import os
from pathlib import Path

CGROUP_ROOT = Path("/sys/fs/cgroup")
LEAF_PREFIX = "pyctr"


def cgroup_v2_available(root: Path = CGROUP_ROOT) -> bool:
    return (root / "cgroup.controllers").is_file()


class Cgroup:
    def __init__(self, container_id: str, root: Path = CGROUP_ROOT, parent: str | None = None):
        self.container_id = container_id
        self.root = root
        self.path = root / (parent or LEAF_PREFIX) / container_id

    def create(self, memory_max: int | None = None, cpu_cores: float | None = None, pids_max: int | None = None) -> None:
        self.path.mkdir(parents=True, exist_ok=True)
        if memory_max:
            self._write("memory.max", str(int(memory_max)))
        if cpu_cores:
            quota = max(1000, int(cpu_cores * 100000))
            self._write("cpu.max", f"{quota} 100000")
        if pids_max:
            self._write("pids.max", str(int(pids_max)))

    def _write(self, name: str, value: str) -> None:
        (self.path / name).write_text(value, encoding="ascii")

    def fd(self) -> int:
        return os.open(self.path, os.O_DIRECTORY | os.O_RDONLY)

    def add_process(self, pid: int) -> None:
        self._write("cgroup.procs", str(pid))

    def destroy(self) -> None:
        if not self.path.exists():
            return
        try:
            (self.path / "cgroup.kill").write_text("1", encoding="ascii")
        except OSError:
            pass
        try:
            self.path.rmdir()
        except OSError:
            pass

    def read_stat(self) -> dict[str, str]:
        result: dict[str, str] = {}
        for name in ("memory.current", "memory.peak", "cpu.stat", "pids.current"):
            path = self.path / name
            if path.is_file():
                result[name] = path.read_text(encoding="ascii").strip()
        return result
