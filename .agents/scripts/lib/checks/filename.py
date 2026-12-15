"""文件名命名规范检查（来自 check-filename-convention.py）。

两层机制不可互相替代：
- **白名单**（`ALLOWED_EXTENSIONS` 等）是「什么算合法文件名」的价值判断。
- **存量基线**（`data/filename-baseline.json`）是「已存在且暂不处理的存量」台账，
  新增同类文件仍会被拦。基线条目必须仍是被检出的违规（由契约测试双向锁定），
  否则基线会静默腐化成放行清单。
"""


# 版本校验：相对导入共享库（depth=1）
from ..python310_version_check import enforce_python310

enforce_python310()

import json
import re
import subprocess
import sys
from pathlib import Path

from constants import EXCLUDED_DIRS as BASE_EXCLUDED
from lib.project import is_non_worktree_path

RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
    "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
}
ALLOWED_EXTENSIONS = {
    ".md", ".py", ".js", ".ts", ".jsx", ".tsx", ".go", ".java",
    ".yaml", ".yml", ".json", ".toml", ".xml", ".html", ".css",
    ".sh", ".bat", ".ps1", ".gitignore", ".gitattributes",
    ".sql",
    ".txt", ".csv", ".pdf", ".docx", ".png", ".jpg", ".jpeg", ".gif", ".svg",
    # 白名单含 ".onnx" 的理由：graph-shot-to-onnx 技能以 .onnx 模型作为
    # 保真度阶梯的基线夹具（如 unknown-cnn-l1.ch8.onnx，二进制图结构样本），
    # 校验回归依赖该固定文件名；ONNX 为公开模型交换格式，非可执行/密钥形态，
    # 与 .pdf/.docx 同属可入库二进制资产。
    ".onnx",
    ".tag", ".example", ".template",
    ".ini", ".conf", ".cfg", ".log", ".lock", ".env", ".env.example",
    ".ttf", ".pth",
    # 白名单含 ".typed" 的理由：py.typed 是 PEP 561 规定的包类型标记文件，
    # 文件名被标准强制固定（空标记文件，置于包根声明内联类型），无法改名；
    # 该后缀不对应任何可执行/密钥形态，放行无安全损失。
    # 白名单含 ".sha256" 的理由：MANIFEST.sha256 等校验和清单是纯文本指纹
    # 资产（每行「哈希 文件名」），构建产物完整性核验依赖该约定名；哈希公开
    # 非秘密，与 .lock/.txt 同属可入库文本。
    ".typed", ".sha256",
    # ── 以下为 2026-12-07 补齐：原先放行 .py/.js/.ts/.go/.java/.sh/.ps1/.sql/.xml/
    # .html/.css，却拦截同性质的纯文本源码与声明式资产，属白名单过窄而非仓库违规
    # （实测 211 条已跟踪文件被误判）。逐项理由：
    # - .xsd：OOXML 架构定义，docx/pptx/xlsx/solo-design 等技能以它作格式参考，
    #   与已放行的 .xml 同属纯文本声明式资产（117 条）。
    # - .mjs/.cjs：ESM/CJS 模块，与已放行的 .js 同性质（47 条）。
    # - .wxml/.wxss：微信小程序页面与样式，与已放行的 .html/.css 同性质（15 条）。
    # - .hpp/.cc/.c/.cpp：C/C++ 源码（14 条）。
    # - .pyi：PEP 561 类型存根，与已放行的 .py 同性质（4 条）。
    # - .swift：Swift 源码（3 条）。
    # - .psm1：PowerShell 模块，与已放行的 .ps1 同性质（3 条）。
    # - .cmake：CMake 构建脚本（2 条）。
    # - .cmd：Windows 批处理，与已放行的 .bat 同性质（2 条）。
    # - .skeleton：脚手架模板占位文件（3 条）。
    # - .ipynb：Jupyter 笔记本，JSON 文本（1 条）。
    ".xsd", ".mjs", ".cjs", ".wxml", ".wxss",
    ".hpp", ".cc", ".c", ".cpp", ".pyi", ".swift",
    ".psm1", ".cmake", ".cmd", ".skeleton", ".ipynb",
    # 媒体：与已放行的 .png/.jpg/.pdf/.docx 同属可入库二进制资产（9 条）。
    # 刻意不放行 .exe/.dll/.lib/.exp/.whl/.zip/.gz —— 可执行与分发包入库属供应链
    # 风险问题，不该靠放宽白名单解决；现存 37 条走存量基线登记。
    # .srt：纯文本字幕，与 .txt/.mp4 同属可入库媒体文本资产；解说视频交付以
    # 独立 SRT 作为配音对齐与可访问性附件，标准扩展名无法改名。
    ".mp4", ".wav", ".mp3", ".srt",
}
# 白名单含 ".sql" 的理由：apps/dev-tools/wechat-mp-archiver 引入运行时按路径
# 加载的 SQLite 建表脚本（db/schema.sql），SQL 是仓库新增的一类纯文本声明式
# 资产；纳入白名单不影响密钥（.env/*.key）与临时产物（.venv/__pycache__）防护。
# 白名单含 ".env" 的理由：本项目存在「产品描述/段配置」形态的 *.env（如
# apps/containers/offline-delivery/products/xmnn-runtime/product.env，九键产品定义，
# 非凭证）；而裸 ".env" 的 Path.suffix 为空串，本就不经过扩展名校验，
# 密钥保护由 .gitignore + 工作区红线（禁止提交 .env/*.key/*.pem）承担。
# 约定名：容器构建文件（Containerfile / Dockerfile 及其形态后缀，如 Containerfile.xmnn-dev）。
# Path.suffix 会把形态后缀（.xmnn-dev）误判为扩展名，故这类文件跳过扩展名检查。
CONTAINERFILE_STEMS = {"containerfile", "dockerfile"}
# 子模块 gitlink 的 index mode。gitlink 是「记录 submodule commit 的目录项」而非
# 文件，名称由上游仓库决定（如 daoapps.github.io），不受文件命名规范约束。
GITLINK_MODE = "160000"
ALLOWED_CHARS = re.compile(r'^[a-zA-Z0-9._\-/\\]+$')
NON_ASCII = re.compile(r'[^\x00-\x7F]')
CONSECUTIVE_HYPHENS = re.compile(r'--+')
# 数字开头豁免形态：
# - \d{4}-\d{2}-\d{2}-：日期前缀（如 2026-10-15-notes.md）
# - \d{2,}[a-z]?-    ：连字符编号前缀（如 01-intro、08b-appendix、001-overview）
# - \d{2,}_          ：下划线顺序迁移编号（如 0001_init.sql），迁移加载器按
#                      文件名字典序应用，编号前缀是功能硬约束且需与上游同名
STARTS_WITH_NUMBER = re.compile(r'^[/\\]?(?!(?:\d{4}-\d{2}-\d{2}-|\d{2,}[a-z]?-|\d{2,}_))\d')
EXCLUDED_DIRS = BASE_EXCLUDED | {"venv", ".chaos", "logs"}
EXCLUDED_FILES = {"报名帖_竹简悟道.md", "竹简悟道_完整版.html"}

