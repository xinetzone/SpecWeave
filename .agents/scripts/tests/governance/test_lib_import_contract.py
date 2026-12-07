"""lib/ 顶层导入契约测试。

守护 thin-entry-shim 重组范式：无论实现迁入哪个子包，`lib` 顶层的模块路径
与公开符号必须保持不变，否则外部 241 处 sys.path 注入点与全部 import 失效。

本测试在重组前后都必须通过——它是「重组是否等价」的可机械判据。
"""

import importlib
import os
import sys
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[2]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

# 契约清单：模块名 -> 必须可从 lib 顶层导入的公开符号
# 依据 2026-12-05 实测的外部引用面（见 .temp/exports/20261205-scripts-reorg/km.out）
CONTRACT = {
    "knowledge_adversarial": [],
    "knowledge_backup": [],
    "knowledge_classification": [
        "VALID_KNOWLEDGE_TYPES",
        "VALID_VALIDATION_STATUSES",
    ],
    "knowledge_crypto": [],
    "knowledge_defense": [],
    "knowledge_fuzzer": [],
    "knowledge_graph_core": [
        "KnowledgeGraphBuilder",
        "build_graph_from_config",
        "load_config",
        "main",
    ],
    "knowledge_integrity": [],
    "knowledge_search": [
        "sanitize_query",
        "search_knowledge",
    ],
    "knowledge_security": [],
    # ps1 家族（2026-12-07 归拢）：实现 + 共享测试用例，docstring 显式声明配套关系
    "ps1_syntax": [
        "detect_ps_version_from_content",
        "iter_code_chars",
        "iter_code_chars_no_comments",
        "find_non_whitespace",
        "skip_line_comments",
        "skip_whitespace_and_comments",
        "find_comment_block_end",
        "set_debug",
    ],
    "ps1_test_cases": [
        "InsertPointCase",
        "BraceDepthCase",
        "InsertCodeCase",
        "HereStringCase",
        "VersionDetectCase",
        "export_cases_as_json",
        "write_json",
        "main",
    ],
    # api_docs 家族（2026-12-07 归拢）：生成器 + 内部注册表数据模块。
    # lib/__init__.py 从这里导入 generate_api_docs / write_split_docs，
    # tests/docs/test_api_docs_split.py 以 `from lib import api_docs` 取模块。
    # 私有符号同样列出：测试与生成流程经垫片访问它们。
    "api_docs": [
        "generate_api_docs",
        "write_split_docs",
        "main",
        "API_DOCS_START",
        "API_DOCS_END",
        "_get_modules",
        "_split_docs_block",
        "_DEV_WORKFLOW",
    ],
}

# 枢纽模块：被全库大量引用，必须留在 lib 顶层（不可迁入子包）
HUB_MODULES = [
    "python310_version_check",
    "cli",
    "project",
    "frontmatter",
    "markdown",
    "atomic_write",
    "patterns",
]


@pytest.mark.parametrize("module_name", sorted(CONTRACT))
def test_flat_module_importable(module_name):
    """契约：模块必须可从 lib 顶层导入（路径不变）。

    第三方依赖缺失（cryptography 等）不属契约违反，跳过而非失败——
    契约守护的是「路径与符号不变」，依赖完整性由各自模块的测试负责。
    """
    try:
        mod = importlib.import_module(f"lib.{module_name}")
    except ModuleNotFoundError as e:
        # 仅当缺失的是第三方包时跳过；若缺失的是 lib 内部模块则是契约违反
        if e.name and not e.name.startswith("lib"):
            pytest.skip(f"{module_name} 缺第三方依赖 {e.name}")
        raise
    assert mod is not None


@pytest.mark.parametrize("module_name", sorted(CONTRACT))
def test_public_symbols_present(module_name):
    """契约：外部引用的公开符号必须仍可从顶层模块取到。"""
    symbols = CONTRACT[module_name]
    if not symbols:
        pytest.skip(f"{module_name} 无外部符号依赖")
    try:
        mod = importlib.import_module(f"lib.{module_name}")
    except ModuleNotFoundError as e:
        if e.name and not e.name.startswith("lib"):
            pytest.skip(f"{module_name} 缺第三方依赖 {e.name}")
        raise
    missing = [s for s in symbols if not hasattr(mod, s)]
    assert not missing, f"lib.{module_name} 缺失公开符号: {missing}"


@pytest.mark.parametrize("module_name", HUB_MODULES)
def test_hub_modules_stay_flat(module_name):
    """契约：枢纽模块必须留在 lib 顶层，不得迁入子包。

    判据：lib 外引用数 >= 8（python310_version_check 373、cli 63、project 42、
    frontmatter 19、markdown 15、atomic_write 14、patterns 8）。
    """
    mod = importlib.import_module(f"lib.{module_name}")
    # 枢纽模块本身必须可导入；其 __file__ 应在 lib 顶层而非子包内
    assert mod.__file__ is not None
    path = Path(mod.__file__).resolve()
    assert path.parent.name == "lib", (
        f"枢纽模块 {module_name} 被迁入子包: {path.parent.name}/"
    )


