"""Daemonless front-end: state on disk, one monitor per container.

This is the Podman-shaped variant of the runtime: there is no long-running
engine. Every CLI call opens the state directory, does its work, and exits.
A container keeps one small monitor process (conmon-like) that owns the log
pipes and records the exit code.

Import note: this module is a delta on top of the Kiri prototype. Copy it
into ``prototype/pyctr/`` from the Kiri report to run it.
"""

import json
import os
import subprocess
import sys
import threading
import time
import uuid
from contextlib import contextmanager
from dataclasses import asdict
from pathlib import Path

try:
    import fcntl
except ImportError:  # Windows: keep the state tests runnable
    fcntl = None

from .cgroup import Cgroup
from .runtime import Runtime, Spec


class Store:
    """Container records under ``<data_dir>/containers/<id>/``."""

    def __init__(self, data_dir: Path | str) -> None:
        self.root = Path(data_dir) / "containers"
        self.root.mkdir(parents=True, exist_ok=True)
        self._thread_lock = threading.Lock()

    @contextmanager
    def locked(self):
        with self._thread_lock:
            handle = open(self.root / ".lock", "a+")
            try:
                if fcntl is not None:
                    fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
                yield
            finally:
                if fcntl is not None:
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
                handle.close()

    def _dir(self, container_id: str) -> Path:
        return self.root / container_id

    def create(self, spec: Spec, name: str | None = None) -> str:
        container_id = uuid.uuid4().hex
        directory = self._dir(container_id)
        (directory / "rootfs" / "upper").mkdir(parents=True, exist_ok=True)
        (directory / "rootfs" / "work").mkdir(parents=True, exist_ok=True)
        (directory / "rootfs" / "merged").mkdir(parents=True, exist_ok=True)
        record = {
            "id": container_id,
            "name": name or f"pyctr-{container_id[:8]}",
            "spec": asdict(spec),
            "status": "created",
            "pid": None,
            "monitor_pid": None,
            "exit_code": None,
            "created": time.time(),
        }
        with self.locked():
            (directory / "container.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
        return container_id

    def _match(self, prefix: str) -> Path:
        matches = [p for p in self.root.iterdir() if p.is_dir() and p.name.startswith(prefix)]
        if not matches:
            raise KeyError(f"no such container: {prefix}")
        return matches[0]

    def path(self, container_id: str) -> Path:
        return self._match(container_id)

    def load(self, prefix: str) -> dict:
        directory = self._match(prefix)
        return json.loads((directory / "container.json").read_text(encoding="utf-8"))

    def update(self, container_id: str, **fields) -> dict:
        with self.locked():
            directory = self._match(container_id)
            path = directory / "container.json"
            record = json.loads(path.read_text(encoding="utf-8"))
            record.update(fields)
            temporary = path.with_suffix(".tmp")
            temporary.write_text(json.dumps(record, indent=2), encoding="utf-8")
            os.replace(temporary, path)
            return record

    def list(self, show_all: bool = True) -> list[dict]:
        records = []
        for directory in self.root.iterdir():
            path = directory / "container.json"
            if path.is_file():
                record = json.loads(path.read_text(encoding="utf-8"))
                if show_all or record.get("status") == "running":
                    records.append(record)
        return sorted(records, key=lambda item: item["created"])

    def remove(self, prefix: str) -> None:
        directory = self._match(prefix)
        with self.locked():
            for child in sorted(directory.rglob("*"), reverse=True):
                if child.is_file() or child.is_symlink():
                    child.unlink(missing_ok=True)
                elif child.is_dir():
                    try:
                        child.rmdir()
                    except OSError:
                        pass
            directory.rmdir()


class Daemonless:
    def __init__(self, data_dir: Path | str, monitor: str = "python") -> None:
        self.data_dir = Path(data_dir)
        self.store = Store(self.data_dir)
        self.runtime = Runtime(self.data_dir)  # image store only in this mode
        self.monitor = monitor

    def run(self, spec: Spec, name: str | None = None) -> str:
        image_id = self.runtime.image_id(spec.image) or self.runtime.pull(spec.image, spec.platform)
        container_id = self.store.create(spec, name)
        with self.store.locked():
            directory = self.store.path(container_id)
            (directory / "image").write_text(image_id, encoding="utf-8")
            (directory / "stdout.log").touch()
            (directory / "stderr.log").touch()

        argv = [sys.executable, "-m", "pyctr.monitor", "--data-dir", str(self.data_dir), "--id", container_id]
        process = subprocess.Popen(
            argv,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
            close_fds=True,
        )
        self.store.update(container_id, monitor_pid=process.pid, status="starting")

        deadline = time.time() + 10
        while time.time() < deadline:
            record = self.store.load(container_id)
            if record["status"] == "running":
                return container_id
            if record["status"] == "exited":
                raise RuntimeError(f"container exited during start (code {record['exit_code']})")
            time.sleep(0.02)
        raise TimeoutError("monitor did not report a running container")

    def ps(self, show_all: bool = True) -> list[dict]:
        return self.store.list(show_all)

    def logs(self, prefix: str) -> dict[str, bytes]:
        directory = self.store.path(prefix)
        result: dict[str, bytes] = {}
        for name in ("stdout.log", "stderr.log"):
            path = directory / name
            result[name] = path.read_bytes() if path.is_file() else b""
        return result

    def stop(self, prefix: str, timeout: float = 10.0) -> None:
        record = self.store.load(prefix)
        deadline = time.time() + timeout
        while time.time() < deadline:
            if record["status"] != "running" or not record.get("pid"):
                return
            try:
                os.kill(record["pid"], 15)
            except ProcessLookupError:
                return
            time.sleep(0.1)
            record = self.store.load(prefix)
        if record.get("pid"):
            try:
                os.kill(record["pid"], 9)
            except ProcessLookupError:
                pass

    def rm(self, prefix: str, force: bool = False) -> None:
        record = self.store.load(prefix)
        if record["status"] == "running":
            if not force:
                raise RuntimeError("container is running; use --force")
            self.stop(prefix)
        Cgroup(record["id"]).destroy()
        self.store.remove(record["id"])
