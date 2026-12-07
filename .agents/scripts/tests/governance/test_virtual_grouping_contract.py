"""虚拟分组契约：把「枢纽钉死 → 保持虚拟分组」的二轮裁决固化为可复跑门禁。

**为什么需要它**：2026-12-07 二轮重构裁决——四个大域按职责切出的族被枢纽脚本钉死
（`check-links` 被 745 文件引用、`check-frontmatter` 137），84 个脚本里仅 13 个低引用
叶子可安全移动，故物理二级细分收益为负，改用零断链的「族」列虚拟分组。该裁决依赖
当时的引用面快照，而引用面会随脚本增删漂移：`·枢纽` 标记可能与实测脱节，或有人绕过
裁决偷偷建物理子目录。本测试把裁决变成机器可校验的契约，防止一次性结论被时间腐蚀。

**它检查什么**：
1. 阈值契约：`_domains.json` 的 `virtual_subgroups.gate` 三阈值齐备且有序；
2. 正向标记：族表标 `·枢纽` 的脚本实测引用面 ≥ hub_threshold（标记失实即失败）；
3. 反向提示：实测 ≥ hub_threshold 却未标记的脚本发出 WARN（索引文件虚高，不强制 FAIL）；
4. 虚拟性：`_domains.json` 声明 logic-only 的域不得出现物理二级子目录；
5. 族成员：族表脚本全部真实存在于其声明的域目录或留根清单；
6. 裁决复算：对每个族重跑 `verdict()`，确认当前「保持虚拟」的裁决可复现。

**族表落点（重要）**：不绑定单一文档路径。优先读原子化后的
`docs/inventory/<NN>-<域>.md`（每域一份，H1 标题），回退到旧 README
（`### 域（N）` 表）。2026-12-07 下午 README 原子化迁移时，硬编码读 README 的
早期版本曾解析到 0 个标记并误 FAIL——本门禁现按「契约数据在哪读哪」的原则探测，
文档搬家不再打断门禁。

**Gotcha · 门禁须绑定契约数据，不绑定文档路径（可迁移判据）**：
- **触发**：写任何门禁/校验脚本、且需读取人类维护的文档作为判定输入时。
- **反模式**：把判定逻辑硬编码到某个固定文档路径。文档会被原子化、搬家、重写——
  路径还在，内容已被拆空。后果是静默失效（解析 0 条却误判通过）或误 FAIL
  （本门禁 2026-12-07 即因 README 原子化解析到 0 标记而误红）。
- **正解**：① 以可机读结构为数据真身，文档只是渲染视图；② 落点按「哪处能解析出
  目标数据」探测，**不按「文件是否存在」判断**——被拆空的 README 依然存在，
  存在性判断恰恰会选中它；③ 解析不到数据时显式 FAIL 并报「parser 或文档格式已变」，
  绝不静默通过。
- **迁移验证**：本文件即活体样本——README 原子化后 inventory 域文档接棒，
  6/6 测试转绿、解析数逐位不变（19 标记 / 116 族成员）。下一个门禁作者可直接套用。

**复用**：`classify()` / `verdict()` / `measure_refs()` 可被下次同类重构直接 import，
对新候选族做物理化裁决，无需重写口径。治理委员会按 README 解除条件评估物理化时的
标准调用（在 `.agents/scripts/` 下执行）：

    import importlib.util
    from pathlib import Path
    p = Path("tests/governance/test_virtual_grouping_contract.py").resolve()
    spec = importlib.util.spec_from_file_location("gate", p)
    g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

    gate = g.load_gate()                 # 三阈值单一真相源
    refs = g.measure_refs()              # 全仓实测引用面（约 5.7s）
    families, _ = g.parse_readme_families()
    # 评估单个族（以 docs-metadata 的 frontmatter 族为例）
    members = families["docs-metadata"]["frontmatter"]
    decision, reason = g.verdict(members, refs, gate)
    # -> ("keep_virtual", "族内 2 个枢纽（refs>=30），物理化触发全仓引用重写")
    # 物理化唯一放行条件：族规模 >= min_group_size 且无枢纽；放行后仍须完整回归
    # （复用第一轮 .temp/experiments/20261207-scripts-11dirs/migrate.py 工具链）

**用法**：
    python -m pytest tests/governance/test_virtual_grouping_contract.py -v
"""

