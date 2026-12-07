"""CI workflow 脚本引用可达性校验（GATE-WFR）。

背景（2026-12-07）：11 域物理拆分把根层脚本迁入域目录后，`.github/workflows/` 的
引用面没有同步机制，也没有任何门禁覆盖它——`test-refs` 只扫 `tests/`、
`repo-check.py all` 不看 workflow、`check-links.py` 只看 Markdown 链接。
实测 5 个 workflow 共 22 处静态失效，其中 `ci-quality-gates.yml` 的
「Verify script syntax」是第 4 步且无 `continue-on-error`，第一条命令即失败，
导致其后 16 道质量门从未执行。

判据与 `test_script_refs` 同源：**解析结果必须真实存在**，而非「必须带域段」。
带域段只是当前约定，「目标存在」是不随约定漂移的不变式。

只判三类（其余一律不报，零误报优先）：
1. `python <file.py|.sh|.ps1>`（非 `-m` 形式）
2. `python -m py_compile <file>`
3. `python -m pytest <路径参数>`（跳过 `-` 开头的选项与 `::` 之后的节点部分）

刻意不判：
- `-m pip` / `-m sphinx` 等其它模块的参数——`.[dev]` 是包路径、`_build/html` 是
  构建产物目录，判「不存在」纯属误报（实证：personal-info-butler-pages.yml 4 处）。
- 容器内绝对路径（`/examples/x.py`）与无法静态解析的 `${{ }}` 表达式。

working-directory 优先级：step 级 > job 级 `defaults.run.working-directory`；
`${{ env.NAME }}` 从 step 级 env、再 job 级 env 解析，解析不到即跳过（不误报）。

退出码：0 通过；1 发现失效引用。
"""

# 版本校验：相对导入共享库（depth=1）
from ..python310_version_check import enforce_python310

enforce_python310()

import argparse
import json
import re
import sys
from pathlib import Path

from lib.cli import print_error, print_header, print_pass, print_summary
from lib.project import resolve_project_root

_KEY_RE = re.compile(r"^(\s*)([A-Za-z0-9_.-]+):\s*(.*)$")
_STEP_RE = re.compile(r"^(\s*)-\s+(.*)$")
_ENV_REF_RE = re.compile(r"\$\{\{\s*env\.([A-Za-z0-9_]+)\s*\}\}")
_HEREDOC_RE = re.compile(r"<<-?\s*[\"']?([A-Za-z_][A-Za-z0-9_]*)[\"']?")
_MSG_CMD_RE = re.compile(r"^\s*(?:echo|printf|cat)\b")
_QUOTED_RE = re.compile(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'")
_DIRECT_RE = re.compile(
    r"(?:^|[\s|&;(])python3?(?:\.\d+)?\s+(?!-m\b)([^\s;&|]+\.(?:py|sh|ps1))"
)
_MODULE_RE = re.compile(
    r"(?:^|[\s|&;(])python3?(?:\.\d+)?\s+-m\s+([A-Za-z0-9_.]+)((?:\s+[^\s;&|]+)*)"
)
# 只对这两个模块的参数下判：py_compile 的参数是源文件，pytest 的参数是路径。
JUDGED_MODULES = {"py_compile", "pytest"}


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip())


def _unquote(v: str) -> str:
    return v.strip().strip("\"'")


def _collect_block(lines: list[str], start: int, parent_indent: int) -> tuple[list[str], int]:
    """收集缩进深于 parent_indent 的续行（block scalar 或映射块），返回内容与下一个索引。"""
    out: list[str] = []
    j = start
    while j < len(lines):
        raw = lines[j].rstrip()
        if not raw.strip():
            out.append("")
            j += 1
            continue
        if _indent(raw) <= parent_indent:
            break
        out.append(raw)
        j += 1
    return out, j


def _parse_env_block(lines: list[str], start: int, parent_indent: int) -> tuple[dict, int]:
    """读取 `env:` 下的 KEY: value 映射。"""
    env: dict[str, str] = {}
    j = start
    while j < len(lines):
        raw = lines[j].rstrip()
        if not raw.strip() or raw.strip().startswith("#"):
            j += 1
            continue
        if _indent(raw) <= parent_indent:
            break
        m = _KEY_RE.match(raw)
        if m:
            env[m.group(2)] = _unquote(m.group(3))
        j += 1
    return env, j


