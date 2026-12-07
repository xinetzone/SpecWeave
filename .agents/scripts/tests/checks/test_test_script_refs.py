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

# 存量断裂台账：2026-12-07 门禁建立时登记的 3 处断裂已于同日全部修复
# （docs/knowledge/scripts → _meta/scripts；cake-cutting-rule → humanities/；
#  mystx tasks/docs.py 随上游删除 invoke 任务层而消失，用例改 skipif）。
# 台账保持为空 = 不允许任何存量豁免；防「门禁退化为恒空」由下方 4 项负向 fixture 承担。
KNOWN_BROKEN: set[tuple[str, str]] = set()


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
    """存量台账必须与实际断裂集合完全一致（双向）。

    台账为空时本项退化为「实际也必须为空」；防门禁恒返回空由 4 项负向 fixture 证明
    （它们在临时目录里构造断裂并断言必须检出）。
    """
    findings = gate.scan(_SCRIPTS_DIR)
    actual = {(f["file"], f["script"]) for f in findings}
    assert actual == KNOWN_BROKEN, (
        f"台账与实际不符：多报 {sorted(actual - KNOWN_BROKEN)}，"
        f"漏报 {sorted(KNOWN_BROKEN - actual)}"
    )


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


def test_findings_classify_in_scripts_vs_external():
    """修复提示分类：域内缺段 vs 域外目标不存在必须可区分。

    一律提示「补域目录」会对域外断裂（子模块已删模块、知识库脚本迁出）给出误导建议。
    """
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        scripts = root / "a" / "b" / "c" / "scripts"
        _write(scripts / "tests" / "fake" / "a.py",
               'from pathlib import Path\n'
               'S = Path(__file__).resolve().parents[2] / "check-in.py"\n')
        # parents[4] = root/a/b，已越出 scripts 根 → 域外
        _write(scripts / "tests" / "fake" / "b.py",
               'from pathlib import Path\n'
               'S = Path(__file__).resolve().parents[4] / "check-out.py"\n')
        found = {f["script"]: f for f in gate.scan(scripts)}
        assert found["check-in.py"]["in_scripts"] is True, "域内断裂被误判为域外"
        assert found["check-out.py"]["in_scripts"] is False, "域外断裂被误判为域内"


def test_skipif_guarded_ref_not_reported():
    """豁免：被 skipif 守卫的条件引用不报（被测对象已在上游删除、用例有意保留）。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "g.py",
               'from pathlib import Path\n'
               'import pytest\n'
               '_GONE = Path(__file__).resolve().parents[2] / "sub" / "gone.py"\n'
               '@pytest.mark.skipif(\n'
               '    not _GONE.exists(),\n'
               '    reason=("上游已删除该模块",),\n'
               ')\n'
               'def test_x():\n'
               '    pass\n')
        assert gate.scan(root) == [], "被 skipif 守卫的条件引用被误报"


def test_unguarded_ref_still_reported():
    """豁免边界：同名变量存在但无 skipif 守卫时必须照报（防豁免被滥用成后门）。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / "tests" / "fake" / "u.py",
               'from pathlib import Path\n'
               'import pytest\n'
               '_GONE = Path(__file__).resolve().parents[2] / "sub" / "gone.py"\n'
               '@pytest.mark.skipif(True, reason="与该路径无关的守卫")\n'
               'def test_x():\n'
               '    pass\n')
        found = gate.scan(root)
        assert len(found) == 1, f"无守卫的断裂被漏报: {found}"


def test_uninitialized_submodule_ref_not_reported():
    """豁免：目标落在未初始化的子模块内不报（CI 默认不拉子模块，环境缺失非断裂）。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / ".gitmodules", '[submodule "sub"]\n\tpath = sub\n\turl = x\n')
        (root / "sub").mkdir(parents=True, exist_ok=True)  # 已建目录但无 .git ⇒ 未初始化
        _write(root / "scripts" / "tests" / "fake" / "s.py",
               'from pathlib import Path\n'
               'S = Path(__file__).resolve().parents[3] / "sub" / "gone.py"\n')
        assert gate.scan(root / "scripts") == [], "未初始化子模块内的引用被误报"


def test_initialized_submodule_ref_still_reported():
    """豁免边界：子模块已初始化（有 .git）时，内部不存在的目标必须照报。"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _write(root / ".gitmodules", '[submodule "sub"]\n\tpath = sub\n\turl = x\n')
        _write(root / "sub" / ".git", "gitdir: ../.git/modules/sub\n")
        _write(root / "scripts" / "tests" / "fake" / "s.py",
               'from pathlib import Path\n'
               'S = Path(__file__).resolve().parents[3] / "sub" / "gone.py"\n')
        found = gate.scan(root / "scripts")
        assert len(found) == 1, f"已初始化子模块内的断裂被漏报: {found}"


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
