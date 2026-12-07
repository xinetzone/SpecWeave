"""`.agents` 二级分组生成器的契约测试。"""

import importlib.util
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[2]
GENERATOR = SCRIPTS_DIR / "spec-planning" / "generate-agents-grouping.py"


@pytest.fixture(scope="module")
def grouping():
    if not GENERATOR.is_file():
        return None
    spec = importlib.util.spec_from_file_location("generate_agents_grouping", GENERATOR)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_classify_skill_keeps_priority_and_seven_families(grouping):
    cases = {
        "atomic-commit-cmd": "cmd",
        "google-design": "design",
        "local-asr": "local",
        "check-duplication-cmd": "cmd",
        "artifact-consistency-audit": "governance",
        "zhihu": "vendor",
        "docx-template-report": "doc",
        "algorithmic-art": "other",
    }
    for name, expected in cases.items():
        assert grouping.classify_skill(name) == expected


def test_inventory_partitions_every_direct_child_and_marks_runtime(grouping, tmp_path):
    agents = tmp_path / ".agents"
    for name in ["alpha-cmd", "docx", "new-skill"]:
        (agents / "skills" / name).mkdir(parents=True)
    for name in ["check-a.py", "README.md", ".coverage"]:
        (agents / "scripts" / name).parent.mkdir(parents=True, exist_ok=True)
        (agents / "scripts" / name).write_text("", encoding="utf-8")
    for name in ["lib", "__pycache__", ".pytest_cache"]:
        (agents / "scripts" / name).mkdir()

    inventory = grouping.collect_inventory(agents)

    assert [item["name"] for item in inventory["skills"]] == [
        "alpha-cmd",
        "docx",
        "new-skill",
    ]
    script_names = {item["name"] for item in inventory["scripts"]}
    assert script_names == {
        "check-a.py",
        "README.md",
        ".coverage",
        "lib",
        "__pycache__",
        ".pytest_cache",
    }
    assert all(item["family"] for item in inventory["skills"] + inventory["scripts"])
    runtime = {
        item["name"]
        for item in inventory["scripts"]
        if item["family"] == "runtime"
    }
    assert runtime == {".coverage", "__pycache__", ".pytest_cache"}


def test_document_is_deterministic_and_covers_all_entries(grouping, tmp_path):
    agents = tmp_path / ".agents"
    (agents / "skills" / "alpha-cmd").mkdir(parents=True)
    (agents / "skills" / "alpha-cmd" / "SKILL.md").write_text(
        "---\nname: alpha-cmd\n---\n", encoding="utf-8"
    )
    (agents / "scripts" / "check-a.py").parent.mkdir(parents=True)
    (agents / "scripts" / "check-a.py").write_text("", encoding="utf-8")

    first = grouping.build_document(agents)
    second = grouping.build_document(agents)

    assert first == second
    assert "alpha-cmd" in first
    assert "check-a.py" in first
    assert "技能目录 | 1" in first
    assert "脚本根级文件 | 1" in first


def test_readme_tree_diff_detects_missing_and_stale_dirs(grouping, tmp_path):
    agents = tmp_path / ".agents"
    for name in ["skills", "scripts"]:
        (agents / name).mkdir(parents=True)
    readme = agents / "README.md"
    tree = "```text\n.agents/\n├── skills/\n└── scripts/\n```\n"
    readme.write_text(tree, encoding="utf-8")

    assert grouping.readme_tree_diff(agents) == (set(), set())

    (agents / "rules").mkdir()
    assert grouping.readme_tree_diff(agents) == ({"rules"}, set())

    readme.write_text(
        "```text\n.agents/\n├── skills/\n├── scripts/\n└── old-dir/\n```\n",
        encoding="utf-8",
    )
    assert grouping.readme_tree_diff(agents) == ({"rules"}, {"old-dir"})


def test_cli_write_check_and_detect_drift(grouping, tmp_path):
    agents = tmp_path / ".agents"
    (agents / "skills" / "alpha-cmd").mkdir(parents=True)
    (agents / "scripts").mkdir(parents=True)
    (agents / "README.md").write_text(
        "```text\n.agents/\n├── skills/\n└── scripts/\n```\n",
        encoding="utf-8",
    )
    output = tmp_path / "grouping-inventory.md"
    args = ["--agents-dir", str(agents), "--output", str(output)]

    assert grouping.main([*args, "--write"]) == 0
    original = output.read_text(encoding="utf-8")
    assert grouping.main([*args, "--check"]) == 0
    assert output.read_text(encoding="utf-8") == original

    (agents / "skills" / "new-skill").mkdir()
    assert grouping.main([*args, "--check"]) == 1


def test_repository_inventory_and_readme_are_current(grouping):
    agents = SCRIPTS_DIR.parent
    missing_dirs, stale_dirs = grouping.readme_tree_diff(agents)
    assert missing_dirs == set()
    assert stale_dirs == set()
    expected = grouping.build_document(agents)
    assert (agents / "GROUPING-INVENTORY.md").read_text(encoding="utf-8") == expected
