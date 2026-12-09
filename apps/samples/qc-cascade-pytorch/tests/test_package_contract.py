"""仓库红线与包契约：禁止 PEP 563 样板；核心层不得隐式依赖 torch。"""

import ast
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"


def _parse(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def test_no_future_annotations_anywhere_in_src():
    offenders = []
    for path in sorted(SRC.rglob("*.py")):
        for node in ast.walk(_parse(path)):
            if isinstance(node, ast.ImportFrom) and node.module == "__future__":
                if any(alias.name == "annotations" for alias in node.names):
                    offenders.append(f"{path.relative_to(SRC)}:{node.lineno}")
    assert not offenders, f"禁止 from __future__ import annotations：{offenders}"


def test_package_init_does_not_pull_torch():
    """__init__ 若导入 torch 或 torch 依赖子模块，无 GPU 环境将无法使用标定/指标。"""
    init = SRC / "qc_cascade" / "__init__.py"
    banned = {"torch", "torchvision", "timm", "qc_cascade.cascade",
              "qc_cascade.models", "cascade", "models"}
    found = []
    for node in ast.walk(_parse(init)):
        if isinstance(node, ast.Import):
            found += [alias.name for alias in node.names if alias.name.split(".")[0] in banned]
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned and node.level == 0:
                found.append(node.module)
            if node.level and node.module in {"cascade", "models"}:
                found.append(f".{node.module}")
    assert not found, f"__init__ 不得导入：{found}"


def test_all_exports_are_sorted_and_unique():
    from qc_cascade import __all__

    assert list(__all__) == sorted(__all__)
    assert len(set(__all__)) == len(__all__)