# 版本校验：导入共享库（与 tests/governance 其它测试同构）
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import json
import re
import subprocess
import warnings
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = SCRIPTS_DIR.parents[1]
README = SCRIPTS_DIR / "README.md"
INVENTORY_DIR = SCRIPTS_DIR / "docs" / "inventory"
DOMAINS_JSON = SCRIPTS_DIR / "_domains.json"

# 引用面口径（与 2026-12-07 二轮裁决完全相同，保证复算可比）
_TEXT_SUFFIXES = frozenset(
    {".md", ".py", ".ps1", ".sh", ".toml", ".yaml", ".yml", ".json", ".txt", ".psm1"}
)
_EXCLUDED_PARTS = frozenset({".git", "node_modules", "__pycache__", "logs"})

# 族表解析：兼容旧 README「### 域（N）」与新 inventory「# 域（N）」
_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)（(\d+)）")
_FAM_HEADER = "| 脚本 | 职责 | 族 |"
_HUB_MARK = "·枢纽"

# 域中文名 → slug（仅 gate.domains 声明的四个大域参与族契约）
_DOMAINZH_TO_SLUG = {
    "文档与元数据治理": "docs-metadata",
    "复盘与方法论": "retro-methodology",
    "Git与仓库运维": "git-repo",
    "Spec与规划": "spec-planning",
}


def load_gate() -> dict:
    """读取 gate 契约；缺字段时断言失败，避免测试用默认值静默通过。"""
    data = json.loads(DOMAINS_JSON.read_text(encoding="utf-8"))
    gate = data["virtual_subgroups"]["gate"]
    for key in ("hub_threshold", "mid_threshold", "min_group_size"):
        assert key in gate, f"_domains.json virtual_subgroups.gate 缺字段 {key}"
    assert gate["hub_threshold"] > gate["mid_threshold"] >= 0, (
        "阈值必须满足 hub_threshold > mid_threshold >= 0"
    )
    assert gate["min_group_size"] > 0, "min_group_size 必须为正"
    return gate


def measure_refs() -> dict[str, int]:
    """测量所有一级脚本的引用面（文件数），返回 {脚本名: 引用文件数}。

    口径固定：git ls-files 取 tracked 文件 → 扩展名白名单 → 排除噪声目录 →
    统计含脚本全名或其 stem 的文件数。与上轮裁决的 verify_families.py 完全一致。
    传输 15k 文件文本耗时约 5.7s，但门禁只在 CI 与重构前跑，可接受。
    """
    tracked = subprocess.run(
        ["git", "ls-files", "-z"], cwd=REPO_ROOT, capture_output=True, check=True
    ).stdout.decode("utf-8", "replace").split("\0")
    texts: list[str] = []
    for rel in tracked:
        if not rel or any(part in _EXCLUDED_PARTS for part in Path(rel).parts):
            continue
        if Path(rel).suffix.lower() not in _TEXT_SUFFIXES:
            continue
        try:
            texts.append((REPO_ROOT / rel).read_text(encoding="utf-8", errors="replace"))
        except OSError:
            continue

    # 收集所有待测脚本名：四域目录 + 留根
    data = json.loads(DOMAINS_JSON.read_text(encoding="utf-8"))
    names: set[str] = set(data.get("root_keep", []))
    for slug in data["virtual_subgroups"]["domains"]:
        domain_dir = SCRIPTS_DIR / slug
        if domain_dir.is_dir():
            names.update(p.name for p in domain_dir.iterdir() if p.is_file() and p.suffix in {".py", ".ps1", ".sh", ".bat", ".cmd"})

    result: dict[str, int] = {}
    for name in names:
        stem = Path(name).stem
        result[name] = sum(1 for t in texts if name in t or stem in t)
    return result


