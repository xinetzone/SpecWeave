"""A conmon-shaped monitor: one small process per detached container.

Responsibilities: create the cgroup, clone the container, hold its stdio
pipes, write logs, forward stop signals, and record the exit code. The CLI
that started it has already exited.

Import note: copy into ``prototype/pyctr/`` from the Kiri report.
"""

import argparse
import json
import os
import signal
import threading
import time
from pathlib import Path
from types import SimpleNamespace

from . import linux
from .cgroup import Cgroup, cgroup_v2_available
from .runtime import Runtime, Spec, _drain, _enter_container


def _atomic_update(path: Path, **fields) -> dict:
    record = json.loads(path.read_text(encoding="utf-8"))
    record.update(fields)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(record, indent=2), encoding="utf-8")
    os.replace(temporary, path)
    return record


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pyctr.monitor")
    parser.add_argument("--data-dir", required=True)
    parser.add_argument("--id", required=True)
    args = parser.parse_args(argv)

    runtime = Runtime(Path(args.data_dir))
    directory = Path(args.data_dir) / "containers" / args.id
    record_path = directory / "container.json"
    record = json.loads(record_path.read_text(encoding="utf-8"))
    spec = Spec(**record["spec"])
    container = SimpleNamespace(id=args.id, spec=spec)

    image_id = (directory / "image").read_text(encoding="utf-8").strip()
    image_config = runtime.image_config(image_id)
    layer_paths = runtime.layer_dirs(image_id)
    lower = ":".join(str(path) for path in reversed(layer_paths))
    rootfs = directory / "rootfs"

    cgroup: Cgroup | None = None
    cgroup_fd = -1
    if cgroup_v2_available() and os.geteuid() == 0:
        cgroup = Cgroup(args.id)
        cgroup.create(spec.memory, spec.cpus, spec.pids)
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
    pid = linux.spawn(flags, cgroup_fd, entry)
    os.close(out_write)
    os.close(err_write)
    if cgroup is not None:
        os.close(cgroup_fd)
        try:
            cgroup.add_process(pid)
        except OSError:
            pass

    _atomic_update(record_path, status="running", pid=pid, started_at=time.time(), monitor_pid=os.getpid())
    threading.Thread(target=_drain, args=(out_read, directory / "stdout.log"), daemon=True).start()
    threading.Thread(target=_drain, args=(err_read, directory / "stderr.log"), daemon=True).start()

    def forward(signum, _frame):
        try:
            os.kill(pid, signum)
        except ProcessLookupError:
            pass

    for signum in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(signum, forward)

    _, status = os.waitpid(pid, 0)
    code = os.waitstatus_to_exitcode(status)
    _atomic_update(record_path, status="exited", exit_code=code, finished_at=time.time())
    if cgroup is not None:
        cgroup.destroy()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
