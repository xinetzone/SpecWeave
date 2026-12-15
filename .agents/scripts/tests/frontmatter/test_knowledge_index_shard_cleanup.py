"""知识库分类分片清理的守护测试。

背景（2026-12-14 修复）：``_generate_category_index`` 的过期分片清理循环用
``f.name not in new_shard_files`` 判定删除，而 ``categories/README.md`` 既不是分类分片、
也不在保留集合中，于是被当作过期分片 ``unlink``。该页由
``.agents/scripts/docs-metadata/generate-readme.py`` 生成，缺失会让
``generate-readme.py --check``（CI 第 10 步「目录 README 存在性」门禁）转红。
2026-12-14 重跑索引时实测该文件被删，只能靠重新生成补回。

本测试固化的不变量：
1. 重跑索引生成器不得删除 ``categories/README.md``（且内容原样保留）；
2. 真正的过期分片仍必须被清理——修复不能退化成「什么都不删」；
3. toctree Hub ``categories/index.md`` 每次重写，不受清理影响。
"""

import sys
from pathlib import Path

import pytest

from test_knowledge_frontmatter_delimiter import _load_generator


def _bind_category_dirs(monkeypatch, generator, tmp_path: Path) -> Path:
    """把知识库根与分类输出目录整体重定向到临时目录。

    只改 ``CATEGORY_INDEX_DIR`` 不够：分片导航前缀由 ``_root_prefix`` /
    ``_meta_prefix`` 用 ``os.path.relpath`` 现算，而 Windows 下 pytest 临时目录
    与仓库不一定同盘（跨盘会抛 ``ValueError: path is on mount``）。
    故连同 ``KNOWLEDGE_DIR`` / ``META_DIR`` 一起指到同一临时根下。
    """
    knowledge_dir = tmp_path / "knowledge"
    meta_dir = knowledge_dir / "_meta"
    category_dir = meta_dir / "categories"
    category_dir.mkdir(parents=True)
    monkeypatch.setattr(generator, "KNOWLEDGE_DIR", knowledge_dir)
    monkeypatch.setattr(generator, "META_DIR", meta_dir)
    monkeypatch.setattr(generator, "CATEGORY_INDEX_DIR", category_dir)
    monkeypatch.setattr(generator, "CATEGORY_INDEX_FILE", meta_dir / "category-index.md")
    return category_dir


def _sample_entries_and_groups():
    """构造单分类样本：一个 ai 条目，足以驱动分片生成与清理。"""
    entry_path = Path("ai/demo-note.md")
    meta = {
        "title": "演示条目",
        "category": "ai",
        "tags": ["demo"],
        "date": "2026-12-14",
        "status": "draft",
        "summary": "用于验证分片生成的最小条目",
    }
    groups = {"ai": [(entry_path, meta)]}
    entries = [
        {
            "file": "docs/knowledge/ai/demo-note.md",
            "title": "演示条目",
            "category": "ai",
            "tags": ["demo"],
            "date": "2026-12-14",
            "status": "draft",
        }
    ]
    return entries, groups


def test_regenerate_keeps_categories_readme(tmp_path, monkeypatch):
    """不变量1：README.md 不是分片，重跑索引后必须原样保留。"""
    generator = _load_generator()
    category_dir = _bind_category_dirs(monkeypatch, generator, tmp_path)
    readme = category_dir / "README.md"
    sentinel = "# Categories\n\n<!-- README_INDEX_START -->\n| [分类索引：ai](./ai.md) |\n"
    readme.write_text(sentinel, encoding="utf-8")
    entries, groups = _sample_entries_and_groups()

    generator._generate_category_index(entries, groups)

    assert readme.exists(), (
        "重跑索引删除了 categories/README.md；该页由 generate-readme.py 生成，"
        "缺失会使 generate-readme.py --check 门禁转红"
    )
    assert readme.read_text(encoding="utf-8") == sentinel, "README.md 内容被索引生成器改写"


def test_regenerate_still_prunes_stale_shard(tmp_path, monkeypatch):
    """不变量2：过期分片仍被清理，修复不得退化为「什么都不删」。"""
    generator = _load_generator()
    category_dir = _bind_category_dirs(monkeypatch, generator, tmp_path)
    stale_shard = category_dir / "legacy-category.md"
    stale_shard.write_text("# 分类索引：legacy-category\n", encoding="utf-8")
    entries, groups = _sample_entries_and_groups()

    generator._generate_category_index(entries, groups)

    assert not stale_shard.exists(), "过期分片未被清理"
    assert (category_dir / "ai.md").exists(), "当前分类分片未生成"


def test_regenerate_rewrites_category_hub(tmp_path, monkeypatch):
    """不变量3：toctree Hub（index.md）每次重写，不受清理逻辑影响。"""
    generator = _load_generator()
    category_dir = _bind_category_dirs(monkeypatch, generator, tmp_path)
    hub = category_dir / "index.md"
    hub.write_text("# 旧 Hub\n", encoding="utf-8")
    entries, groups = _sample_entries_and_groups()

    generator._generate_category_index(entries, groups)

    content = hub.read_text(encoding="utf-8")
    assert "```{toctree}" in content
    assert "ai" in content


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))
