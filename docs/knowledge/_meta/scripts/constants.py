"""docs/knowledge/_meta/scripts/ 知识库脚本常量"""

from pathlib import Path

# ── 路径常量 ──────────────────────────────────────────────────
# 目录层级：docs/knowledge/_meta/scripts/
SCRIPT_DIR = Path(__file__).resolve().parent   # _meta/scripts
META_DIR = SCRIPT_DIR.parent                   # _meta
KNOWLEDGE_DIR = META_DIR.parent                # knowledge
DOCS_DIR = KNOWLEDGE_DIR.parent                # docs

OUTPUT_FILE = KNOWLEDGE_DIR / "README.md"
CATEGORY_INDEX_FILE = META_DIR / "category-index.md"
CATEGORY_INDEX_DIR = META_DIR / "categories"
TAG_INDEX_DIR = META_DIR / "tags"

# ── 排除文件 ──────────────────────────────────────────────────
EXCLUDE_FILES = {"template.md", "readme.md", "index.md", "category-index.md"}
# 生成物与脚本统一收在 _meta/ 下，整目录排除即可阻断索引递归纳入自身
GENERATED_DIRS = {"_meta"}

# ── 分片大小目标 ──────────────────────────────────────────────
TARGET_SHARD_KB = 80  # 单个分片文件目标大小上限（KB）

# ── 默认元数据 ────────────────────────────────────────────────
DEFAULT_META = {
    "title": "",
    "category": "unknown",
    "tags": [],
    "date": "",
    "status": "draft",
    "author": "",
    "summary": "",
}

# ── 必填字段清单 ──────────────────────────────────────────────
# 知识条目 frontmatter 必填字段，缺失时 generate_index.py 会输出 warning 日志
# 缺失字段会导致条目降级（unknown 分类、无标签、无最近更新记录）
REQUIRED_FIELDS = ["title", "category", "tags", "date", "status", "author", "summary"]

# ── 描述截断长度 ──────────────────────────────────────────────
DESC_TRUNCATE_LENGTH = 60