# ── 存量基线 ────────────────────────────────────────────────
# 白名单是「什么算合法文件名」的价值判断，基线是「已存在且暂不处理的存量」台账。
# 两者不可互相替代：把存量塞进白名单会让规则永久放宽（以后任何 .exe 都能入库），
# 把白名单缺陷塞进基线会掩盖门禁自身的问题。
# 格式：{"version": 1, "groups": [{"reason": "...", "paths": [...]}]}
# 按 reason 分组而非逐条写理由——189 条逐条注释只会让基线无法维护。
BASELINE_FILE = Path(__file__).resolve().parents[2] / "data" / "filename-baseline.json"


def load_baseline(path: Path | None = None) -> set[str]:
    """读取存量基线，返回仓库相对路径集合（POSIX 分隔符）。

    读取失败一律降级为「无基线」并告警：宁可比 CI 更严，不可静默放行。
    """
    p = Path(path) if path else BASELINE_FILE
    if not p.exists():
        return set()
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        _warn(f"基线读取失败，按无基线处理: {p} ({exc})")
        return set()
    if not isinstance(data, dict):
        _warn(f"基线格式非法（顶层须为对象），按无基线处理: {p}")
        return set()
    out: set[str] = set()
    for group in data.get("groups", []):
        if not isinstance(group, dict):
            continue
        for item in group.get("paths", []):
            if isinstance(item, str) and item:
                out.add(item.replace("\\", "/"))
    return out