def test_knowledge_family_keeps_internal_cohesion():
    """契约：knowledge 家族内部依赖链必须完整（迁移后仍可互导）。

    knowledge_adversarial 依赖 5 个同族模块；若家族模块被误删或导入路径
    断裂，这些依赖会在 handler 执行时 ImportError（静默失效）。
    """
    for dep in ("knowledge_crypto", "knowledge_defense", "knowledge_integrity",
                "knowledge_search", "knowledge_security"):
        try:
            assert importlib.import_module(f"lib.{dep}") is not None
        except ModuleNotFoundError as e:
            if e.name and not e.name.startswith("lib"):
                pytest.skip(f"{dep} 缺第三方依赖 {e.name}")
            raise


def test_knowledge_adversarial_handlers_registered():
    """契约：对抗审查调度表必须完整（3 个 handler 依赖家族模块）。

    回归守护：若家族模块被误删或导入路径断裂，handler 会在执行时 ImportError。
    """
    adversarial = importlib.import_module("lib.knowledge_adversarial")
    handlers = getattr(adversarial, "_SCENARIO_HANDLERS", None)
    assert handlers, "knowledge_adversarial._SCENARIO_HANDLERS 缺失"
    for name in ("decrypt_with_wrong_key", "tamper_content_keep_checksum",
                 "path_traversal_read"):
        assert name in handlers, f"调度表缺失 handler: {name}"


# ── ps1 家族专属契约 ────────────────────────────────────────────────────────
# 依据 2026-12-07 实测：ps1_syntax 994 行（lib 外引用 3）、ps1_test_cases 995 行
# （lib 外引用 1，含 CLI 入口）。垫片必须用 importlib 转发全部符号而非 import *，
# 因为 _calc_brace_depth / _skip_ps1_here_string 等私有符号有外部引用。


def test_ps1_syntax_private_symbols_reachable():
    """契约：ps1_syntax 的私有符号必须经垫片可达。

    Pester 端与 tests/powershell/test_ps1_syntax.py 引用了 _calc_brace_depth、
    _skip_ps1_here_string 等下划线符号；垫片若用 `import *` 会丢失它们。
    """
    mod = importlib.import_module("lib.ps1_syntax")
    for sym in ("_calc_brace_depth", "_skip_ps1_here_string",
                "_resolve_target_version", "_trace"):
        assert hasattr(mod, sym), f"lib.ps1_syntax 缺失私有符号 {sym}（垫片未转发）"


def test_ps1_test_cases_cli_entry_intact():
    """契约：ps1_test_cases 的 CLI 入口必须仍可用。

    `python -m lib.ps1_test_cases --export-json` 是 Pester 端的数据源
    （tests/powershell/test_ps1_syntax_unified.ps1 L44 提示用户运行此命令）。
    垫片若只转发符号而漏掉 main()，跨平台测试会静默空转。
    """
    mod = importlib.import_module("lib.ps1_test_cases")
    assert hasattr(mod, "main"), "lib.ps1_test_cases 缺失 main()（垫片未转发 CLI 入口）"
    assert callable(mod.main)


# ── 垫片 CLI 入口契约（真跑子进程）────────────────────────────────────────
# 2026-12-07 回归：`python -m lib.ps1_test_cases --export-json` 静默退出 0、
# 不导出任何文件。根因是垫片只转发符号、自身没有 __main__ 块——`python -m`
# 运行的是垫片而不是实现，于是 main() 虽然可达却永远不被调用。
# 上面的 hasattr(mod, "main") 守不住这种情况（符号在，入口不在），
# 所以这里必须真起子进程跑一次。


@pytest.mark.parametrize(
    "module, args, expected_rc, needle",
    [
        # 不带参数只打印用法并返回 1，不写任何文件
        ("lib.ps1_test_cases", [], 1, "Usage: python -m lib.ps1_test_cases"),
        ("lib.knowledge_graph_core", ["--help"], 0, "usage:"),
    ],
    ids=["ps1_test_cases", "knowledge_graph_core"],
)
def test_shim_cli_entry_actually_runs(module, args, expected_rc, needle):
    """契约：经垫片执行的 `python -m lib.<module>` 必须真正进入实现的 main()。"""
    import subprocess

    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    proc = subprocess.run(
        [sys.executable, "-m", module, *args],
        cwd=str(SCRIPTS_DIR),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        timeout=180,
    )
    assert needle in proc.stdout, (
        f"`python -m {module}` 未输出用法说明（垫片缺 __main__ 块，命令静默空转）。\n"
        f"rc={proc.returncode}\nstdout={proc.stdout!r}\nstderr={proc.stderr[-400:]!r}"
    )
    assert proc.returncode == expected_rc


