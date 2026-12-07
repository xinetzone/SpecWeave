"""workflow_refs 门禁契约测试（GATE-WFR）。

验收三条，缺一不可：
1. 正向——当前仓库零失效（新增失效引用即失败）。
2. 负向——三类被判形态（裸脚本 / `-m py_compile` / `-m pytest` 路径）必须全部检出。
3. 零误报——heredoc 说明文字、echo 消息、pip/sphinx 参数、容器内绝对路径、
   无法解析的表达式，一律不得报出。

为什么必须双向：只测正向无法证明门禁真的在判（可能恒返回 0）；只测负向无法证明
门禁不会误报。误报比漏报更致命——`filename` 门禁曾因扫工作树误报 42447 条，
门禁一旦误报就会被整体忽略，等于没有门禁。
"""
import sys
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
sys.path.insert(0, str(_SCRIPTS_DIR / "lib"))

from lib.checks import workflow_refs as gate

_REPO_ROOT = _SCRIPTS_DIR.parents[1]


def _repo(tmp_path: Path, wf_text: str, files: tuple[str, ...] = ()) -> Path:
    """搭一个最小仓库：.github/workflows/t.yml + 若干已存在文件。"""
    wf_dir = tmp_path / ".github" / "workflows"
    wf_dir.mkdir(parents=True, exist_ok=True)
    (wf_dir / "t.yml").write_text(wf_text, encoding="utf-8")
    for rel in files:
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("x", encoding="utf-8")
    return tmp_path


def _wf(body: str, step_wd: str | None = None, job_defaults_wd: str | None = None,
        job_env: str = "") -> str:
    lines = ["name: t", "on: [push]", "jobs:", "  j:", "    runs-on: ubuntu-latest"]
    if job_defaults_wd:
        lines += ["    defaults:", "      run:",
                  f"        working-directory: {job_defaults_wd}"]
    if job_env:
        lines += ["    env:"] + [f"      {ln}" for ln in job_env.splitlines()]
    lines += ["    steps:", "      - name: s"]
    if step_wd:
        lines.append(f"        working-directory: {step_wd}")
    lines += ["        run: |"] + [f"          {ln}" for ln in body.splitlines()]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# 1. 正向
# ---------------------------------------------------------------------------

def test_current_repo_has_no_broken_workflow_refs():
    """当前仓库必须零失效——新增失效引用即失败。"""
    findings = gate.scan(_REPO_ROOT)
    assert not findings, "workflow 存在失效引用: " + str(
        [(f["workflow"], f["job"], f["expr"]) for f in findings]
    )


# ---------------------------------------------------------------------------
# 2. 负向：三类被判形态必须检出
# ---------------------------------------------------------------------------

def test_detects_bare_script_after_domain_split(tmp_path):
    """负向1：11 域拆分后 wd + 裸脚本名（脚本已迁入域目录）。"""
    root = _repo(
        tmp_path,
        _wf("python docgen.py stats", step_wd=".agents/scripts"),
        files=(".agents/scripts/docs-metadata/docgen.py",),
    )
    found = gate.scan(root)
    assert len(found) == 1, f"期望 1 实得 {len(found)}: {found}"
    assert found[0]["expr"] == "docgen.py"
    assert any("docs-metadata/docgen.py" in h for h in found[0]["hint"]), \
        f"hint 未指向真实位置: {found[0]['hint']}"


def test_detects_py_compile_missing_target(tmp_path):
    """负向2：`python -m py_compile <不存在的文件>`。"""
    root = _repo(tmp_path, _wf("python -m py_compile gone.py", step_wd="scripts"))
    found = gate.scan(root)
    assert len(found) == 1, f"期望 1 实得 {len(found)}: {found}"
    assert found[0]["expr"] == "gone.py"


def test_detects_pytest_missing_path(tmp_path):
    """负向3：`python -m pytest <不存在的目录>`。"""
    root = _repo(tmp_path, _wf("python -m pytest tests/ -v --tb=short --cov=.",
                               step_wd="scripts"))
    found = gate.scan(root)
    assert len(found) == 1, f"期望 1 实得 {len(found)}: {found}"
    assert found[0]["expr"] == "tests/"


def test_pytest_node_id_resolves_to_file(tmp_path):
    """pytest 节点 id（`a.py::test_x`）只判文件部分，文件存在即放行。"""
    root = _repo(tmp_path, _wf("python -m pytest tests/a.py::test_x",
                               step_wd="scripts"),
                 files=("scripts/tests/a.py",))
    assert gate.scan(root) == [], "存在的节点 id 被误报"


