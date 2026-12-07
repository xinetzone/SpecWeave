"""测试脚本引用可达性校验（GATE-TSR）。

背景（2026-12-07）：11 域物理拆分把脚本从 `.agents/scripts` 根层迁入域目录后，
部分测试仍按「scripts 根 + 文件名」定位脚本，形成静默失效的断裂引用。
本门禁静态解析 `tests/` 下所有脚本路径拼接表达式，断言**解析结果真实存在**。

为什么判据是「解析结果存在」而非「必须带域段」：
- 带域段只是当前约定，未来可能变化；「目标存在」是不随约定漂移的不变式。
- 判域段会误报：域外路径（`projects/awesome-okf-xs/doc/conf.py`）、
  根层残留脚本（`constants.py` / `sitecustomize.py`）、跨域重名脚本
  （`cli.py` / `models.py` 在 3 个域并存）都是合法引用。
- 判命名同样会误报：生成物与外部项目脚本（`test.py` / `conf.py`）本就不在 scripts 下。

为什么用静态解析而非导入执行：
断裂分两类，症状不同——① 导入期断裂（模块级 `SCRIPT = parents[2]/"x.py"`）
让整个测试文件无法 collect；② 懒解析断裂（函数内 importlib/subprocess 才取路径）
**导入体检完全通过，只有执行时才炸**。且断裂会被环境缺依赖掩盖
（`openpyxl` 缺失会挡住 `test_analyze_xlsx_test_report.py` 的路径断裂）。
静态解析同时覆盖两类，且不受环境依赖影响。

扫描范围：`tests/**/*.py`。解析不到的表达式一律不报（零漏报优先于零误报，
但只对「能确定解析结果」的表达式下判）。

豁免两类，均须有明确判据而非白名单：
1. 被 ``pytest.mark.skipif`` 守卫的条件引用（被测对象已在上游删除、用例有意保留）。
   判据是「断裂表达式赋给的变量名出现在本文件某个 skipif 守卫里，且该守卫提到
   ``exists``」，见 `_is_guarded`。
2. 目标落在**未初始化的子模块**内。CI 的 ``actions/checkout`` 默认不拉子模块，
   目标必然不存在，但这是环境缺失而非引用断裂；报出来会让门禁在 CI 被整体忽略。
   判据见 `_uninitialized_submodules` / `_under_uninitialized_submodule`。

退出码：0 通过；1 发现断裂引用。
"""

# 版本校验：相对导入共享库（depth=1）
from ..python310_version_check import enforce_python310

enforce_python310()

import json
import re
import sys
from pathlib import Path

from lib.cli import print_error, print_header, print_pass, print_summary
from lib.project import resolve_project_root

# ── 路径拼接表达式识别 ────────────────────────────────────────
# 只匹配「基准目录 / ... / "xxx.py"」形态；裸字符串（argv、生成物名）不匹配。
# 基准目录形态：parents[N] / parent.parent[.parent] / 具名目录变量
# 具名变量用通用标识符捕获而非名字白名单：白名单会漏掉 `KS`、`K`、`SCRIPT` 这类
# 任意命名（实证漏报）。捕获后交给 _collect_base_vars 从文件自身解析定义，
# 解析不到则跳过（零误报）。
# 必须带词边界：否则 `KNOWLEDGE_SCRIPTS_DIR` 会被其中 `_SCRIPTS_DIR` 子串误匹配。
_BASE = (
    r'(?:'
    r'Path\(__file__\)\.resolve\(\)\.parents\[\d+\]'
    r'|Path\(__file__\)\.resolve\(\)\.parent(?:\.parent)*'
    r'|Path\(__file__\)\.parent(?:\.parent)*'
    r'|\b[A-Za-z_][A-Za-z0-9_]*\b'
    r')'
)
# 路径段序列：零或多个中间段 + 末段 .py 文件名
# 注意必须是 * 而非 +：单段形态 `parents[2] / "check-foo.py"` 没有中间段，
# 用 + 会导致基准目录 + 单个 .py 段的引用整类漏报（负向自证暴露过）。
_SEGMENTS = r'(?:\s*/\s*"[^"]+")*'
_PY_FILE = r'\s*/\s*"([A-Za-z0-9_.-]+\.py)"'
REF_RE = re.compile(_BASE + _SEGMENTS + _PY_FILE)
_SKIPIF_RE = re.compile(r'skipif\s*\(')

