"""Command line entry point: ``python -m pyctr daemon|pull|run|ps|logs|rm|bench``."""

import argparse
import statistics
import sys
import time
from pathlib import Path

from .api import serve
from .runtime import Runtime, Spec


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pyctr", description="teaching-sized container runtime")
    parser.add_argument("--data-dir", default="/var/lib/pyctr", help="engine state directory")
    sub = parser.add_subparsers(dest="command", required=True)

    daemon = sub.add_parser("daemon", help="serve the Docker Engine API subset")
    daemon.add_argument("--socket", default="/run/pyctr/docker.sock")

    pull = sub.add_parser("pull", help="download and unpack an image")
    pull.add_argument("image")
    pull.add_argument("--platform", default="linux/amd64")

    run = sub.add_parser("run", help="create, start and wait for one container")
    run.add_argument("--memory", type=int, default=None, help="memory limit in bytes")
    run.add_argument("--cpus", type=float, default=None)
    run.add_argument("--pids", type=int, default=None)
    run.add_argument("--hostname", default="pyctr")
    run.add_argument("image")
    run.add_argument("args", nargs=argparse.REMAINDER)

    ps = sub.add_parser("ps", help="list containers")
    ps.add_argument("--all", action="store_true")

    logs = sub.add_parser("logs", help="print a container's output")
    logs.add_argument("container")

    rm = sub.add_parser("rm", help="remove a container")
    rm.add_argument("container")
    rm.add_argument("--force", action="store_true")

    bench = sub.add_parser("bench", help="measure create+start+wait+remove")
    bench.add_argument("--runs", type=int, default=30)
    bench.add_argument("--image", default="alpine:latest")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    runtime = Runtime(Path(args.data_dir))

    if args.command == "daemon":
        serve(runtime, args.socket)
        return 0

    if args.command == "pull":
        image_id = runtime.pull(args.image, args.platform)
        print(image_id)
        return 0

    if args.command == "run":
        spec = Spec(
            image=args.image,
            argv=list(args.args),
            hostname=args.hostname,
            memory=args.memory,
            cpus=args.cpus,
            pids=args.pids,
        )
        container_id = runtime.create(spec)
        runtime.start(container_id)
        try:
            code = runtime.wait(container_id)
        finally:
            for stream in ("stdout", "stderr"):
                path = runtime.logs(container_id)[stream]
                if path.is_file():
                    sys.stdout.buffer.write(path.read_bytes())
                    sys.stdout.buffer.flush()
            runtime.remove(container_id, force=True)
        return code

    if args.command == "ps":
        for container in runtime.list(args.all):
            print(f"{container.id[:12]}  {container.status:8}  {container.name:24}  {container.spec.image}")
        return 0

    if args.command == "logs":
        paths = runtime.logs(args.container)
        for path in paths.values():
            if path.is_file():
                sys.stdout.buffer.write(path.read_bytes())
        return 0

    if args.command == "rm":
        runtime.remove(args.container, force=args.force)
        return 0

    if args.command == "bench":
        return _bench(runtime, args.runs, args.image)

    return 2


def _bench(runtime: Runtime, runs: int, image: str) -> int:
    runtime.pull(image)
    samples: list[float] = []
    for _ in range(runs):
        spec = Spec(image=image, argv=["true"])
        started = time.perf_counter()
        container_id = runtime.create(spec)
        runtime.start(container_id)
        runtime.wait(container_id)
        runtime.remove(container_id, force=True)
        samples.append((time.perf_counter() - started) * 1000)
    samples.sort()
    p50 = statistics.median(samples)
    p99 = samples[min(len(samples) - 1, int(len(samples) * 0.99))]
    print(f"runs={runs} p50={p50:.2f}ms p99={p99:.2f}ms min={samples[0]:.2f}ms max={samples[-1]:.2f}ms")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
