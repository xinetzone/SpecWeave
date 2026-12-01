"""栈命名空间注册表面黄金清单（T4 AC-1：任务名/参数/短选项/命名空间不回归）。

直接验证生产入口 ``jpman_client.tasks.ns``（invoke Collection），等价于
``invoke --list`` + ``invoke <task> --help`` 的程序化快照，无需起子进程。
"""

import inspect

from invoke import Task

from jpman_client.tasks import deploykit as deploykit_mod
from jpman_client.tasks import monetize as monetize_mod
from jpman_client.tasks import quant as quant_mod
from jpman_client.tasks import native as native_mod
from jpman_client.tasks import ns

SIX = ("build", "down", "logs", "ps", "smoke", "up")


def _col(name: str):
    return ns.collections[name]


def _params(task: Task) -> list[str]:
    return [p for p in inspect.signature(task.body).parameters if p != "c"]


def test_namespace_task_sets():
    assert set(_col("quant").tasks) == set(SIX)
    assert set(_col("native").tasks) == {*SIX, "build-tvm", "wheel", "save", "load"}
    assert set(_col("monetize").tasks) == {*SIX, "build-native", "wheel"}
    assert set(_col("deploykit").tasks) == {*SIX, "save", "load"}
    # 原 wheel 消费运行时栈（命名空间前缀 xmnnr*）随客户离线交付链路迁出为
    # 独立应用 apps/containers/offline-delivery，此处不再注册集合。
    assert [n for n in ns.collections if n.startswith("xmnnr")] == []


def test_root_and_alias_namespaces_intact():
    # 根 7 命令 + container/env 别名命名空间不被栈重构影响
    assert set(ns.tasks) >= {
        "load", "images", "save", "run", "stop", "status", "clean",
    }
    assert set(_col("container").tasks) == {
        "load", "images", "save", "run", "stop", "status", "clean",
    }
    assert set(_col("env").tasks) == {"build-layer", "run-cmd", "shell"}


def test_docstrings_golden():
    q, x, m = _col("quant"), _col("native"), _col("monetize")
    assert q.tasks["build"].__doc__.startswith("构建 ONNX 量化叠加镜像")
    assert q.tasks["smoke"].__doc__ == "运行 3 个纯 ONNX 冒烟（动态 INT8 / FP16 / 静态 QDQ）。"
    assert x.tasks["build-tvm"].__doc__.startswith("栈内编译 TVM C++ 原生库")
    assert x.tasks["wheel"].__doc__.startswith("栈内执行 Nuitka 全流程打包")
    assert m.tasks["build-native"].__doc__.startswith("栈内 clang++ 编译")
    assert m.tasks["wheel"].__doc__.startswith("栈内 setuptools 打 agent-monetize")
    d = _col("deploykit")
    assert d.tasks["build"].__doc__.startswith("构建 xmnn-deploy-kit 叠加镜像")
    assert d.tasks["smoke"].__doc__.startswith("运行 xmnn-deploy-kit 冒烟")


def test_signatures_golden():
    q, x, m, d = _col("quant"), _col("native"), _col("monetize"), _col("deploykit")
    # build 参数集（native 多 conda_mirror 与 torch）
    assert _params(q.tasks["build"]) == ["tag", "base_image", "pip_mirror", "no_cache"]
    assert _params(x.tasks["build"]) == [
        "tag", "base_image", "pip_mirror", "conda_mirror", "torch", "no_cache",
    ]
    assert _params(m.tasks["build"]) == ["tag", "base_image", "pip_mirror", "no_cache"]
    # deploykit 无 conda 镜像/torch 定制，与 monetize 同签（四参）
    assert _params(d.tasks["build"]) == ["tag", "base_image", "pip_mirror", "no_cache"]
    # up/smoke：形参面 = 能力并集——quant/native 有 gpu，native 另有 offline 三态
    # 与透传主层/GUI/USB 三覆盖；deploykit 无 gpu/透传，仅 offline 三态
    assert _params(q.tasks["up"]) == ["gpu", "skip_build"]
    assert _params(x.tasks["up"]) == [
        "gpu", "passthrough", "gui", "usb", "skip_build", "offline", "no_offline",
    ]
    assert _params(m.tasks["up"]) == ["skip_build"]
    assert _params(d.tasks["up"]) == ["skip_build", "offline", "no_offline"]
    # 离线镜像归档（仅 supports_offline 栈生成）：native 带 torch 形态过滤，deploykit 无
    assert _params(x.tasks["save"]) == ["tag", "cache_dir"]
    assert _params(x.tasks["load"]) == ["path", "cache_dir"]
    assert _params(d.tasks["save"]) == ["tag", "cache_dir"]
    assert _params(d.tasks["load"]) == ["path", "cache_dir"]
    assert _params(q.tasks["smoke"]) == ["gpu"]
    assert _params(x.tasks["smoke"]) == ["gpu", "passthrough", "gui", "usb"]
    assert _params(m.tasks["smoke"]) == []
    assert _params(d.tasks["smoke"]) == []
    # 其余四任务
    for col in (q, x, m, d):
        assert _params(col.tasks["down"]) == ["volumes"]
        assert _params(col.tasks["logs"]) == ["tail"]
        assert _params(col.tasks["ps"]) == []
    # 长任务
    assert _params(x.tasks["build-tvm"]) == []
    assert _params(x.tasks["wheel"]) == ["jobs", "clean", "tvm_flags"]
    assert _params(m.tasks["build-native"]) == []
    assert _params(m.tasks["wheel"]) == []


def test_auto_shortflags_quant_on_others_off():
    for name in SIX:
        assert _col("quant").tasks[name].auto_shortflags is True
        assert _col("native").tasks[name].auto_shortflags is False
        assert _col("monetize").tasks[name].auto_shortflags is False
        assert _col("deploykit").tasks[name].auto_shortflags is False
    assert _col("native").tasks["save"].auto_shortflags is False
    assert _col("native").tasks["load"].auto_shortflags is False
    assert _col("deploykit").tasks["save"].auto_shortflags is False
    assert _col("deploykit").tasks["load"].auto_shortflags is False
    assert _col("native").tasks["wheel"].auto_shortflags is False
    assert _col("monetize").tasks["wheel"].auto_shortflags is False


def test_modules_bounded_and_declarative():
    """T4 AC-5：声明模块 ≤160 行，且不再内嵌同构编排函数。"""
    for mod in (quant_mod, native_mod, monetize_mod, deploykit_mod):
        assert len(inspect.getsource(mod).splitlines()) <= 160, mod.__name__
        src = inspect.getsource(mod)
        for forbidden in ("def _gate_platform", "def _compose_argv", "def _run_compose",
                          "def _reconcile_stale_containers", "def _prepare_env"):
            assert forbidden not in src, (mod.__name__, forbidden)
