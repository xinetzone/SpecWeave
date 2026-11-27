"""A Docker Engine API subset on a unix socket.

The point of the exercise: compatibility lives in the API, not in a
reimplementation of the CLI. Enough of the API here to let ``docker create``,
``docker start``, ``docker ps``, ``docker logs``, ``docker wait`` and
``docker rm`` talk to pyctr.

Known gap (M2): ``attach`` and hijacked streams, which ``docker run`` and
``docker run -it`` need.
"""

import http.server
import json
import os
import re
import socket
import socketserver
import urllib.parse
from pathlib import Path

from .runtime import Runtime, Spec

API_VERSION = "1.44"
MIN_API_VERSION = "1.24"


class UnixHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    address_family = getattr(socket, "AF_UNIX", 1)  # importable on Windows for tests

    def __init__(self, socket_path: str, handler, runtime: Runtime):
        self.runtime = runtime
        self.socket_path = socket_path
        Path(socket_path).parent.mkdir(parents=True, exist_ok=True)
        try:
            os.unlink(socket_path)
        except FileNotFoundError:
            pass
        super().__init__(socket_path, handler)
        os.chmod(socket_path, 0o660)

    def server_bind(self) -> None:
        self.socket.bind(self.server_address)
        self.server_name = "pyctr"
        self.server_port = 0

    def get_request(self):
        connection, _ = self.socket.accept()
        return connection, ("local", 0)


