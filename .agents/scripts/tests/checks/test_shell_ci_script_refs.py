"""本地 Shell/PowerShell CI 编排脚本与模板的引用可达性契约测试。

背景（2026-12-08 全面复盘 OPT-01）：
11 域物理拆分后，GATE-TSR 覆盖了 tests/、GATE-WFR 覆盖了 .github/workflows/，
但本地主入口 ci-check.ps1 / ci-check.sh、两份 ci-check-template.* 与
check-rules-id-uniqueness.ps1 遗漏在引用面门禁之外，导致 80+ 处路径与根层级偏移。

双向验收：
1. 正向：当前仓库 5 份脚本/模板中所有静态 .agents/ 与 docs/ 路径引用全部指向真实存在目标，
   且脚本自身的父级层级推算与所在深度一致。
2. 负向：向扫描器注入旧裸脚本名（.agents/scripts/repo-check.py）与旧目录（.agents/rules），
   必须全部检出。
"""
import re
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
_REPO_ROOT = _SCRIPTS_DIR.parents[1]

_TARGETS = (
    ".agents/scripts/git-repo/ci-check.ps1",
    ".agents/scripts/git-repo/ci-check.sh",
    ".agents/standards/templates/quality-governance/ci-check-template.ps1",
    ".agents/standards/templates/quality-governance/ci-check-template.sh",
    ".agents/scripts/encoding-python/check-rules-id-uniqueness.ps1",
)

# 匹配 "$root\.agents\..." / "$ROOT/.agents/..." / "$root\docs\..." 等静态根相对引用
_ROOT_REF_RE = re.compile(
    r"""\$(?:root|ROOT)[/\\]((?:\.agents|docs)(?:[/\\][A-Za-z0-9_.-]+)+)"""
)

# 运行期按需生成的可选目录，仓库干净克隆中允许不存在
_RUNTIME_OPTIONAL = {
    ".agents/logs",
    ".agents/reports",
    ".agents/reports/sg-dashboard.html",
}


def scan_shell_refs(text: str, repo_root: Path) -> list[str]:
    """返回脚本中解析到 repo_root 下不存在的静态路径列表。"""
    broken: list[str] = []
    seen: set[str] = set()
    for match in _ROOT_REF_RE.finditer(text):
        rel = match.group(1).replace("\\", "/")
        if rel in _RUNTIME_OPTIONAL or rel in seen:
            continue
        seen.add(rel)
        if not (repo_root / rel).exists():
            broken.append(rel)
    return broken


def test_shell_ci_scripts_and_templates_have_no_broken_refs():
    """正向：5 份本地 CI 脚本与模板中的所有根相对路径引用均真实存在。"""
    failures: list[tuple[str, list[str]]] = []
    for rel_script in _TARGETS:
        script_path = _REPO_ROOT / rel_script
        assert script_path.is_file(), f"受监脚本不存在: {rel_script}"
        text = script_path.read_text(encoding="utf-8")
        broken = scan_shell_refs(text, _REPO_ROOT)
        if broken:
            failures.append((rel_script, broken))
    assert not failures, f"发现失效路径引用: {failures}"


def test_ci_check_ps1_encoding_safety_helper_exists():
    """正向：ci-check.ps1 点源加载的 encoding-safety.ps1 位于 .agents/scripts/lib/。"""
    ps1 = (_REPO_ROOT / ".agents/scripts/git-repo/ci-check.ps1").read_text(encoding="utf-8")
    assert 'Join-Path $scriptsDir "lib\\encoding-safety.ps1"' in ps1
    assert (_REPO_ROOT / ".agents/scripts/lib/encoding-safety.ps1").is_file()


def test_root_depth_matches_script_location():
    """正向：ci-check.ps1 / ci-check.sh / check-rules-id-uniqueness.ps1 向上回溯 4 层到仓库根。"""
    ps1 = (_REPO_ROOT / ".agents/scripts/git-repo/ci-check.ps1").read_text(encoding="utf-8")
    assert "$scriptsDir = Split-Path -Parent $scriptDir" in ps1
    assert "$agentsDir = Split-Path -Parent $scriptsDir" in ps1
    assert "$root = Split-Path -Parent $agentsDir" in ps1

    sh = (_REPO_ROOT / ".agents/scripts/git-repo/ci-check.sh").read_text(encoding="utf-8")
    assert 'SCRIPTS_DIR="$(dirname "$SCRIPT_DIR")"' in sh
    assert 'AGENTS_DIR="$(dirname "$SCRIPTS_DIR")"' in sh
    assert 'ROOT="$(dirname "$AGENTS_DIR")"' in sh

    rules_ps1 = (
        _REPO_ROOT / ".agents/scripts/encoding-python/check-rules-id-uniqueness.ps1"
    ).read_text(encoding="utf-8")
    assert rules_ps1.count("Split-Path") >= 4


def test_detects_stale_bare_script_and_rules_refs(tmp_path: Path):
    """负向：注入 11 域拆分前裸脚本路径与旧 rules 目录路径必须全部检出。"""
    (tmp_path / ".agents/scripts/git-repo").mkdir(parents=True)
    (tmp_path / ".agents/scripts/git-repo/repo-check.py").write_text("", encoding="utf-8")
    (tmp_path / ".agents/standards/rules").mkdir(parents=True)

    sample = (
        'python "$root\\.agents\\scripts\\repo-check.py" all\n'
        'python3 "$ROOT/.agents/scripts/retro-methodology/check-raci-compliance.py" '
        '--path "$ROOT/.agents/rules"\n'
        'python3 "$ROOT/.agents/scripts/git-repo/repo-check.py" all\n'
    )
    broken = scan_shell_refs(sample, tmp_path)
    assert ".agents/scripts/repo-check.py" in broken
    assert ".agents/rules" in broken
    assert ".agents/scripts/git-repo/repo-check.py" not in broken
