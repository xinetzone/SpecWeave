"""lib/ 顶层导入契约测试。

守护 thin-entry-shim 重组范式：无论实现迁入哪个子包，`lib` 顶层的模块路径
与公开符号必须保持不变，否则外部 241 处 sys.path 注入点与全部 import 失效。

本测试在重组前后都必须通过——它是「重组是否等价」的可机械判据。
"""

import importlib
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