def parse_workflow(text: str) -> list[dict]:
    """把 workflow YAML 解析为 [{id, defaults_wd, env, steps:[{wd, env, run}]}]。

    零依赖缩进状态机：GitHub Actions workflow 的键层级固定（jobs → job →
    defaults/env/steps → step → wd/env/run），无需完整 YAML 解析即可取到判据所需的
    四个字段。block scalar（`run: |`）内的行一律按内容处理，不会被误当键。
    """
    lines = text.splitlines()
    jobs: list[dict] = []
    in_jobs = False
    job: dict | None = None
    step: dict | None = None
    in_defaults = False
    i = 0
    while i < len(lines):
        raw = lines[i].rstrip()
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        ind = _indent(raw)

        if ind == 0:
            m = _KEY_RE.match(raw)
            in_jobs = bool(m and m.group(2) == "jobs")
            job = None
            step = None
            i += 1
            continue
        if not in_jobs:
            i += 1
            continue

        if ind == 2:
            m = _KEY_RE.match(raw)
            if m:
                job = {"id": m.group(2), "defaults_wd": None, "env": {}, "steps": []}
                jobs.append(job)
                step = None
                in_defaults = False
            i += 1
            continue
        if job is None:
            i += 1
            continue

        if ind == 4:
            m = _KEY_RE.match(raw)
            if m:
                key = m.group(2)
                if key == "defaults":
                    in_defaults = True
                    i += 1
                    continue
                if key == "env":
                    env, i = _parse_env_block(lines, i + 1, 4)
                    job["env"].update(env)
                    continue
                if key == "steps":
                    in_defaults = False
                    i += 1
                    continue
            i += 1
            continue

        if ind == 6:
            ms = _STEP_RE.match(raw)
            if ms:
                step = {"wd": None, "env": {}, "run": ""}
                job["steps"].append(step)
                in_defaults = False
                rest = ms.group(2)
                mk = _KEY_RE.match(" " * (ind + 2) + rest)
                if mk and mk.group(2) == "run":
                    val = mk.group(3).strip()
                    if val in ("|", ">", "|-", ">-"):
                        body, i = _collect_block(lines, i + 1, ind + 2)
                        step["run"] = "\n".join(body)
                        continue
                    step["run"] = val
                i += 1
                continue
            m = _KEY_RE.match(raw)
            if m and in_defaults and m.group(2) == "run":
                # defaults.run.working-directory 在下一层
                j = i + 1
                while j < len(lines):
                    l2 = lines[j].rstrip()
                    if not l2.strip() or l2.strip().startswith("#"):
                        j += 1
                        continue
                    if _indent(l2) <= 6:
                        break
                    m2 = _KEY_RE.match(l2)
                    if m2 and m2.group(2) == "working-directory":
                        job["defaults_wd"] = _unquote(m2.group(3))
                    j += 1
                i = j
                continue
            i += 1
            continue

        if ind == 8 and step is not None:
            m = _KEY_RE.match(raw)
            if m:
                key, val = m.group(2), m.group(3).strip()
                if key == "working-directory":
                    step["wd"] = _unquote(val)
                    i += 1
                    continue
                if key == "env":
                    env, i = _parse_env_block(lines, i + 1, 8)
                    step["env"].update(env)
                    continue
                if key == "run":
                    if val in ("|", ">", "|-", ">-"):
                        body, i = _collect_block(lines, i + 1, 8)
                        step["run"] = "\n".join(body)
                        continue
                    step["run"] = val
                    i += 1
                    continue
            i += 1
            continue

        i += 1
    return jobs


def _resolve_wd(
    step: dict, job: dict, repo_root: Path
) -> Path | None:
    """解析 step 的工作目录；含无法解析的表达式时返回 None（跳过，不误报）。"""
    wd = step.get("wd") or job.get("defaults_wd")
    if not wd:
        return repo_root
    if "${{" in wd:
        m = _ENV_REF_RE.fullmatch(wd.strip())
        if not m:
            return None
        name = m.group(1)
        val = step.get("env", {}).get(name) or job.get("env", {}).get(name)
        if not val or "${{" in val:
            return None
        wd = val
    if wd.startswith("/"):
        return None  # 容器内绝对路径
    return repo_root / wd


def _judge_arg(arg: str) -> str | None:
    """把命令行参数归一为待校验的仓库相对路径；不该校验的返回 None。"""
    if arg.startswith("-") or not arg:
        return None
    if "::" in arg:  # pytest 节点 id：只取文件部分
        arg = arg.split("::", 1)[0]
    if "${{" in arg or arg.startswith("/"):
        return None
    return arg


