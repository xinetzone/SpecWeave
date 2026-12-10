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
    for key in ("JPUMAN_BIND_ADDR", "JPUMAN_PIDS_LIMIT", "JPUMAN_MEMORY_LIMIT"):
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


def test_merge_config_defaults_sudo_off(tmp_path, monkeypatch):
    monkeypatch.setattr("jpman_client.tasks.manage._project_root", lambda: tmp_path)
    (tmp_path / ".env").write_text("", encoding="utf-8")

    cfg = _merge_config(
        None, None, None, None, None, None, None, None,
        None, False,
    )

    assert cfg.grant_sudo is False
    assert cfg.security_opt == ["label=disable", "no-new-privileges"]