# ---------------------------------------------------------------------------
# 3. 零误报
# ---------------------------------------------------------------------------

def test_no_false_positive_on_valid_ref(tmp_path):
    """零误报1：解析结果真实存在的引用不得报出。"""
    root = _repo(tmp_path, _wf("python docs-metadata/docgen.py stats",
                               step_wd=".agents/scripts"),
                 files=(".agents/scripts/docs-metadata/docgen.py",))
    assert gate.scan(root) == [], "合法引用被误报"


def test_no_false_positive_on_heredoc_message(tmp_path):
    """零误报2：heredoc 正文里的「本地复跑」说明不是调用。

    实证来源：pbl-consistency-audit.yml 的失败提示 step。
    """
    body = (
        "cat <<'EOF'\n"
        "修复方法：\n"
        "  本地复跑：python scripts/audit_consistency.py --root .\n"
        "EOF"
    )
    root = _repo(tmp_path, _wf(body))
    assert gate.scan(root) == [], "heredoc 内的说明文字被误报为调用"


def test_no_false_positive_on_echo_message(tmp_path):
    """零误报3：echo 引号内的路径是消息文本，不是调用。"""
    root = _repo(tmp_path, _wf('echo "请运行 python gone.py --fix"'))
    assert gate.scan(root) == [], "echo 消息中的路径被误报"


def test_echo_followed_by_real_call_still_detected(tmp_path):
    """echo 的引号剥离不得连累同一行后续的真实调用。"""
    root = _repo(tmp_path, _wf('echo "start" && python gone.py'))
    found = gate.scan(root)
    assert len(found) == 1, f"同行真实调用被漏报: {found}"


def test_no_false_positive_on_pip_and_sphinx_args(tmp_path):
    """零误报4：`-m pip` / `-m sphinx` 的参数不是仓库路径。

    实证来源：personal-info-butler-pages.yml 的 `.[dev]`、`_build/html`。
    """
    body = (
        'python -m pip install ".[dev]"\n'
        "python -m pip install -r requirements.txt\n"
        "python -m sphinx -b html . _build/html"
    )
    root = _repo(tmp_path, _wf(body))
    assert gate.scan(root) == [], "pip/sphinx 参数被误报"


def test_no_false_positive_on_container_absolute_path(tmp_path):
    """零误报5：容器内挂载的绝对路径不判（实证：devcontainer-variants.yml）。"""
    root = _repo(tmp_path, _wf("docker run --rm -v \"$(pwd)/examples:/examples:ro\" "
                               "img python /examples/free_threading_demo.py"))
    assert gate.scan(root) == [], "容器内绝对路径被误报"


def test_unresolvable_expression_is_skipped(tmp_path):
    """零误报6：无法静态解析的表达式跳过，不猜（猜错就是误报）。"""
    root = _repo(tmp_path, _wf("python ${{ env.SCRIPT_PATH }}",
                               step_wd="${{ matrix.dir }}"))
    assert gate.scan(root) == [], "无法解析的表达式被误报"


# ---------------------------------------------------------------------------
# 4. working-directory 解析
# ---------------------------------------------------------------------------

def test_job_defaults_working_directory_honored(tmp_path):
    """job 级 `defaults.run.working-directory` 必须生效（实证：personal-info-butler）。"""
    root = _repo(
        tmp_path,
        _wf("python -m pytest tests", job_defaults_wd="apps/x"),
        files=("apps/x/tests/__init__.py",),
    )
    assert gate.scan(root) == [], "job 级 defaults.working-directory 未生效"


def test_env_working_directory_resolved(tmp_path):
    """`${{ env.NAME }}` 必须从 job 级 env 解析（实证：pbl-consistency-audit）。"""
    root = _repo(
        tmp_path,
        _wf("python scripts/audit.py", step_wd="${{ env.PBL_ROOT }}",
            job_env="PBL_ROOT: .trae/specs/pbl"),
        files=(".trae/specs/pbl/scripts/audit.py",),
    )
    assert gate.scan(root) == [], "${{ env.X }} 未从 job env 解析"


def test_step_wd_overrides_job_defaults(tmp_path):
    """step 级 working-directory 优先于 job 级 defaults。"""
    root = _repo(
        tmp_path,
        _wf("python a.py", step_wd="real", job_defaults_wd="wrong"),
        files=("real/a.py",),
    )
    assert gate.scan(root) == [], "step 级 wd 未覆盖 job 级 defaults"