def _iter_command_lines(body: str):
    """产出真正会被执行的命令行，供引用正则匹配。

    两类必须排除，否则会把说明文字当成调用（实证误报）：
    1. **heredoc 正文**：`pbl-consistency-audit.yml` 的失败提示 step 用
       `cat <<'EOF'` 内嵌「本地复跑：python scripts/audit_consistency.py --root .」，
       按行正则会把它当成真实调用并误报。
    2. **echo/printf/cat 的引号内文本**：消息里的路径不是调用。只剥这类行的引号段，
       其它行的引号保留——`python "docs-metadata/docgen.py"` 仍须被检出。
    """
    pending: str | None = None
    for line in body.splitlines():
        s = line.strip()
        if pending is not None:
            if s == pending:
                pending = None
            continue
        if not s or s.startswith("#"):
            continue
        m = _HEREDOC_RE.search(line)
        if m:
            pending = m.group(1)
        if _MSG_CMD_RE.match(line):
            yield _QUOTED_RE.sub(" ", line)
            continue
        yield line


def _scan_workflow(wf: Path, repo_root: Path) -> list[dict]:
    try:
        text = wf.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    findings: list[dict] = []
    for job in parse_workflow(text):
        for step in job.get("steps", []):
            body = step.get("run") or ""
            if not body:
                continue
            base = _resolve_wd(step, job, repo_root)
            if base is None:
                continue
            for line in _iter_command_lines(body):
                for mm in _DIRECT_RE.finditer(line):
                    script = mm.group(1)
                    if "${{" in script or script.startswith("/"):
                        continue
                    findings.extend(_check(wf, job, base, script, repo_root))
                for mm in _MODULE_RE.finditer(line):
                    mod = mm.group(1)
                    if mod not in JUDGED_MODULES:
                        continue
                    for arg in mm.group(2).split():
                        target = _judge_arg(arg)
                        if target is None:
                            continue
                        findings.extend(_check(wf, job, base, target, repo_root))
    return findings


def _check(wf: Path, job: dict, base: Path, rel: str, repo_root: Path) -> list[dict]:
    p = base / rel
    if p.exists():
        return []
    # 帮修复者定位：同名脚本在仓库里的真实位置
    name = Path(rel).name
    hints: list[str] = []
    scripts = repo_root / ".agents" / "scripts"
    if scripts.is_dir():
        try:
            hints = sorted(
                str(x.relative_to(repo_root)).replace("\\", "/")
                for x in scripts.rglob(name)
            )[:3]
        except OSError:
            hints = []
    return [{
        "workflow": wf.name,
        "job": job.get("id"),
        "expr": rel,
        "resolved": str(p),
        "hint": hints,
    }]


def scan(repo_root: Path) -> list[dict]:
    wf_dir = repo_root / ".github" / "workflows"
    if not wf_dir.is_dir():
        return []
    findings: list[dict] = []
    for wf in sorted(list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))):
        findings.extend(_scan_workflow(wf, repo_root))
    return findings


def run(project_root: Path, args) -> int:
    repo_root = resolve_project_root(__file__)
    override = getattr(args, "path", None)
    if override:
        candidate = Path(override).resolve()
        if (candidate / ".github" / "workflows").is_dir():
            repo_root = candidate

    findings = scan(repo_root)

    if getattr(args, "json", False):
        print(json.dumps({
            "summary": {"scanned_dir": str(repo_root / ".github" / "workflows"),
                        "broken": len(findings)},
            "findings": findings,
        }, ensure_ascii=False, indent=2))
        return 0 if not findings else 1

    print_header("CI workflow 脚本引用可达性校验")
    print(f"\n扫描目录: {repo_root / '.github' / 'workflows'}")

    if not findings:
        print_pass("所有 workflow 脚本引用的解析结果均存在")
        print()
        print_summary(1, 0, 0)
        return 0

    print(f"\n发现 {len(findings)} 处失效引用（解析结果不存在）：")
    for f in findings:
        print_error(f"{f['workflow']}  job={f['job']}")
        print(f"      引用: {f['expr']}")
        print(f"      解析到: {f['resolved']}  (不存在)")
        if f["hint"]:
            print(f"      同名脚本实际位置: {', '.join(f['hint'])}")
            print("      修复:   保留 working-directory，把脚本名改成带域段的相对路径")
        else:
            print("      修复:   确认该脚本是否已删除或改名；已删除则移除该 step")
    print()
    print_summary(0, 0, len(findings))
    return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CI workflow 脚本引用可达性校验")
    parser.add_argument("--path", type=str, default=None, help="指定仓库根目录（默认自动解析）")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出")
    ns = parser.parse_args()
    sys.exit(run(Path.cwd(), ns))
