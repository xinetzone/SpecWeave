""".agents/scripts/ 智能体脚本共用常量

整合 check-gitignore、check-links、check-source-traceability、
check-spec-consistency、check-role-permissions、check-move、generate-nav
七个脚本中的重复硬编码定义，消除跨脚本重复，提供统一引用入口。
"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

# ============================================================================
# 通用排除目录（check-gitignore、check-links、check-source-traceability、check-move）
# 说明：vendor/ 为第三方依赖 submodule、projects/ 为第一方子项目 submodule，
# 二者均通过 gitlink 追踪外部仓库引用，主仓库的文档/链接检查不越界扫描
# （子模块有自己的规范体系，问题须走子项目流程，见 AGENTS.md 四大顶层区域）。
# .temp/ 与 .chaos/ 为 .gitignore 覆盖的本地临时/工作区目录，非版本控制资产，
# 不纳入主仓检查（.chaos 为 flexloop chaos 本地工作区，可能含权限受限文件）。
# .claude/ 为本地 AI 工具配置目录（未纳入版本控制），与仓库内容无关，同样不扫描。
# upstream/ 为容器镜像应用的构建上下文快照目录（apps/containers/<app>/upstream/，
# 由 stage 机制从 vendor/ 子模块复制生成、已被 .gitignore 忽略）：内容为第三方源树
# 原文，不属主仓文档资产，扫描其内部链接只会产生无法修复的假断链。
# ============================================================================
EXCLUDED_DIRS = {".git", "vendor", "projects", "upstream", ".venv", ".venv-gpu", "__pycache__", "node_modules", ".temp", ".chaos", ".claude"}
NON_WORKTREE_PATH_PREFIXES = {
    ".meta/backup",
    ".backups",
    "external",
    "playground",
}

# ============================================================================
# .gitignore 必需规则（check-gitignore.py）
# ============================================================================
REQUIRED_RULES = [
    "vendor/",
    ".temp/",
    ".chaos/",
    "__pycache__/",
    "*.pyc",
    ".venv/",
    "node_modules/",
    ".env",
    "*.log",
    ".DS_Store",
    "Thumbs.db",
]

# ============================================================================
# 临时依赖路径（check-gitignore.py）
# ============================================================================
TEMP_PATHS = [
    "vendor/",
    ".temp/",
    ".chaos/",
    "__pycache__/",
    ".venv/",
    "node_modules/",
]

# ============================================================================
# check-links.py 默认参数
# ============================================================================
LINK_CHECK_TIMEOUT = 10          # 外部链接检查超时秒数
LINK_CHECK_WORKERS = 5           # 并发检查线程数
LINK_CHECK_EXCLUDE_DIRS = [
    "docs/templates",
    # 模板示例目录：含占位符链接（prev-chapter.md、next-chapter.md 等），
    # 这些链接是模板示例，非真实链接，不应校验。
    ".agents/standards/templates/knowledge-wiki/multi-product-wiki-template/example-wiki",
    ".trae/specs/okf-wiki-ecosystem/knowledge-base-wiki-template/template",
]  # 默认排除目录
LINK_CHECK_USER_AGENT = "Mozilla/5.0 (compatible; LinkChecker/1.0)"

# ============================================================================
# 角色权限校验（check-role-permissions.py）
# ============================================================================
VALID_TIERS = {"co-founder", "standard"}
ROLE_EXCLUDED_FILES = {"README.md"}

# ============================================================================
# 规格一致性检查（check-spec-consistency.py）
# ============================================================================
PROJECT_ROOT_PREFIXES = [".agents/", "vendor/", ".trae/", "docs/"]

META_DOC_KEYWORDS = [
    "复盘", "回顾", "被复盘",
    "审计", "评审", "评估",
    "对比分析", "迁移方案",
    "retrospective", "audit", "review", "evaluation",
]

SPEC_MATCH_THRESHOLD = 1  # 语义匹配最少共同关键词数

# ============================================================================
# ANSI 颜色代码（check-spec-consistency.py）
# ============================================================================
ANSI_GREEN = "\033[92m"
ANSI_YELLOW = "\033[93m"
ANSI_RED = "\033[91m"
ANSI_CYAN = "\033[96m"
ANSI_RESET = "\033[0m"

# ============================================================================
# 导航生成器（generate-nav.py / docgen.py nav）
# ============================================================================
ROOT_FILES = ["CONTRIBUTING.md"]

TARGETS = {
    "README.md": {
        "scan_dir": "docs/",
        "marker_start": "<!-- NAV_TABLE_START -->",
        "marker_end": "<!-- NAV_TABLE_END -->",
        "link_prefix": "docs/",
        "root_files_prefix": "",
        "root_files": ROOT_FILES,
    },
    "docs/README.md": {
        "scan_dir": "docs/",
        "marker_start": "<!-- NAV_TABLE_START -->",
        "marker_end": "<!-- NAV_TABLE_END -->",
        "link_prefix": "",
        "root_files_prefix": "../",
        "root_files": ROOT_FILES,
    },
    "docs/index.md": {
        "scan_dir": "docs/",
        "marker_start": "<!-- NAV_TABLE_START -->",
        "marker_end": "<!-- NAV_TABLE_END -->",
        "link_prefix": "",
        "root_files_prefix": "",
        "root_files": [],
    },
}

MANUAL_DESCRIPTIONS = {
    "project-overview.md": "项目定位、设计理念、核心特性",
    "project-structure.md": "完整目录树与职责说明",
    "tech-stack.md": "技术选型、环境依赖",
    "agent-roles.md": "5 个核心角色定义与绑定关系",
    "collaboration.md": "4 项协作协议、3 个标准工作流",
    "development-standards.md": "代码风格、提交规范、测试要求、文档边界",
    "verification-automation.md": "临时依赖治理、验证脚本",
    "knowledge-base.md": "技术知识库、复盘文档体系",
    "related-links.md": "外部标准、工具文档、项目仓库",
    "CONTRIBUTING.md": "贡献流程、分支命名、PR 规范",
}