# 基准变量 → 相对 tests 文件的层级（用于静态还原绝对路径）
# 值为「从 tests/<域>/<file>.py 向上回溯的层数」，None 表示无法静态还原
_BASE_DEPTH = {
    'parents[2]': 2,
    'parents[1]': 1,
    'parents[3]': 3,
    'parent.parent.parent': 3,
    'parent.parent': 2,
    'parent': 1,
}


def _collect_base_vars(test_file: Path) -> dict[str, tuple[int, tuple[str, ...]]]:
    """从测试文件自身解析具名基准变量 → (向上回溯层数, 追加路径段)。

    例如：
    - `ROOT = Path(__file__).resolve().parents[2]` → {'ROOT': (2, ())}
    - `KNOWLEDGE_DIR = _PROJECT_ROOT / "docs" / "knowledge"`（_PROJECT_ROOT 为 parents[4]）
      → {'KNOWLEDGE_DIR': (4, ('docs', 'knowledge'))}

    为什么必须记录路径段而非仅层级：二级派生会追加路径段
    （`KNOWLEDGE_SCRIPTS_DIR = KNOWLEDGE_DIR / "scripts"`），只记层级会把它
    错算成仓库根下的裸目录（实证误报）。

    为什么必须解析而非假定：`ROOT` 在不同文件里既可能是 scripts 根
    （parents[2]）也可能是仓库根（parents[4]），硬编码假定必然误报或漏报。
    """
    try:
        src = test_file.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return {}

    out: dict[str, tuple[int, tuple[str, ...]]] = {}
    # 层级换算：`.parent` 链计数 N 对应 parents[N-1]（Path(__file__).parent 即
    # parents[0]）；而 `.parents[N]` 表达式直接对应 parents[N]。两者不可混用，
    # 混用会整体偏移一层（实证：把 scripts 错算成 .agents）。
    # 形态1: NAME = Path(__file__).resolve().parents[N]  —— 必须先于形态3匹配，
    # 否则 `parents[2]` 会被 `resolve().parent` 形态误吃
    for m in re.finditer(
        r'^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*Path\(__file__\)\.resolve\(\)\.parents\[(\d+)\]',
        src, re.MULTILINE,
    ):
        out[m.group(1)] = (int(m.group(2)), ())
    # 形态2: NAME = Path(__file__).parent(.parent)*（可带 .resolve()）
    for m in re.finditer(
        r'^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*Path\(__file__\)(?:\.resolve\(\))?((?:\.parent)+)\s*$',
        src, re.MULTILINE,
    ):
        out.setdefault(m.group(1), (m.group(2).count('.parent') - 1, ()))
    # 形态3: NAME = Path(__file__).resolve().parent（单层）
    for m in re.finditer(
        r'^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*Path\(__file__\)\.resolve\(\)\.parent\s*$',
        src, re.MULTILINE,
    ):
        out.setdefault(m.group(1), (0, ()))

    # 形态4: NAME = <已知基准变量> / "段" / ...  —— 二级派生，逐轮收敛并累加路径段
    for _ in range(6):
        progressed = False
        for m in re.finditer(
            r'^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([A-Za-z_][A-Za-z0-9_]*)'
            r'((?:\s*/\s*"[^"]+")+)\s*$',
            src, re.MULTILINE,
        ):
            name, base_name, segs_raw = m.group(1), m.group(2), m.group(3)
            if name in out or base_name not in out:
                continue
            depth, base_segs = out[base_name]
            segs = tuple(re.findall(r'"([^"]+)"', segs_raw))
            out[name] = (depth, base_segs + segs)
            progressed = True
        if not progressed:
            break
    return out


def _resolve_base(
    test_file: Path,
    expr: str,
    scripts_dir: Path,
    base_vars: dict[str, tuple[int, tuple[str, ...]]],
) -> Path | None:
    """把基准表达式静态还原为绝对目录；无法确定时返回 None（跳过，不误报）。"""
    if 'parents[' in expr:
        m = re.search(r'parents\[(\d+)\]', expr)
        if not m:
            return None
        return test_file.parents[int(m.group(1))]
    if 'resolve().parent' in expr or 'Path(__file__).parent' in expr:
        # `.parent` 链计数 N 对应 parents[N-1]（与 _collect_base_vars 同一换算）
        depth = expr.count('.parent') - 1
        if depth < 0:
            return None
        return test_file.parents[depth]
    # 具名变量：一律从文件自身定义解析，不做名字假定。
    # 不能对 SCRIPTS_DIR 走捷径——KNOWLEDGE_SCRIPTS_DIR 这类派生变量名字里
    # 也含 SCRIPTS_DIR，走捷径会把它错归到 scripts 根（实证误报）。
    m = re.match(r'\s*([A-Za-z_][A-Za-z0-9_]*)', expr)
    if not m:
        return None
    name = m.group(1)
    if name not in base_vars:
        return None
    depth, extra_segs = base_vars[name]
    base = test_file.parents[depth]
    for seg in extra_segs:
        base = base / seg
    return base


