"""run 的 SDK/CLI 两条路径必须下发同一组运行安全基线。"""

from jpman_client.tasks import client_core
from jpman_client.tasks.manage import _merge_config
from jpman_client.tasks.utils import ContainerConfig


def _config(**overrides):
    values = {
        "name": "p0-wiring",
        "image": "localhost/p0:test",
        "workspace": "/tmp/p0-workspace",
        "user_password": "test-only",
        "jupyter_token": "test-only",
    }
    values.update(overrides)
    return ContainerConfig(**values)


def _clean_env(monkeypatch):
    for key in (
        "JPUMAN_BIND_ADDR", "JPUMAN_PIDS_LIMIT", "JPUMAN_MEMORY_LIMIT",
        # B-scheme 宿主 socket 直通默认关闭：不清理会让本地 shell 的显式
        # 开启泄漏进断言（默认路径必须零暴露）。
        "HOST_PODMAN_SOCK",
    ):
        monkeypatch.delenv(key, raising=False)


def test_sdk_run_kwargs_apply_loopbox_and_security(monkeypatch):
    _clean_env(monkeypatch)
    monkeypatch.setattr(client_core, "podman_sock_path", lambda: "/run/user/1006/podman/podman.sock")

    kwargs = client_core._sdk_run_kwargs(_config(), "/tmp/p0-workspace")

    assert kwargs["ports"] == {
        "22/tcp": ("127.0.0.1", "2222"),
        "8888/tcp": ("127.0.0.1", "8888"),
    }
    assert kwargs["cap_drop"] == ["ALL"]
    assert len(kwargs["cap_add"]) == 10
    assert kwargs["security_opt"] == ["label=disable", "no-new-privileges"]
    assert kwargs["pids_limit"] == 1024
    assert kwargs["mem_limit"] == "32g"
    assert kwargs["environment"]["GRANT_SUDO"] == "no"
    # 默认零暴露：不挂宿主 socket、不注入 HOST_PODMAN_SOCK
    assert kwargs["volumes"] == {
        "/tmp/p0-workspace": {"bind": "/workspace", "mode": "rw"},
    }
    assert "HOST_PODMAN_SOCK" not in kwargs["environment"]


def test_sdk_run_kwargs_host_sock_optin_mounts_and_injects(monkeypatch):
    """显式 HOST_PODMAN_SOCK=auto：socket 同路径挂载 + env 注入。"""
    _clean_env(monkeypatch)
    monkeypatch.setenv("HOST_PODMAN_SOCK", "auto")
    monkeypatch.setattr(client_core, "podman_sock_path", lambda: "/run/user/1006/podman/podman.sock")

    kwargs = client_core._sdk_run_kwargs(_config(), "/tmp/p0-workspace")

    sock = "/run/user/1006/podman/podman.sock"
    assert kwargs["volumes"][sock] == {"bind": sock, "mode": "rw"}
    assert kwargs["environment"]["HOST_PODMAN_SOCK"] == sock


def test_sdk_run_kwargs_explicit_sudo_drops_nnp(monkeypatch):
    _clean_env(monkeypatch)
    monkeypatch.setattr(client_core, "podman_sock_path", lambda: "/run/user/1006/podman/podman.sock")

    kwargs = client_core._sdk_run_kwargs(_config(grant_sudo=True), "/tmp/p0-workspace")

    assert kwargs["security_opt"] == ["label=disable"]
    assert kwargs["environment"]["GRANT_SUDO"] == "yes"


def test_cli_command_matches_sdk_security_baseline(monkeypatch):
    _clean_env(monkeypatch)
    commands = []
    monkeypatch.setattr(client_core, "podman_sock_path", lambda: "/run/user/1006/podman/podman.sock")
    monkeypatch.setattr(client_core, "cli_container_exists", lambda *args: False)
    monkeypatch.setattr(client_core, "run_cmd", lambda ctx, cmd, **kwargs: commands.append(cmd))

    client_core._run_via_cli(None, _config(), "/tmp/p0-workspace")

    assert len(commands) == 1
    command = commands[0]
    assert "-p 127.0.0.1:2222:22" in command
    assert "-p 127.0.0.1:8888:8888" in command
    assert "--cap-drop ALL" in command
    assert "--cap-add SYS_CHROOT" in command
    assert "--security-opt label=disable" in command
    assert "--security-opt no-new-privileges" in command
    assert "--pids-limit 1024" in command
    assert "--memory 32g" in command
    assert "-e GRANT_SUDO=no" in command
    assert "--privileged" not in command


def test_cli_explicit_sudo_removes_nnp(monkeypatch):
    _clean_env(monkeypatch)
    commands = []
    monkeypatch.setattr(client_core, "podman_sock_path", lambda: "/run/user/1006/podman/podman.sock")
    monkeypatch.setattr(client_core, "cli_container_exists", lambda *args: False)
    monkeypatch.setattr(client_core, "run_cmd", lambda ctx, cmd, **kwargs: commands.append(cmd))

    client_core._run_via_cli(None, _config(grant_sudo=True), "/tmp/p0-workspace")

    command = commands[0]
    assert "--security-opt no-new-privileges" not in command
    assert "--security-opt label=disable" in command
    assert "-e GRANT_SUDO=yes" in command


def test_cli_default_omits_host_socket(monkeypatch):
    """默认零暴露：CLI 命令不得出现 socket bind (`-v ...podman.sock`) 或 env。"""
    _clean_env(monkeypatch)
    commands = []
    monkeypatch.setattr(client_core, "podman_sock_path", lambda: "/run/user/1006/podman/podman.sock")
    monkeypatch.setattr(client_core, "cli_container_exists", lambda *args: False)
    monkeypatch.setattr(client_core, "run_cmd", lambda ctx, cmd, **kwargs: commands.append(cmd))

    client_core._run_via_cli(None, _config(), "/tmp/p0-workspace")

    command = commands[0]
    assert "podman.sock" not in command
    assert "HOST_PODMAN_SOCK" not in command


def test_cli_host_sock_optin_adds_bind_and_env(monkeypatch):
    """显式 HOST_PODMAN_SOCK=auto：`-v sock:sock` 与 `-e HOST_PODMAN_SOCK=sock` 同时下发。"""
    _clean_env(monkeypatch)
    monkeypatch.setenv("HOST_PODMAN_SOCK", "auto")
    commands = []
    monkeypatch.setattr(client_core, "podman_sock_path", lambda: "/run/user/1006/podman/podman.sock")
    monkeypatch.setattr(client_core, "cli_container_exists", lambda *args: False)
    monkeypatch.setattr(client_core, "run_cmd", lambda ctx, cmd, **kwargs: commands.append(cmd))

    client_core._run_via_cli(None, _config(), "/tmp/p0-workspace")

    sock = "/run/user/1006/podman/podman.sock"
    command = commands[0]
    assert f"-v {sock}:{sock}" in command
    assert f"-e HOST_PODMAN_SOCK={sock}" in command


def test_merge_config_defaults_sudo_off(tmp_path, monkeypatch):
    monkeypatch.setattr("jpman_client.tasks.manage._project_root", lambda: tmp_path)
    (tmp_path / ".env").write_text("", encoding="utf-8")

    cfg = _merge_config(
        None, None, None, None, None, None, None, None,
        None, False,
    )

    assert cfg.grant_sudo is False
    assert cfg.security_opt == ["label=disable", "no-new-privileges"]
