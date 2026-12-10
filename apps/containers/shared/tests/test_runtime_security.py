"""rootless 容器运行安全基线的跨端契约测试。"""

from jpman_common.runtime_security import (
    CONTAINER_CAP_ADD,
    CONTAINER_CAP_DROP,
    CONTAINER_SECURITY_OPT,
    DEFAULT_BIND_ADDR,
    DEFAULT_MEMORY_LIMIT,
    DEFAULT_PIDS_LIMIT,
    container_security_kwargs,
    port_binding,
    security_cli_args,
)


def test_verified_minimum_baseline():
    assert DEFAULT_BIND_ADDR == "127.0.0.1"
    assert DEFAULT_PIDS_LIMIT == 1024
    assert DEFAULT_MEMORY_LIMIT == "32g"
    assert CONTAINER_CAP_DROP == ("ALL",)
    assert CONTAINER_CAP_ADD == (
        "CHOWN",
        "DAC_OVERRIDE",
        "FOWNER",
        "FSETID",
        "KILL",
        "SETGID",
        "SETUID",
        "SETPCAP",
        "NET_BIND_SERVICE",
        "SYS_CHROOT",
    )
    assert CONTAINER_SECURITY_OPT == ("label=disable", "no-new-privileges")


def test_port_binding_defaults_to_loopback_and_allows_explicit_override():
    assert port_binding(2223) == ("127.0.0.1", "2223")
    assert port_binding(8890, "0.0.0.0") == ("0.0.0.0", "8890")


def test_sdk_security_kwargs_uses_independent_lists():
    first = container_security_kwargs()
    second = container_security_kwargs()
    assert first == {
        "cap_drop": ["ALL"],
        "cap_add": list(CONTAINER_CAP_ADD),
        "security_opt": ["label=disable", "no-new-privileges"],
        "pids_limit": 1024,
        "mem_limit": "32g",
    }
    first["cap_add"].append("SYS_ADMIN")
    assert second["cap_add"] == list(CONTAINER_CAP_ADD)


def test_cli_security_args_contains_equivalent_options():
    args = security_cli_args()
    assert args == [
        "--cap-drop", "ALL",
        "--cap-add", "CHOWN",
        "--cap-add", "DAC_OVERRIDE",
        "--cap-add", "FOWNER",
        "--cap-add", "FSETID",
        "--cap-add", "KILL",
        "--cap-add", "SETGID",
        "--cap-add", "SETUID",
        "--cap-add", "SETPCAP",
        "--cap-add", "NET_BIND_SERVICE",
        "--cap-add", "SYS_CHROOT",
        "--security-opt", "label=disable",
        "--security-opt", "no-new-privileges",
        "--pids-limit", "1024",
        "--memory", "32g",
    ]


def test_resource_limits_can_be_overridden():
    kwargs = container_security_kwargs(pids_limit=2048, mem_limit="64g")
    assert kwargs["pids_limit"] == 2048
    assert kwargs["mem_limit"] == "64g"
    args = security_cli_args(pids_limit=2048, mem_limit="64g")
    assert args[-4:] == ["--pids-limit", "2048", "--memory", "64g"]