def _parse_family_lines(
    lines: list[str], families: dict[str, dict[str, list[str]]], marked_hubs: set[str]
) -> None:
    """从一组文本行中提取「脚本 | 职责 | 族」表，就地累加到 families/marked_hubs。"""
    current_slug: str | None = None
    in_table = False
    for line in lines:
        heading = _HEADING_RE.match(line)
        if heading:
            current_slug = _DOMAINZH_TO_SLUG.get(heading.group(1))
            in_table = False
            continue
        if line == _FAM_HEADER:
            in_table = True
            continue
        if in_table and line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) == 3 and cells[0].startswith("`") and cells[0].endswith("`"):
                name = cells[0].strip("`")
                if _HUB_MARK in cells[2]:
                    marked_hubs.add(name)
                family = cells[2].replace(_HUB_MARK, "").strip()
                if current_slug:
                    families[current_slug].setdefault(family, []).append(name)
        elif in_table and not line.startswith("|"):
            in_table = False


def parse_readme_families() -> tuple[dict[str, dict[str, list[str]]], set[str]]:
    """解析四大域的「脚本 | 职责 | 族」表（保留函数名以兼容既有 import）。

    落点探测：优先原子化后的 `docs/inventory/<NN>-<域>.md`（每域一份，H1 标题），
    回退到旧 README。判断依据是「哪处能解析出族成员」——而非文档是否存在，
    避免文档搬家过程中两处并存导致重复计数或解析到 0。

    返回 (families, marked_hubs)：
      families[域slug][族名] = [脚本名, ...]（族名已剥离 ·枢纽 标记）
      marked_hubs = 所有带 ·枢纽 标记的脚本名
    """
    families: dict[str, dict[str, list[str]]] = {slug: {} for slug in _DOMAINZH_TO_SLUG.values()}
    marked_hubs: set[str] = set()

    # 优先：原子化 inventory 域文档
    inv_docs = sorted(INVENTORY_DIR.glob("*.md")) if INVENTORY_DIR.is_dir() else []
    for doc in inv_docs:
        _parse_family_lines(doc.read_text(encoding="utf-8").splitlines(), families, marked_hubs)

    # 回退：旧 README（仅当 inventory 未解析出任何族成员时，避免双份重复）
    if not any(families.values()) and README.is_file():
        _parse_family_lines(README.read_text(encoding="utf-8").splitlines(), families, marked_hubs)

    return families, marked_hubs


def classify(refs: int, gate: dict) -> str:
    """把引用面归类为 hub / mid / leaf——供下次重构 import 复用。"""
    if refs >= gate["hub_threshold"]:
        return "hub"
    if refs >= gate["mid_threshold"]:
        return "mid"
    return "leaf"


def verdict(members: list[str], refs_map: dict[str, int], gate: dict) -> tuple[str, str]:
    """对候选族给出物理化裁决——供下次重构 import 复用。

    返回 (裁决, 理由)。裁决取自 README 根层全景节解除条件的机读转写：
    族规模 ≥ min_group_size 且枢纽数为 0 才允许重新评估物理化；否则保持虚拟。
    """
    hub_count = sum(1 for n in members if classify(refs_map.get(n, 0), gate) == "hub")
    if len(members) < gate["min_group_size"]:
        return "keep_virtual", f"族规模 {len(members)} < {gate['min_group_size']}，物理化收益不足"
    if hub_count > 0:
        return "keep_virtual", f"族内 {hub_count} 个枢纽（refs≥{gate['hub_threshold']}），物理化触发全仓引用重写"
    return "physicalize", f"族规模 {len(members)} 达标且无枢纽，可重新评估物理化（须完整回归）"


def test_gate_thresholds_contract() -> None:
    gate = load_gate()
    assert gate["hub_threshold"] == 30, f"hub_threshold 漂移为 {gate['hub_threshold']}，须同步裁决文档"
    assert "verdict_rule" in gate and "rationale" in gate, "gate 缺 verdict_rule/rationale"


