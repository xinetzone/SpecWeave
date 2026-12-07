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


def _scan_file(test_file: Path, scripts_dir: Path) -> list[dict]:
    """扫描单个测试文件，返回断裂引用列表。"""
    try:
        src = test_file.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return []

    base_vars = _collect_base_vars(test_file)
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
            findings.append({
                'file': str(test_file.relative_to(scripts_dir)).replace('\\', '/'),
                'line': lineno,
                'expr': expr.strip(),
                'resolved': str(target),
                'script': py_name,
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
    for p in sorted(tests_dir.rglob('*.py')):
        rel = str(p.relative_to(scripts_dir)).replace('\\', '/')
        if rel == SELF_TEST:
            continue
        findings.extend(_scan_file(p, scripts_dir))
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
        print(f"      修复:   在路径中补上脚本所在的域目录，"
              f"如 {scripts_dir.name}/<域>/{f['script']}")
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