def test_ps1_test_cases_write_json_targets_pester_fixture():
    """契约：write_json() 默认导出位置必须与 Pester 端读取位置一致。

    存量 bug（2026-12-07 发现并修复）：默认目标原为 tests/ps1_syntax_cases.json
    （未被 git 跟踪、零引用者），而 Pester 端 test_ps1_syntax_unified.ps1 L27
    读取 tests/powershell/ps1_syntax_cases.json —— 导出命令跑完 Pester 读不到
    数据，跨平台测试静默空转。
    """
    mod = importlib.import_module("lib.ps1_test_cases")
    data = mod.export_cases_as_json()
    assert data, "export_cases_as_json() 返回空"
    # 断言五类用例齐全（与 Pester 端消费的 JSON 结构一致）
    for key in ("insert_point_cases", "brace_depth_cases", "insert_code_cases",
                "here_string_cases", "version_detect_cases"):
        assert key in data, f"导出数据缺失 {key}"

    # 断言默认路径语义指向 tests/powershell/（不实际写文件）
    import inspect
    src = inspect.getsource(mod.write_json)
    assert "powershell" in src, (
        "write_json() 默认路径未指向 tests/powershell/，"
        "Pester 端将读不到导出数据"
    )


# ── api_docs 家族专属契约 ──────────────────────────────────────────────────
# 依据 2026-12-07 实测：api_docs 275 行（lib 外引用 1）+ _api_modules_data
# 409 行（lib 外引用 0，docstring 明写「内部数据模块」）。
# 本族垫片不替换 sys.modules 条目（lib/__init__.py 预先导入它，替换后
# `python -m lib.api_docs` 会因 spec 不一致报 ImportError），因此注册表改为
# 经 modules 参数显式注入，测试不再改写模块级变量。


def test_api_docs_explicit_modules_injection():
    """契约：显式传入的注册表必须生效，不被内置注册表覆盖。"""
    from lib import api_docs

    fixture = [{"num": 1, "slug": "zz", "title": "lib.zz — 契约夹具",
                "filename": "01-zz.md", "body": ["夹具正文。\n"]}]
    assert "契约夹具" in api_docs.generate_api_docs(modules=fixture)
    assert "lib.project" not in api_docs.generate_api_docs(modules=fixture)


def test_api_docs_shim_forwards_implementation_objects():
    """契约：lib.api_docs 转出的可调用对象必须就是子包实现里的同一批对象。"""
    import lib.api_docs as shim
    import lib.api_docs_gen.api_docs as impl

    for name in ("generate_api_docs", "write_split_docs", "main",
                 "_get_modules", "_split_docs_block"):
        assert getattr(shim, name) is getattr(impl, name), (
            f"lib.api_docs.{name} 不是实现中的同一对象（垫片未转发或复制了实现）"
        )
    # CLI 经垫片执行时依赖 main；lib_dir 由实现的 __file__ 推导，必须仍是 lib/
    assert impl.Path(impl.__file__).resolve().parents[1] == SCRIPTS_DIR / "lib"


def test_api_docs_cli_entry_actually_runs():
    """契约：`python -m lib.api_docs`（单文件预览）必须真正输出生成内容。

    这是 lib/README.md 记载的命令形式。只跑不带 --split 的预览模式，
    不向仓库写任何文件。
    """
    import subprocess

    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    proc = subprocess.run(
        [sys.executable, "-m", "lib.api_docs"],
        cwd=str(SCRIPTS_DIR),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        timeout=180,
    )
    assert proc.returncode == 0, proc.stderr[-600:]
    assert "# .agents/scripts/lib/ API 参考" in proc.stdout
    assert "## 目录" in proc.stdout


def test_api_docs_shard_source_refs_resolve():
    """契约：lib/docs/ 各生成分片的 source 字段必须解析到真实存在的文件。

    source 相对分片自身目录解析。它曾写作 lib/api_docs.py#<slug>——按
    scripts 根解析、且锚点并不存在，而门禁只校验字段存在性，拦不住。
    """
    import re

    docs_dir = SCRIPTS_DIR / "lib" / "docs"
    checked = 0
    for shard in sorted(docs_dir.glob("*.md")):
        text = shard.read_text(encoding="utf-8")
        m = re.search(r'^source:[ \t]*"([^"]+)"', text, re.MULTILINE)
        assert m, f"{shard.name} 缺少 source 字段"
        target = (shard.parent / m.group(1)).resolve()
        assert target.exists(), f"{shard.name} 的 source 指向不存在的位置：{m.group(1)}"
        assert "#" not in m.group(1), f"{shard.name} 的 source 带锚点，无法验证可达"
        checked += 1
    assert checked >= 14, f"仅检查了 {checked} 个分片，lib/docs 结构可能已变"
