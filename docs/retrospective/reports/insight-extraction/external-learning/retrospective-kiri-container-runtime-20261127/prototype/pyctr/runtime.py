"""Container lifecycle: image store, overlay rootfs, clone3, no shim.

The engine is a single process. It forks directly into the container's
namespaces, keeps the log pipes, and reaps the child itself. There is no
per-container supervisor process, which is the part Kiri calls "no shim".
"""

import json
import os
import platform
import shutil
import signal
import stat
import threading
import time
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path

from . import layers, linux
from .cgroup import Cgroup, cgroup_v2_available
from .registry import parse_reference, pull_reference


@dataclass
class Spec:
    image: str
    argv: list[str] = field(default_factory=list)
    env: dict[str, str] = field(default_factory=dict)
    cwd: str = "/"
    hostname: str = "pyctr"
    memory: int | None = None
    cpus: float | None = None
    pids: int | None = None
    tty: bool = False
    network: bool = True
    platform: str = "linux/amd64"


@dataclass
class Container:
    id: str
    name: str
    spec: Spec
    image_id: str
    created: float
    status: str = "created"
    pid: int | None = None
    exit_code: int | None = None
    started_at: float | None = None
    finished_at: float | None = None


class Runtime:
    def __init__(self, data_dir: Path, cgroup_parent: str = "pyctr") -> None:
        self.data_dir = Path(data_dir)
        self.images = self.data_dir / "images"
        self.containers = self.data_dir / "containers"
        self.cgroup_parent = cgroup_parent
        for path in (self.images, self.containers):
            path.mkdir(parents=True, exist_ok=True)
        self._index_path = self.images / "index.json"
        self._lock = threading.RLock()

    # -- image store -------------------------------------------------------
    def _read_index(self) -> dict[str, str]:
        if not self._index_path.is_file():
            return {}
        return json.loads(self._index_path.read_text(encoding="utf-8"))

    def _write_index(self, index: dict[str, str]) -> None:
        self._index_path.write_text(json.dumps(index, indent=2, sort_keys=True), encoding="utf-8")

    def image_id(self, reference: str) -> str:
        return self._read_index().get(self._key(reference), "")

    @staticmethod
    def _key(reference: str) -> str:
        ref = parse_reference(reference)
        return f"{ref.registry}/{ref.repository}:{ref.tag or ref.digest}"

    def pull(self, reference: str, platform_name: str = "linux/amd64") -> str:
        with self._lock:
            known = self.image_id(reference)
            if known:
                return known

            os_name, _, arch = platform_name.partition("/")
            staging = self.images / f"tmp-{uuid.uuid4().hex}"
            try:
                info = pull_reference(reference, staging, (os_name or "linux", arch or "amd64"))
                image_id = info["manifest"]["config"]["digest"].replace(":", "-")
                final = self.images / image_id
                if not final.exists():
                    staging.mkdir(parents=True, exist_ok=True)
                    for number, layer_path in enumerate(info["layers"]):
                        layers.apply_layer(layer_path, final / "layers" / f"{number:02d}")
                    (final / "config.json").write_text(json.dumps(info["config"], indent=2), encoding="utf-8")
                index = self._read_index()
                index[self._key(reference)] = image_id
                self._write_index(index)
                return image_id
            finally:
                shutil.rmtree(staging, ignore_errors=True)

    def image_config(self, image_id: str) -> dict:
        path = self.images / image_id / "config.json"
        if not path.is_file():
            raise KeyError(f"unknown image {image_id}")
        return json.loads(path.read_text(encoding="utf-8"))

    def layer_dirs(self, image_id: str) -> list[Path]:
        root = self.images / image_id / "layers"
        if not root.is_dir():
            raise KeyError(f"image {image_id} has no unpacked layers")
        return sorted(p for p in root.iterdir() if p.is_dir())

    # -- container records -------------------------------------------------
    def _dir(self, container_id: str) -> Path:
        return self.containers / container_id

    def _save(self, container: Container) -> None:
        path = self._dir(container.id) / "container.json"
        path.write_text(json.dumps(asdict(container), indent=2), encoding="utf-8")

    def load(self, container_id: str) -> Container:
        matches = [p for p in self.containers.iterdir() if p.name.startswith(container_id)]
        if not matches:
            raise KeyError(f"no such container: {container_id}")
        payload = json.loads((matches[0] / "container.json").read_text(encoding="utf-8"))
        payload["spec"] = Spec(**payload["spec"])
        return Container(**payload)

    def list(self, show_all: bool = True) -> list[Container]:
        result: list[Container] = []
        for directory in self.containers.iterdir():
            record = directory / "container.json"
            if not record.is_file():
                continue
            container = self.load(directory.name)
            if show_all or container.status == "running":
                result.append(container)
        return sorted(result, key=lambda c: c.created)

    def create(self, spec: Spec, name: str | None = None) -> str:
        image_id = self.image_id(spec.image)
        if not image_id:
            image_id = self.pull(spec.image, spec.platform)
        container_id = uuid.uuid4().hex
        directory = self._dir(container_id)
        for sub in ("rootfs/upper", "rootfs/work", "rootfs/merged"):
            (directory / sub).mkdir(parents=True, exist_ok=True)
        container = Container(
            id=container_id,
            name=name or f"pyctr-{container_id[:8]}",
            spec=spec,
            image_id=image_id,
            created=time.time(),
        )
        with self._lock:
            self._save(container)
        return container_id

    # -- lifecycle ---------------------------------------------------------
    def start(self, container_id: str) -> None:
        container = self.load(container_id)
        if container.status == "running":
            raise RuntimeError("container is already running")

        directory = self._dir(container.id)
        rootfs = directory / "rootfs"
        image_config = self.image_config(container.image_id)
        layer_paths = self.layer_dirs(container.image_id)
        lower = ":".join(str(path) for path in reversed(layer_paths))

        cgroup: Cgroup | None = None
        cgroup_fd = -1
        if cgroup_v2_available() and os.geteuid() == 0:
            cgroup = Cgroup(container.id, parent=self.cgroup_parent)
            cgroup.create(container.spec.memory, container.spec.cpus, container.spec.pids)
            cgroup_fd = cgroup.fd()

        out_read, out_write = os.pipe()
        err_read, err_write = os.pipe()

        def entry() -> int:
            _enter_container(container, rootfs, lower, image_config, out_write, err_write)
            return 127

        flags = (
            linux.CLONE_NEWNS
            | linux.CLONE_NEWPID
            | linux.CLONE_NEWUTS
            | linux.CLONE_NEWIPC
            | linux.CLONE_NEWNET
            | linux.CLONE_NEWCGROUP
        )
        try:
            pid = linux.spawn(flags, cgroup_fd, entry)
        except BaseException:
            if cgroup_fd >= 0:
                os.close(cgroup_fd)
            for fd in (out_read, err_read):
                os.close(fd)
            raise
        finally:
            os.close(out_write)
            os.close(err_write)

        if cgroup is not None:
            os.close(cgroup_fd)
            try:
                cgroup.add_process(pid)
            except OSError:
                pass

        container.pid = pid
        container.status = "running"
        container.started_at = time.time()
        container.exit_code = None
        with self._lock:
            self._save(container)

        threading.Thread(target=_drain, args=(out_read, directory / "stdout.log"), daemon=True).start()
        threading.Thread(target=_drain, args=(err_read, directory / "stderr.log"), daemon=True).start()
        threading.Thread(target=self._reap, args=(container.id, pid, cgroup), daemon=True).start()

    def _reap(self, container_id: str, pid: int, cgroup: Cgroup | None) -> None:
        try:
            _, status = os.waitpid(pid, 0)
            code = os.waitstatus_to_exitcode(status)
        except ChildProcessError:
            return
        try:
            container = self.load(container_id)
        except KeyError:
            return
        container.status = "exited"
        container.exit_code = code
        container.finished_at = time.time()
        with self._lock:
            self._save(container)
        if cgroup is not None:
            cgroup.destroy()

    def wait(self, container_id: str, timeout: float | None = None) -> int:
        deadline = None if timeout is None else time.time() + timeout
        while True:
            container = self.load(container_id)
            if container.status != "running":
                return int(container.exit_code or 0)
            if deadline is not None and time.time() > deadline:
                raise TimeoutError("container did not exit in time")
            time.sleep(0.02)

    def stop(self, container_id: str, timeout: float = 10.0) -> None:
        container = self.load(container_id)
        if container.status != "running" or not container.pid:
            return
        try:
            os.kill(container.pid, signal.SIGTERM)
        except ProcessLookupError:
            return
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self.load(container.id).status != "running":
                return
            time.sleep(0.05)
        try:
            os.kill(container.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass

    def remove(self, container_id: str, force: bool = False) -> None:
        container = self.load(container_id)
        if container.status == "running":
            if not force:
                raise RuntimeError("container is running; stop it or force removal")
            self.stop(container.id)
        shutil.rmtree(self._dir(container.id), ignore_errors=True)
        Cgroup(container.id, parent=self.cgroup_parent).destroy()

    def logs(self, container_id: str) -> dict[str, Path]:
        directory = self._dir(container_id)
        return {"stdout": directory / "stdout.log", "stderr": directory / "stderr.log"}


def _drain(fd: int, path: Path) -> None:
    with os.fdopen(fd, "rb", buffering=0) as source, path.open("ab") as sink:
        while True:
            chunk = source.read(65536)
            if not chunk:
                return
            sink.write(chunk)
            sink.flush()


def _enter_container(container: Container, rootfs: Path, lower: str, image_config: dict, out_write: int, err_write: int) -> None:
    spec = container.spec
    merged = rootfs / "merged"
    upper = rootfs / "upper"
    work = rootfs / "work"

    linux.mount("", "/", None, linux.MS_REC | linux.MS_PRIVATE)
    options = f"lowerdir={lower},upperdir={upper},workdir={work}"
    linux.mount("overlay", str(merged), "overlay", 0, options)

    if not spec.tty:
        os.dup2(out_write, 1)
        os.dup2(err_write, 2)
    for fd in (out_write, err_write):
        try:
            os.close(fd)
        except OSError:
            pass

    _bind_host_files(merged, spec)
    old_root = merged / ".oldroot"
    old_root.mkdir(exist_ok=True)
    linux.mount(str(merged), str(merged), None, linux.MS_BIND | linux.MS_REC)
    linux.pivot_root(str(merged), str(old_root))
    os.chdir("/")
    linux.umount2("/.oldroot", linux.MNT_DETACH)
    os.rmdir("/.oldroot")

    linux.mount("proc", "/proc", "proc", linux.MS_NOSUID | linux.MS_NODEV | linux.MS_NOEXEC)
    _populate_dev()
    linux.sethostname_in(spec.hostname)

    env = {
        "PATH": "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
        "HOSTNAME": spec.hostname,
        "HOME": "/root",
        "TERM": "xterm",
    }
    for item in image_config.get("Env") or []:
        key, _, value = item.partition("=")
        env[key] = value
    env.update(spec.env)

    argv = spec.argv or image_config.get("Entrypoint") or image_config.get("Cmd") or ["/bin/sh"]
    if spec.argv and image_config.get("Entrypoint"):
        argv = list(image_config["Entrypoint"]) + list(spec.argv)

    linux.no_new_privs()
    linux.drop_bounding_capabilities()
    linux.install_seccomp_blocklist(
        [
            "kexec_load",
            "reboot",
            "swapon",
            "swapoff",
            "init_module",
            "finit_module",
            "delete_module",
            "ptrace",
            "perf_event_open",
            "bpf",
            "userfaultfd",
        ]
    )

    os.chdir(spec.cwd or "/")
    os.execvpe(argv[0], list(argv), env)


def _bind_host_files(merged: Path, spec: Spec) -> None:
    etc = merged / "etc"
    etc.mkdir(parents=True, exist_ok=True)
    for name, source in (("hosts", "/etc/hosts"), ("resolv.conf", "/etc/resolv.conf")):
        target = etc / name
        if target.exists():
            continue
        try:
            target.touch()
            linux.mount(source, str(target), None, linux.MS_BIND)
        except OSError:
            pass


def _populate_dev() -> None:
    try:
        linux.mount("tmpfs", "/dev", "tmpfs", linux.MS_NOSUID)
    except OSError:
        return
    nodes = {
        "null": (1, 3),
        "zero": (1, 5),
        "full": (1, 7),
        "random": (1, 8),
        "urandom": (1, 9),
        "tty": (5, 0),
    }
    for name, (major, minor) in nodes.items():
        path = Path("/dev") / name
        try:
            os.mknod(path, stat.S_IFCHR | 0o666, os.makedev(major, minor))
        except OSError:
            pass
    for link, target in (("fd", "/proc/self/fd"), ("stdin", "/proc/self/fd/0"), ("stdout", "/proc/self/fd/1"), ("stderr", "/proc/self/fd/2")):
        path = Path("/dev") / link
        try:
            os.symlink(target, path)
        except OSError:
            pass
    try:
        Path("/dev/shm").mkdir(exist_ok=True)
        linux.mount("tmpfs", "/dev/shm", "tmpfs", linux.MS_NOSUID | linux.MS_NODEV)
    except OSError:
        pass


def host_kernel() -> str:
    return platform.release()