class EngineHandler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "pyctr/0.1"

    def log_message(self, fmt: str, *args) -> None:  # keep the console clean
        return

    # -- helpers -----------------------------------------------------------
    @property
    def runtime(self) -> Runtime:
        return self.server.runtime

    def _body(self) -> dict:
        length = int(self.headers.get("Content-Length") or 0)
        if not length:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw or b"{}")

    def _send(self, payload, code: int = 200, headers: dict | None = None) -> None:
        data = b"" if payload is None else json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Api-Version", API_VERSION)
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        if data:
            self.wfile.write(data)

    def _empty(self, code: int = 204) -> None:
        self.send_response(code)
        self.send_header("Content-Length", "0")
        self.send_header("Api-Version", API_VERSION)
        self.end_headers()

    def _fail(self, code: int, message: str) -> None:
        self._send({"message": message}, code)

    # -- routing -----------------------------------------------------------
    def do_GET(self) -> None:
        self._dispatch("GET")

    def do_HEAD(self) -> None:
        self._dispatch("HEAD")

    def do_POST(self) -> None:
        self._dispatch("POST")

    def do_DELETE(self) -> None:
        self._dispatch("DELETE")

    def _dispatch(self, method: str) -> None:
        parsed = urllib.parse.urlsplit(self.path)
        path = re.sub(r"^/v[0-9.]+(?=/|$)", "", parsed.path) or "/"
        query = urllib.parse.parse_qs(parsed.query)
        try:
            self._route(method, path, query)
        except KeyError as exc:
            self._fail(404, str(exc))
        except TimeoutError as exc:
            self._fail(500, str(exc))
        except Exception as exc:  # noqa: BLE001 - the API must answer, not crash
            self._fail(500, f"{type(exc).__name__}: {exc}")

    def _route(self, method: str, path: str, query: dict) -> None:
        if path == "/_ping":
            self._ping(method)
            return
        if path == "/version" and method == "GET":
            self._send(
                {
                    "Version": "0.1.0-pyctr",
                    "ApiVersion": API_VERSION,
                    "MinAPIVersion": MIN_API_VERSION,
                    "GitCommit": "prototype",
                    "GoVersion": "",
                    "Os": "linux",
                    "Arch": "amd64",
                    "KernelVersion": os.uname().release if hasattr(os, "uname") else "unknown",
                }
            )
            return
        if path == "/info" and method == "GET":
            containers = self.runtime.list(True)
            self._send(
                {
                    "ID": "pyctr",
                    "Containers": len(containers),
                    "ContainersRunning": sum(1 for c in containers if c.status == "running"),
                    "ContainersPaused": 0,
                    "ContainersStopped": sum(1 for c in containers if c.status != "running"),
                    "Images": len(list((self.runtime.images).glob("sha256-*"))),
                    "Driver": "overlay2",
                    "DockerRootDir": str(self.runtime.data_dir),
                    "ServerVersion": "0.1.0-pyctr",
                    "OSType": "linux",
                }
            )
            return
        if path == "/images/json" and method == "GET":
            self._send(self._images())
            return
        if path == "/images/create" and method == "POST":
            self._pull(query)
            return
        if path == "/containers/json" and method == "GET":
            show_all = query.get("all", ["0"])[0] in ("1", "true")
            self._send([self._summary(c) for c in self.runtime.list(show_all)])
            return
        if path == "/containers/create" and method == "POST":
            self._create(query)
            return

        match = re.fullmatch(r"/containers/([^/]+)(?:/([a-z]+))?", path)
        if match:
            container_id, action = match.groups()
            self._container(method, container_id, action, query)
            return

        self._fail(404, f"unsupported endpoint {method} {path}")

    # -- endpoints ---------------------------------------------------------
    def _ping(self, method: str) -> None:
        body = b"OK"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Api-Version", API_VERSION)
        self.send_header("Docker-Experimental", "false")
        self.send_header("Ostype", "linux")
        self.end_headers()
        if method != "HEAD":
            self.wfile.write(body)

    def _images(self) -> list[dict]:
        index = self.runtime._read_index()
        grouped: dict[str, list[str]] = {}
        for reference, image_id in index.items():
            grouped.setdefault(image_id, []).append(reference)
        return [
            {"Id": image_id, "RepoTags": sorted(tags), "RepoDigests": [], "Created": 0, "Size": 0, "Labels": {}}
            for image_id, tags in grouped.items()
        ]

    def _pull(self, query: dict) -> None:
        reference = query.get("fromImage", [""])[0]
        tag = query.get("tag", [""])[0]
        if tag and ":" not in reference.rsplit("/", 1)[-1]:
            reference = f"{reference}:{tag}"
        if not reference:
            self._fail(400, "fromImage is required")
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        try:
            image_id = self.runtime.pull(reference)
            lines = [{"status": f"Pulling {reference}"}, {"status": f"Downloaded {image_id}"}]
        except Exception as exc:  # noqa: BLE001 - stream the error like Docker does
            lines = [{"error": f"{type(exc).__name__}: {exc}"}]
        for line in lines:
            self.wfile.write(json.dumps(line).encode() + b"\n")
        self.wfile.flush()

    def _create(self, query: dict) -> None:
        body = self._body()
        host = body.get("HostConfig") or {}
        nano = host.get("NanoCpus") or 0
        spec = Spec(
            image=body.get("Image", ""),
            argv=list(body.get("Cmd") or []),
            env=_env_dict(body.get("Env") or []),
            cwd=body.get("WorkingDir") or "/",
            hostname=body.get("Hostname") or "pyctr",
            memory=host.get("Memory") or None,
            cpus=round(nano / 1e9, 4) if nano else None,
            pids=host.get("PidsLimit") or None,
            tty=bool(body.get("Tty")),
        )
        if not spec.image:
            self._fail(400, "Config.Image is required")
            return
        name = query.get("name", [None])[0]
        container_id = self.runtime.create(spec, name)
        self._send({"Id": container_id, "Warnings": []}, 201)

    def _container(self, method: str, container_id: str, action: str | None, query: dict) -> None:
        if method == "GET" and action == "json":
            self._send(self._inspect(container_id))
            return
        if method == "GET" and action == "logs":
            self._logs(container_id, query)
            return
        if method == "DELETE" and action is None:
            force = query.get("force", ["0"])[0] in ("1", "true")
            self.runtime.remove(container_id, force)
            self._empty()
            return
        if method == "POST" and action == "start":
            self.runtime.start(container_id)
            self._empty()
            return
        if method == "POST" and action == "wait":
            code = self.runtime.wait(container_id)
            self._send({"StatusCode": code})
            return
        if method == "POST" and action in ("stop", "kill"):
            timeout = float(query.get("t", ["10"])[0] or 10)
            self.runtime.stop(container_id, timeout if action == "stop" else 0.5)
            self._empty()
            return
        self._fail(404, f"unsupported container action {method} {action}")

    def _summary(self, container) -> dict:
        running = container.status == "running"
        command = " ".join(container.spec.argv) or "(image default)"
        return {
            "Id": container.id,
            "Names": [f"/{container.name}"],
            "Image": container.spec.image,
            "ImageID": container.image_id,
            "Command": command,
            "Created": int(container.created),
            "State": "running" if running else "exited",
            "Status": "Up" if running else f"Exited ({container.exit_code})",
            "Ports": [],
            "Labels": {},
        }

    def _inspect(self, container_id: str) -> dict:
        container = self.runtime.load(container_id)
        running = container.status == "running"
        return {
            "Id": container.id,
            "Name": f"/{container.name}",
            "Created": container.created,
            "Image": container.image_id,
            "State": {
                "Status": container.status,
                "Running": running,
                "Paused": False,
                "Pid": container.pid or 0,
                "ExitCode": container.exit_code or 0,
                "StartedAt": container.started_at,
                "FinishedAt": container.finished_at,
            },
            "Config": {
                "Image": container.spec.image,
                "Cmd": container.spec.argv,
                "Env": [f"{k}={v}" for k, v in container.spec.env.items()],
                "Tty": container.spec.tty,
                "Hostname": container.spec.hostname,
            },
            "HostConfig": {"Memory": container.spec.memory or 0, "PidsLimit": container.spec.pids or 0},
        }

    def _logs(self, container_id: str, query: dict) -> None:
        container = self.runtime.load(container_id)
        follow = query.get("follow", ["0"])[0] in ("1", "true")
        want_out = query.get("stdout", ["0"])[0] in ("1", "true")
        want_err = query.get("stderr", ["0"])[0] in ("1", "true")
        if not (want_out or want_err):
            want_out = want_err = True

        paths = self.runtime.logs(container_id)
        streams = []
        if want_out:
            streams.append((1, paths["stdout"]))
        if want_err:
            streams.append((2, paths["stderr"]))

        self.send_response(200)
        self.send_header("Content-Type", "application/vnd.docker.raw-stream")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True

        offsets = {stream: 0 for stream, _ in streams}
        while True:
            wrote = False
            for stream, path in streams:
                if not path.is_file():
                    continue
                with path.open("rb") as handle:
                    handle.seek(offsets[stream])
                    chunk = handle.read()
                if not chunk:
                    continue
                offsets[stream] += len(chunk)
                if container.spec.tty:
                    self.wfile.write(chunk)
                else:
                    header = bytes([stream, 0, 0, 0]) + len(chunk).to_bytes(4, "big")
                    self.wfile.write(header + chunk)
                wrote = True
            if wrote:
                self.wfile.flush()
            if not follow:
                return
            current = self.runtime.load(container_id)
            if current.status != "running" and not wrote:
                return
            import time

            time.sleep(0.05)


def _env_dict(items: list[str]) -> dict[str, str]:
    result: dict[str, str] = {}
    for item in items:
        key, sep, value = item.partition("=")
        if sep:
            result[key] = value
    return result


def serve(runtime: Runtime, socket_path: str) -> None:
    server = UnixHTTPServer(socket_path, EngineHandler, runtime)
    print(f"pyctr engine listening on unix://{socket_path}", flush=True)
    server.serve_forever()