def _warn(msg: str) -> None:
    """输出警告到 stderr，不阻塞扫描流程。"""
    print(f"[warn] {msg}", file=sys.stderr)


def _is_valid(filename: str, extension: str | None) -> tuple[bool, str]:
    if NON_ASCII.search(filename):
        return False, f"包含非 ASCII 字符（中文或其他）: {filename}"
    if ' ' in filename:
        return False, f"包含空格字符: {filename}"
    if STARTS_WITH_NUMBER.match(filename):
        return False, f"以数字开头: {filename}"
    if CONSECUTIVE_HYPHENS.search(filename):
        return False, f"包含连续连字符: {filename}"
    name_no_ext = filename.rsplit('.', 1)[0] if '.' in filename else filename
    if name_no_ext.upper() in RESERVED_NAMES:
        return False, f"是 Windows 保留名称: {filename}"
    if filename.split('.', 1)[0].lower() in CONTAINERFILE_STEMS:
        return True, ""
    if extension and extension.lower() not in ALLOWED_EXTENSIONS:
        return False, f"扩展名不允许: {extension}"
    return True, ""


def _get_staged(directory: Path) -> list[Path]:
    """列出暂存区待检查的路径，剔除子模块 gitlink。

    用 `--raw` 而非 `--name-only`：raw 每行携带新旧 mode，据此识别 gitlink
    （新 mode=160000）。gitlink 指向的是子模块而非普通文件，其名称（如
    `daoapps.github.io`）不应受文件命名规范约束；否则 Path.suffix 会把
    `.io` 当扩展名拦下，正常的子模块指针 bump 也提交不了。
    """
    result = subprocess.run(
        ["git", "diff", "--cached", "--raw", "--diff-filter=ACM"],
        capture_output=True, text=True, cwd=str(directory),
    )
    files: list[Path] = []
    for line in result.stdout.splitlines():
        meta, sep, path = line.partition("\t")
        if not sep or not path.strip():
            continue
        # meta 形如 ":100644 100644 0000000 abc1234 M"，第二个字段是暂存后的新 mode
        fields = meta.split()
        new_mode = fields[1] if len(fields) > 1 else ""
        if new_mode == GITLINK_MODE:
            continue
        files.append(directory / path)
    return files


def _get_tracked(directory: Path) -> list[Path] | None:
    """列出 git 已跟踪文件；非 git 仓库或 git 不可用时返回 None（调用方回退工作树全扫）。

    为什么默认扫已跟踪文件而非 rglob 全扫：
    rglob 会把本地产物一并扫进来——实测 42636 条违规中 42447 条是未跟踪产物
    （`docs/_build` 的 31807 个 Sphinx `.doctree`、`.cowork-temp/` 下的 dummy 构建与
    edge profile），而 CI 的干净 checkout 里这些根本不存在。门禁判的是「仓库里提交了
    什么」，不是「本机工作树里恰好有什么」。顺带把单次运行从约 5 分钟降到约 1 秒。
    """
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"], cwd=str(directory), capture_output=True,
        )
    except OSError as exc:
        _warn(f"git 不可用，回退为工作树全扫: {exc}")
        return None
    if result.returncode != 0:
        _warn(f"git ls-files 失败（非 git 仓库？），回退为工作树全扫: {directory}")
        return None
    return [
        directory / p
        for p in result.stdout.decode("utf-8", "replace").split("\0")
        if p
    ]