def test_marked_hubs_match_measured_refs() -> None:
    """正向：README 标 ·枢纽 的脚本，实测引用面必须 ≥ hub_threshold。"""
    gate = load_gate()
    _, marked = parse_readme_families()
    refs = measure_refs()
    assert marked, "README 未解析到任何 ·枢纽 标记，parser 或文档格式已变"
    failed = [
        f"{n}(refs={refs.get(n, 0)})"
        for n in sorted(marked)
        if classify(refs.get(n, 0), gate) != "hub"
    ]
    assert not failed, (
        f"以下 ·枢纽 标记与实测脱节（<{gate['hub_threshold']}），请改 README 标记或复核口径：{failed}"
    )


def test_unmarked_high_refs_warn_only() -> None:
    """反向：未标 ·枢纽 但引用面高的脚本仅 WARN（索引文件虚高，不强制 FAIL）。"""
    gate = load_gate()
    families, marked = parse_readme_families()
    refs = measure_refs()
    all_members = {n for members in families.values() for grp in members.values() for n in grp}
    unmarked = sorted(n for n in all_members - marked if classify(refs.get(n, 0), gate) == "hub")
    if unmarked:
        warnings.warn(
            f"以下脚本实测 refs≥{gate['hub_threshold']} 但未标 ·枢纽："
            f"{[(n, refs[n]) for n in unmarked]}。"
            "若引用主要来自 context-routing/capability-registry 等索引文件，可不标记；"
            "若是真实代码依赖，请补标记。",
            stacklevel=2,
        )


def test_virtual_domains_have_no_physical_subdirs() -> None:
    """虚拟分组域不得出现物理二级子目录（防绕过裁决偷偷细分）。"""
    data = json.loads(DOMAINS_JSON.read_text(encoding="utf-8"))
    assert data["virtual_subgroups"]["type"] == "logic-only", "分组类型不再是 logic-only"
    illegal = []
    for slug in data["virtual_subgroups"]["domains"]:
        domain_dir = SCRIPTS_DIR / slug
        if not domain_dir.is_dir():
            continue
        subs = sorted(p.name for p in domain_dir.iterdir() if p.is_dir() and p.name != "__pycache__")
        if subs:
            illegal.append(f"{slug}/ -> {subs}")
    assert not illegal, (
        f"logic-only 域出现物理子目录，违反二轮裁决（须先改 _domains.json 声明并走完整回归）：{illegal}"
    )


def test_family_members_exist() -> None:
    """README 族列脚本必须真实存在于其域目录或留根清单。"""
    data = json.loads(DOMAINS_JSON.read_text(encoding="utf-8"))
    root_keep = set(data.get("root_keep", []))
    families, _ = parse_readme_families()
    missing = []
    for slug, groups in families.items():
        domain_dir = SCRIPTS_DIR / slug
        on_disk = {p.name for p in domain_dir.iterdir() if p.is_file()} if domain_dir.is_dir() else set()
        for grp in groups.values():
            for name in grp:
                if name not in on_disk and name not in root_keep:
                    missing.append(f"{slug}: {name}")
    assert not missing, f"README 族列脚本在磁盘上不存在（拼写错误或迁移后未同步）：{missing}"


def test_verdict_reproduces_keep_virtual() -> None:
    """对每个当前族复算裁决，确认「保持虚拟」可复现（裁决被时间腐蚀即失败）。"""
    gate = load_gate()
    families, _ = parse_readme_families()
    refs = measure_refs()
    flipped = []
    for slug, groups in families.items():
        for family, members in groups.items():
            result, reason = verdict(members, refs, gate)
            if result == "physicalize":
                flipped.append(f"{slug}/{family}: {reason}")
    assert not flipped, (
        f"以下族复算裁决已翻转为可物理化，须提交治理委员会重新评估并更新 README 解除条件：{flipped}"
    )
