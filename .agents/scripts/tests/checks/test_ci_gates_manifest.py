"""声明式门禁清单 (.agents/config/ci-gates.toml) 与执行器/CI 双向对账契约测试（OPT-05）。

验证：
1. 清单结构合法、所有 script 路径均真实存在；
2. 清单 `profile=ci` 门禁集合与 `.github/workflows/ci-quality-gates.yml` 的常驻 Python 门禁
   双向对齐（清单声明的 ci 脚本均在 workflow 出现，workflow 除日志可选步外的门禁脚本均入清单）；
3. ci-runner.py 的 --list / --dry-run / --only / 未知 id 与缺失脚本拦截工作正常。
"""
import importlib.util
import re
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
_REPO_ROOT = _SCRIPTS_DIR.parents[1]
_MANIFEST_PATH = _REPO_ROOT / ".agents" / "config" / "ci-gates.toml"
_WORKFLOW_PATH = _REPO_ROOT / ".github" / "workflows" / "ci-quality-gates.yml"

# CI 干净克隆中无 .agents/logs/*.log 而条件跳过的 2 个会话日志脚本
_LOG_OPTIONAL_SCRIPTS = {
    ".agents/scripts/retro-methodology/check-stage-guardrails.py",
    ".agents/scripts/retro-methodology/generate-sg-dashboard.py",
}


def _load_runner():
    runner_path = _SCRIPTS_DIR / "git-repo" / "ci-runner.py"
    spec = importlib.util.spec_from_file_location("ci_runner_mod", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_manifest_all_scripts_exist_and_ids_unique():
    runner = _load_runner()
    gates = runner.load_manifest(_MANIFEST_PATH)
    assert len(gates) >= 20
    missing = runner.validate_gate_scripts(gates, _REPO_ROOT)
    assert not missing, f"清单存在缺失脚本: {missing}"


def test_manifest_ci_profile_matches_github_workflow_scripts():
    """双向对账：ci-gates.toml(ci) 与 ci-quality-gates.yml 常驻门禁脚本集一致。"""
    runner = _load_runner()
    ci_gates = runner.select_gates(runner.load_manifest(_MANIFEST_PATH), profile="ci")
    manifest_scripts = {g["script"] for g in ci_gates}

    wf_text = _WORKFLOW_PATH.read_text(encoding="utf-8")
    wf_scripts = set(
        re.findall(r"python\s+(\.agents/scripts/[A-Za-z0-9_./-]+\.py)\b", wf_text)
    ) - _LOG_OPTIONAL_SCRIPTS

    only_in_manifest = manifest_scripts - wf_scripts
    only_in_workflow = wf_scripts - manifest_scripts
    assert not only_in_manifest, f"清单声明为 ci 但 workflow 未调用: {sorted(only_in_manifest)}"
    assert not only_in_workflow, f"workflow 调用但清单未登记: {sorted(only_in_workflow)}"


def test_ci_runner_cli_dry_run_and_negative_guards(tmp_path: Path, capsys):
    runner = _load_runner()
    rc_list = runner.main(["--list", "--profile", "ci"])
    assert rc_list == 0
    assert "spec-consistency" in capsys.readouterr().out

    rc_dry = runner.main(["--only", "spec-consistency,powershell-pipe-safety", "--dry-run"])
    assert rc_dry == 0
    out = capsys.readouterr().out
    assert "spec-consistency" in out
    assert "powershell-pipe-safety" in out

    # 负向：未知 id 必须返回 1
    assert runner.main(["--only", "nonexistent-gate-id"]) == 1

    # 负向：清单引用不存在脚本必须被拦下
    bad_manifest = tmp_path / "bad-gates.toml"
    bad_manifest.write_text(
        'version = 1\n'
        '[[gates]]\n'
        'id = "ghost"\n'
        'name = "Ghost Gate"\n'
        'script = ".agents/scripts/git-repo/no-such-script.py"\n'
        'args = []\n'
        'profiles = ["ci"]\n'
        'blocking = true\n',
        encoding="utf-8",
    )
    assert runner.main(["--manifest", str(bad_manifest), "--profile", "ci", "--dry-run"]) == 1
    assert "不存在的脚本" in capsys.readouterr().out

    # 负向：profile 无匹配门禁时不得返回假绿 0
    assert runner.main(["--manifest", str(bad_manifest), "--profile", "local", "--dry-run"]) == 1
    assert "未匹配到任何门禁项" in capsys.readouterr().out