def _collect_skipif_guards(src: str) -> list[str]:
    """提取本文件内全部 ``pytest.mark.skipif(...)`` 守卫的参数文本。

    用括号深度配平而非正则截断：守卫常跨多行且内含嵌套括号
    （``reason=("..." )``），非配平截断会漏掉后半段。
    """
    guards: list[str] = []
    for m in _SKIPIF_RE.finditer(src):
        start = m.end() - 1  # 指向 '('
        depth = 0
        for j in range(start, len(src)):
            ch = src[j]
            if ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1
                if depth == 0:
                    guards.append(src[start + 1:j])
                    break
    return guards


def _is_guarded(line: str, guards: list[str]) -> bool:
    """判断本行的断裂引用是否被 skipif 守卫（即「有意保留的条件引用」）。

    判据：断裂表达式被赋给具名变量，且本文件存在某个 skipif 守卫同时提到该变量
    与 ``exists``。只认变量名而非表达式本身——守卫写的是 ``not _MYSTX_DOCS.exists()``，
    与赋值右边的长路径拼接无字面重合。

    局限（有意接受）：不校验「守卫是否真的挂在用到该变量的用例上」。文件级存在守卫
    即视为有意，避免为证明调用图而把门禁变成半个解释器。
    """
    if not guards:
        return False
    m = re.match(r'\s*([A-Za-z_][A-Za-z0-9_]*)\s*=', line)
    if not m:
        return False
    name = re.escape(m.group(1))
    return any(
        re.search(rf'\b{name}\b', g) and 'exists' in g
        for g in guards
    )


def _find_repo_root(start: Path) -> Path | None:
    """向上找仓库根（含 .gitmodules 或 .git 的最近目录）。"""
    for p in (start, *start.parents):
        if (p / '.gitmodules').exists() or (p / '.git').exists():
            return p
    return None


def _uninitialized_submodules(repo_root: Path | None) -> list[Path]:
    """返回当前**未初始化**的子模块挂载点。

    已初始化的子模块在挂载点下有 `.git`（文件或目录）；没有即未拉取。
    只读根仓 `.gitmodules`：嵌套子模块（`xuanspace/libs/mystx`）声明在子模块自己的
    `.gitmodules` 里，根仓读不到——这是已知局限，靠「根仓子模块已初始化时其内部视为
    可信」来兜。
    """
    if repo_root is None:
        return []
    gm = repo_root / '.gitmodules'
    if not gm.exists():
        return []
    try:
        raw = gm.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return []
    roots: list[Path] = []
    for m in re.finditer(r'^\s*path\s*=\s*(.+?)\s*$', raw, re.MULTILINE):
        p = repo_root / m.group(1).replace('\\', '/')
        if not (p / '.git').exists():
            roots.append(p)
    return roots


def _under_uninitialized_submodule(target: Path, roots: list[Path]) -> bool:
    """目标是否落在未初始化的子模块内（环境缺失，而非引用断裂）。"""
    for r in roots:
        try:
            target.relative_to(r)
            return True
        except ValueError:
            continue
    return False


