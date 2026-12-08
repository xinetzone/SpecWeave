"""Skill 发现不被代码文件头标记误排的契约测试（OPT-07）。

背景（2026-12-08 全面复盘）：
docgen-cmd/SKILL.md 的 frontmatter description 含「自动生成」字样，
导致 FalsePositiveRules.should_skip_file() 将其误判为自动生成的代码文件并静默跳过，
造成磁盘 239 个 Skill 与质量门扫描 238 个的计数漂移。
"""
import sys
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parents[2]
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
if str(_SCRIPTS_DIR / "lib") not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR / "lib"))

from lib.check_skill_quality.discovery import find_skill_files

_REPO_ROOT = _SCRIPTS_DIR.parents[1]


def test_real_repo_discovery_includes_docgen_cmd():
    """正向：真实仓库扫描结果必须包含 docgen-cmd/SKILL.md，且覆盖全部一级 Skill 目录。"""
    skills_dir = _REPO_ROOT / ".agents" / "skills"
    found = set(find_skill_files(_REPO_ROOT, skills_dir))
    docgen_skill = skills_dir / "docgen-cmd" / "SKILL.md"
    assert docgen_skill in found, "docgen-cmd/SKILL.md 被文件头标记误排"

    disk_top_skills = set(skills_dir.glob("*/SKILL.md"))
    missing = disk_top_skills - found
    assert not missing, f"一级 Skill 被意外跳过: {sorted(str(p) for p in missing)}"


def test_synthetic_skill_mentioning_auto_generated_is_not_skipped(tmp_path: Path):
    """回归：frontmatter 含「自动生成」/「AUTO-GENERATED」的 SKILL.md 仍须被发现，模板目录除外。"""
    skills_dir = tmp_path / ".agents" / "skills"
    keep = skills_dir / "my-gen-skill" / "SKILL.md"
    keep.parent.mkdir(parents=True)
    keep.write_text(
        '---\nname: my-gen-skill\ndescription: "提供自动生成与 AUTO-GENERATED 标记能力"\n---\n# Skill\n',
        encoding="utf-8",
    )
    ignored = skills_dir / "__pycache__" / "SKILL.md"
    ignored.parent.mkdir(parents=True)
    ignored.write_text("# ignored\n", encoding="utf-8")

    found = find_skill_files(tmp_path, skills_dir)
    assert found == [keep]
