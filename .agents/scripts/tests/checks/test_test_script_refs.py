"""test_script_refs 门禁契约测试（GATE-TSR）。

验收两条：
1. 正向——当前仓库的断裂数必须等于 KNOWN_BROKEN（存量台账），新增即失败。
2. 负向——四类断裂形态必须全部检出，合法引用/注释/噪声零误报。

为什么必须双向：只测正向无法证明门禁真的在判（可能恒返回 0）；
只测负向无法证明门禁不会误报（可能把合法引用也报出来）。
"""
import sys
import tempfile
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
sys.path.insert(0, str(_SCRIPTS_DIR / "lib"))

# 必须走正常 import：门禁模块用相对导入（from ..python310_version_check），
# spec_from_file_location 裸加载会报 "attempted relative import with no known parent package"。
from lib.checks import test_script_refs as gate

# 存量断裂台账：这些是 2026-12-07 门禁建立时已存在的断裂，
# 属 submodule 内部结构变化与 docs/knowledge/scripts 目录移除，
# 不在本次门禁建立范围内。数量增加即说明引入了新断裂。
KNOWN_BROKEN = {
    ("tests/docs/test_doc_navbar_options.py", "docs.py"),
    ("tests/frontmatter/test_knowledge_frontmatter_delimiter.py", "constants.py"),
    ("tests/frontmatter/test_knowledge_frontmatter_delimiter.py", "generate_index.py"),
}


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_current_repo_has_no_new_broken_refs():
    """正向：当前仓库断裂集合必须恰好等于存量台账（新增即失败）。"""
    findings = gate.scan(_SCRIPTS_DIR)
    actual = {(f["file"], f["script"]) for f in findings}
    new = actual - KNOWN_BROKEN
    assert not new, f"引入新断裂引用: {sorted(new)}"


def test_known_broken_still_reported():
    """存量台账必须仍被检出——防止门禁退化为恒返回空。"""
    findings = gate.scan(_SCRIPTS_DIR)
    actual = {(f["file"], f["script"]) for f in findings}
    missing = KNOWN_BROKEN - actual
    assert not missing, f"门禁漏报存量断裂（可能退化为空转）: {sorted(missing)}"


def test_detects_module_level_parents_break():
    """负向1：导入期断裂（模块级 parents[N] / "x.py"）。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "a.py",
               'from pathlib import Path\n'
               'S = Path(__file__).resolve().parents[2] / "check-foo.py"\n')
        found = gate.scan(root)
        assert len(found) == 1, f"期望 1 实得 {len(found)}"
        assert found[0]["script"] == "check-foo.py"


def test_detects_lazy_parsed_break():
    """负向2：懒解析断裂（函数内才取路径，导入体检查不出）。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "b.py",
               'from pathlib import Path\n'
               'def f():\n'
               '    p = Path(__file__).parent.parent.parent / "docs-metadata" / "check-bar.py"\n')
        found = gate.scan(root)
        assert len(found) == 1, f"期望 1 实得 {len(found)}"
        assert found[0]["script"] == "check-bar.py"


def test_detects_named_variable_break():
    """负向3：具名基准变量（ROOT）断裂。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "c.py",
               'from pathlib import Path\n'
               'ROOT = Path(__file__).resolve().parents[2]\n'
               'X = ROOT / "git-repo" / "check-baz.py"\n')
        found = gate.scan(root)
        assert len(found) == 1, f"期望 1 实得 {len(found)}"
        assert found[0]["script"] == "check-baz.py"


def test_detects_derived_variable_chain_break():
    """负向4：二级派生变量链（_P → K → KS）断裂。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        # 需足够深：parents[4] 才不会越出 root
        dom = root / "a" / "b" / "c" / "scripts" / "tests" / "fake"
        _write(dom / "e.py",
               'from pathlib import Path\n'
               '_P = Path(__file__).resolve().parents[4]\n'
               'K = _P / "docs" / "knowledge"\n'
               'KS = K / "scripts"\n'
               'Z = KS / "check-quux.py"\n')
        found = gate.scan(root / "a" / "b" / "c" / "scripts")
        assert len(found) == 1, f"期望 1 实得 {len(found)}"
        assert found[0]["script"] == "check-quux.py"
        # 路径段必须累加：只记层级会错算成 <root>/check-quux.py
        assert found[0]["resolved"].endswith(
            str(Path("docs") / "knowledge" / "scripts" / "check-quux.py")
        ), f"派生变量路径段未累加: {found[0]['resolved']}"


def test_no_false_positive_on_valid_ref():
    """零误报1：解析结果真实存在的引用不得报出。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "ok.py",
               'from pathlib import Path\n'
               'SCRIPTS_DIR = Path(__file__).resolve().parents[2]\n'
               'Z = SCRIPTS_DIR / "tests" / "fake" / "ok.py"\n')
        assert gate.scan(root) == [], "合法引用被误报"


def test_no_false_positive_on_comment():
    """零误报2：注释中的路径示例不构成运行时引用。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "cmt.py",
               '# S = Path(__file__).resolve().parents[2] / "check-comment.py"\n')
        assert gate.scan(root) == [], "注释中的路径被误报"


def test_no_false_positive_on_noise_tokens():
    """零误报3：sys/str/subprocess 等非路径标识符不得被当作基准变量。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "noise.py",
               'import sys, subprocess\n'
               'from pathlib import Path\n'
               'x = str(Path("a"))\n'
               'subprocess.run([sys.executable, "x.py"])\n')
        assert gate.scan(root) == [], "噪声标识符被误报为基准变量"


def test_parent_chain_depth_mapping():
    """`.parent` 链计数 N 必须映射 parents[N-1]，不得整体偏移一层。

    偏移一层会把 scripts 错算成 .agents（实证 bug）。
    """
    f = _SCRIPTS_DIR / "tests" / "links" / "test_check_links_bold_autolink.py"
    if not f.exists():
        return
    bv = gate._collect_base_vars(f)
    # 该文件定义 SCRIPTS_DIR = Path(__file__).parent.parent.parent
    assert bv.get("SCRIPTS_DIR") == (2, ()), f"层级换算错误: {bv}"