def _scan_file(test_file: Path, scripts_dir: Path, uninit_subs: list[Path] | None = None) -> list[dict]:
    """扫描单个测试文件，返回断裂引用列表。"""
    try:
        src = test_file.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return []

    base_vars = _collect_base_vars(test_file)
    guards = _collect_skipif_guards(src)
    uninit_subs = uninit_subs or []
    findings = []
    for lineno, line in enumerate(src.splitlines(), 1):
        # 跳过注释行：注释里的路径示例不构成运行时引用
        stripped = line.strip()
        if stripped.startswith('#'):
            continue
        for m in REF_RE.finditer(line):
            expr = m.group(0)
            py_name = m.group(1)
            base = _resolve_base(test_file, expr, scripts_dir, base_vars)
            if base is None:
                continue
            # 取出表达式中全部路径段（末段是 .py 文件名）
            segs = re.findall(r'"([^"]+)"', expr)
            if not segs or segs[-1] != py_name:
                continue
            target = base
            for seg in segs:
                target = target / seg
            if target.exists():
                continue
            # 子模块未拉取（CI 的 actions/checkout 默认不初始化子模块）时目标必然不存在，
            # 这是环境缺失而非引用断裂，报出来会让门禁在 CI 被整体忽略。
            if _under_uninitialized_submodule(target, uninit_subs):
                continue
            # 被 skipif 守卫的条件引用不报：被测对象可能已在上游删除，用例有意保留，
            # 待上游恢复后自动启用。守卫判据见 _is_guarded。
            if _is_guarded(line, guards):
                continue
            # 区分「scripts 域内缺段」与「域外目标不存在」：两者的修复动作完全不同，
            # 一律提示「补域目录」会对域外断裂（子模块已删除上游模块、知识库脚本迁出）
            # 给出误导性建议（实证：3 处存量断裂全部被错判为缺域段）。
            try:
                target.relative_to(scripts_dir)
                in_scripts = True
            except ValueError:
                in_scripts = False
            findings.append({
                'file': str(test_file.relative_to(scripts_dir)).replace('\\', '/'),
                'line': lineno,
                'expr': expr.strip(),
                'resolved': str(target),
                'script': py_name,
                'in_scripts': in_scripts,
            })
    return findings


# 扫描范围排除本门禁自身的契约测试：其负向 fixture 是**故意构造的断裂**
# （写在字符串里供 scan() 消费），扫进去会自指误报。
SELF_TEST = 'tests/checks/test_test_script_refs.py'


def scan(scripts_dir: Path) -> list[dict]:
    """扫描 tests/ 下全部测试文件，返回断裂引用列表。"""
    tests_dir = scripts_dir / 'tests'
    if not tests_dir.is_dir():
        return []
    findings = []
    uninit_subs = _uninitialized_submodules(_find_repo_root(scripts_dir))
    for p in sorted(tests_dir.rglob('*.py')):
        rel = str(p.relative_to(scripts_dir)).replace('\\', '/')
        if rel == SELF_TEST:
            continue
        findings.extend(_scan_file(p, scripts_dir, uninit_subs))
    return findings


def run(project_root: Path, args) -> int:
    scripts_dir = resolve_project_root(__file__) / '.agents' / 'scripts'
    override = getattr(args, 'path', None)
    if override:
        candidate = Path(override).resolve()
        if (candidate / 'tests').is_dir():
            scripts_dir = candidate

    findings = scan(scripts_dir)

    if getattr(args, 'json', False):
        print(json.dumps({
            'summary': {
                'scanned_dir': str(scripts_dir / 'tests'),
                'broken': len(findings),
            },
            'findings': findings,
        }, ensure_ascii=False, indent=2))
        return 0 if not findings else 1

    print_header('测试脚本引用可达性校验')
    print(f"\n扫描目录: {scripts_dir / 'tests'}")

    if not findings:
        print_pass('所有脚本路径拼接表达式的解析结果均存在')
        print()
        print_summary(1, 0, 0)
        return 0

    print(f"\n发现 {len(findings)} 处断裂引用（解析结果不存在）：")
    for f in findings:
        print_error(f"{f['file']}:{f['line']}")
        print(f"      表达式: {f['expr']}")
        print(f"      解析到: {f['resolved']}  (不存在)")
        if f.get('in_scripts'):
            print(f"      修复:   目标在 scripts 域内但路径缺段，"
                  f"补上脚本所在的域目录，如 {scripts_dir.name}/<域>/{f['script']}")
        else:
            print("      修复:   目标不在 .agents/scripts 下（子模块或仓库其他目录）。"
                  "先确认被测对象是否已在上游删除或迁移：\n"
                  "              - 已迁移 → 改测试里的路径段；\n"
                  "              - 已删除 → 给用例加 skipif 或连同 fixture 一并移除；\n"
                  "              - 暂不处理 → 登记进 tests/checks/test_test_script_refs.py "
                  "的 KNOWN_BROKEN 存量台账。")
    print()
    print_summary(0, 0, len(findings))
    return 1


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='测试脚本引用可达性校验')
    parser.add_argument('--path', type=str, default=None, help='指定 scripts 目录（默认自动解析）')
    parser.add_argument('--json', action='store_true', help='以 JSON 格式输出')
    ns = parser.parse_args()
    sys.exit(run(Path.cwd(), ns))
