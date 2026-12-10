"""Small Docker/Podman adapter for agent-managed Python 3.15t containers.

The host owns the container runtime. This program never mounts a container
socket and never passes user input through a shell.
"""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


DEFAULT_NAME = "py315t-agent"
DEFAULT_IMAGE = "localhost/py315t-agent:3.15.3-slim"
HERE = Path(__file__).resolve().parent


def runtime_name(explicit):
    if explicit:
        return explicit
    configured = os.environ.get("FT_CONTAINER_RUNTIME")
    if configured:
        return configured
    for candidate in ("docker", "podman"):
        if shutil.which(candidate):
            return candidate
    raise SystemExit("未找到 docker 或 podman；请先安装并启动其中一个")


def run(args, capture=False, input_text=None):
    printable = " ".join(args)
    print(f"+ {printable}", file=sys.stderr)
    if capture:
        result = subprocess.run(
            args, text=True, input=input_text,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        if result.returncode:
            sys.stderr.write(result.stderr)
            raise SystemExit(result.returncode)
        return result.stdout
    result = subprocess.run(args, text=True, input=input_text, check=False)
    if result.returncode:
        raise SystemExit(result.returncode)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", choices=("docker", "podman"))
    sub = parser.add_subparsers(dest="command", required=True)

    build = sub.add_parser("build", help="构建参考镜像")
    build.add_argument("--variant", choices=("slim", "distroless"), default="slim")
    build.add_argument("--image", default=DEFAULT_IMAGE)

    run_cmd = sub.add_parser("run", help="创建并后台启动一个隔离容器")
    run_cmd.add_argument("--name", default=DEFAULT_NAME)
    run_cmd.add_argument("--image", default=DEFAULT_IMAGE)
    run_cmd.add_argument("--cpus", default="2")
    run_cmd.add_argument("--memory", default="1g")
    run_cmd.add_argument("--pids-limit", default="256")
    run_cmd.add_argument("--workspace", help="可选：宿主机工作区绝对路径；缺省使用命名卷")
    run_cmd.add_argument("--network", default="bridge", help="bridge（默认）或 none")
    run_cmd.add_argument("--no-read-only", action="store_true", help="不建议：关闭只读根文件系统")

    for name in ("start", "stop", "restart"):
        item = sub.add_parser(name)
        item.add_argument("name", nargs="?", default=DEFAULT_NAME)
        if name == "stop":
            item.add_argument("--time", type=int, default=10)

    rm = sub.add_parser("rm", help="删除容器；默认保留数据卷")
    rm.add_argument("name", nargs="?", default=DEFAULT_NAME)
    rm.add_argument("--force", action="store_true")

    execute = sub.add_parser("exec", help="在容器内执行命令；-- 后写完整 argv")
    execute.add_argument("name", nargs="?", default=DEFAULT_NAME)
    execute.add_argument("--tty", action="store_true")
    execute.add_argument("argv", nargs=argparse.REMAINDER)

    copy = sub.add_parser("cp", help="双向复制文件；源和目标直接传给运行时")
    copy.add_argument("source")
    copy.add_argument("destination")

    logs = sub.add_parser("logs")
    logs.add_argument("name", nargs="?", default=DEFAULT_NAME)
    logs.add_argument("--tail", default="100")

    status = sub.add_parser("status", help="输出容器 inspect 的精简 JSON")
    status.add_argument("name", nargs="?", default=DEFAULT_NAME)

    verify = sub.add_parser("verify", help="通过 stdin 运行运行时探针")
    verify.add_argument("name", nargs="?", default=DEFAULT_NAME)

    ps = sub.add_parser("ps", help="列出本机容器")
    ps.add_argument("--all", action="store_true")

    # argparse.REMAINDER would swallow exec options placed after the container
    # name. Split at the first "--" so both `exec NAME --tty -- ...` and
    # `exec --tty NAME -- ...` keep runtime options out of the container argv.
    argv = sys.argv[1:]
    exec_argv = None
    if "exec" in argv:
        exec_index = argv.index("exec")
        if "--" in argv[exec_index + 1:]:
            marker = argv.index("--", exec_index + 1)
            exec_argv = argv[marker + 1:]
            prefix = argv[:marker]
            tty_requested = "--tty" in prefix[exec_index + 1:]
            prefix = [item for item in prefix if item != "--tty"]
            if tty_requested:
                prefix.insert(exec_index + 1, "--tty")
            argv = prefix + ["--"]

    args = parser.parse_args(argv)
    if exec_argv is not None:
        args.argv = exec_argv
    runtime = runtime_name(args.runtime)

    if args.command == "build":
        image = args.image
        if args.image == DEFAULT_IMAGE and args.variant != "slim":
            image = "localhost/py315t-agent:3.15.3-distroless"
        run([
            runtime, "build", "--target", f"runtime-{args.variant}",
            "-t", image, str(HERE),
        ])
        return

    if args.command == "run":
        workspace_volume = f"{args.name}-workspace"
        home_volume = f"{args.name}-home"
        command = [
            runtime, "run", "-d", "--name", args.name,
            "--label", "managed-by=free-threading-container-wiki",
            "--cpus", args.cpus,
            "--memory", args.memory,
            "--pids-limit", args.pids_limit,
            "--init",
            "--cap-drop", "ALL",
            "--security-opt", "no-new-privileges",
            "--network", args.network,
            "--tmpfs", "/tmp:rw,size=64m,mode=1777",
            "-v", f"{home_volume}:/home/nonroot",
        ]
        if not args.no_read_only:
            command.append("--read-only")
        if args.workspace:
            workspace = str(Path(args.workspace).resolve())
            command.extend(["-v", f"{workspace}:/workspace"])
        else:
            command.extend(["-v", f"{workspace_volume}:/workspace"])
        command.append(args.image)
        run(command)
        print(json.dumps({
            "name": args.name,
            "workspace": args.workspace or workspace_volume,
            "home": home_volume,
            "remove": f"{runtime} rm {args.name}（数据卷保留，需另行删除）",
        }, ensure_ascii=False))
        return

    if args.command in ("start", "restart"):
        run([runtime, args.command, args.name])
        return

    if args.command == "stop":
        run([runtime, "stop", "--time", str(args.time), args.name])
        return

    if args.command == "rm":
        command = [runtime, "rm"]
        if args.force:
            command.append("--force")
        command.append(args.name)
        run(command)
        return

    if args.command == "exec":
        argv = args.argv
        if argv and argv[0] == "--":
            argv = argv[1:]
        if not argv:
            raise SystemExit("exec 需要 -- 后的命令，例如：exec NAME -- python3.15t -VV")
        command = [runtime, "exec", "-i"]
        if args.tty:
            command.append("-t")
        command.append(args.name)
        command.extend(argv)
        run(command)
        return

    if args.command == "cp":
        run([runtime, "cp", args.source, args.destination])
        return

    if args.command == "logs":
        run([runtime, "logs", "--tail", args.tail, args.name])
        return

    if args.command == "status":
        raw = run([runtime, "inspect", args.name], capture=True)
        data = json.loads(raw)[0]
        host = data.get("HostConfig", {})
        state = data.get("State", {})
        summary = {
            "name": data.get("Name", "").lstrip("/"),
            "image": data.get("Config", {}).get("Image"),
            "running": state.get("Running"),
            "status": state.get("Status"),
            "exit_code": state.get("ExitCode"),
            "memory_bytes": host.get("Memory"),
            "nano_cpus": host.get("NanoCpus"),
            "pids_limit": host.get("PidsLimit"),
            "read_only_rootfs": host.get("ReadonlyRootfs"),
            "network_mode": host.get("NetworkMode"),
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return

    if args.command == "verify":
        script = (HERE / "verify_runtime.py").read_text(encoding="utf-8")
        output = run(
            [runtime, "exec", "-i", args.name, "python3.15t", "-"],
            capture=True, input_text=script,
        )
        print(output)
        return

    if args.command == "ps":
        command = [runtime, "ps"]
        if args.all:
            command.append("--all")
        run(command)
        return


if __name__ == "__main__":
    main()