def _scan(directory: Path, staged_only: bool, worktree: bool = False) -> list[tuple[Path, str]]:
    violations = []
    if staged_only:
        files = _get_staged(directory)
    else:
        files = None if worktree else _get_tracked(directory)
        if files is None:
            # rglob 遍历本身可能因文件系统异常（如 WinError 1920 文件损坏）抛出异常，
            # 必须容错处理：跳过无法访问的子目录，记录警告，继续扫描其他目录。
            files = []
            for entry in directory.rglob("*"):
                try:
                    if not entry.is_file():
                        continue
                    if any(ex in entry.parts for ex in EXCLUDED_DIRS):
                        continue
                    if is_non_worktree_path(entry, directory):
                        continue
                    files.append(entry)
                except OSError as exc:
                    # 单个文件/目录访问失败不阻塞整体扫描
                    _warn(f"访问失败，已跳过: {entry} ({exc})")
                    continue
        else:
            # 已跟踪清单里可能含已从工作树删除的文件，以及子模块 gitlink（目录）。
            # 统一按「当前确为文件」过滤，EXCLUDED_DIRS / 非工作树前缀同样适用。
            kept: list[Path] = []
            for entry in files:
                try:
                    if not entry.is_file():
                        continue
                    if any(ex in entry.parts for ex in EXCLUDED_DIRS):
                        continue
                    if is_non_worktree_path(entry, directory):
                        continue
                    kept.append(entry)
                except OSError as exc:
                    _warn(f"访问失败，已跳过: {entry} ({exc})")
                    continue
            files = kept
    for item in files:
        try:
            if item.name in EXCLUDED_FILES:
                continue
            ok, msg = _is_valid(item.name, item.suffix)
            if not ok:
                violations.append((item, msg))
        except OSError as exc:
            # 单个文件检查失败不阻塞整体扫描，记录警告而非默默 continue
            _warn(f"检查失败，已跳过: {item} ({exc})")
            continue
        except Exception as exc:
            # 兜底：捕获其他异常（如路径解析错误），避免脚本崩溃
            _warn(f"意外错误，已跳过: {item} ({exc})")
            continue
    return violations


def run(project_root: Path, args) -> int:
    directory = Path(args.directory).resolve() if getattr(args, "directory", None) else project_root
    staged = getattr(args, "staged", False)
    fix = getattr(args, "fix", False)

    print("=" * 60)
    print("文件名命名规范验证")
    print("=" * 60)
    print(f"\n扫描目录: {directory}")
    if staged:
        print("模式: 仅检查暂存区文件")
    elif getattr(args, "worktree", False):
        print("模式: 工作树全扫（含未跟踪文件，审计用）")
    else:
        print("模式: 已跟踪文件（git ls-files；非 git 仓库或 git 不可用时回退工作树全扫）")

    baseline = set() if getattr(args, "no_baseline", False) else load_baseline(
        getattr(args, "baseline", None)
    )

    violations = _scan(directory, staged_only=staged, worktree=getattr(args, "worktree", False))
    new_violations: list[tuple[Path, str]] = []
    covered = 0
    for fp, msg in violations:
        try:
            rel = fp.relative_to(project_root).as_posix()
        except ValueError:
            rel = fp.as_posix()
        if rel in baseline:
            covered += 1
        else:
            new_violations.append((fp, msg))

    if covered:
        print(f"\n存量基线覆盖 {covered} 项（已登记，新增同类文件仍会被拦）")

    if not new_violations:
        print("\n通过: 无新增违规文件名")
        print("=" * 60)
        return 0

    print(f"\n发现问题: {len(new_violations)} 个违规文件")
    print("-" * 60)
    for fp, msg in new_violations:
        try:
            rel = fp.relative_to(project_root)
        except ValueError:
            rel = fp
        print(f"  {rel}")
        print(f"    问题: {msg}")
        if fix:
            print(f"    无法自动修复（中文名称需手动重命名为英文）")
    print("-" * 60)
    print("\n建议:")
    print("  1. 对于包含中文字符的文件，请手动重命名为英文")
    print("  2. 对于其他违规，请修正文件名")
    print("  3. 重新运行脚本验证")
    print("  4. 若确认属于暂不处理的存量，登记进 data/filename-baseline.json")
    print("\n" + "=" * 60)
    return 1

