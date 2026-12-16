#!/usr/bin/env python3
"""SpecWeave 非 GitHub 分发包确定性构建器。

基于 git ls-files（仅收录已提交的公开文件）与 .agents/config/dist-profiles.toml
白名单配置，按档位构建面向非 GitHub 人群的开箱分发包：
  - starter:     面向 Trae / Cursor / Claude Code 等本地桌面 AI 工具
  - prompt-pack: 面向豆包 / ChatGPT / Kimi / DeepSeek 等网页聊天框

默认输出到 .temp/exports/<YYYYMMDD>-specweave-dist/（符合 .temp 生命周期规范），
并内置打包前安全拦截与打包后临时解压全量验真（SHA256 + 禁止项 + 入口 0 断链）。

用法:
    python build-dist-package.py --dry-run
    python build-dist-package.py --profile starter
    python build-dist-package.py --profile prompt-pack
    python build-dist-package.py --profile all --keep-unpacked
"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path

_SCRIPTS_DIR = _Path(__file__).resolve().parents[1]
_sys.path.insert(0, str(_SCRIPTS_DIR / "lib"))
from python310_version_check import enforce_python310

enforce_python310()

if str(_SCRIPTS_DIR) not in _sys.path:
    _sys.path.insert(0, str(_SCRIPTS_DIR))

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import zipfile
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from lib.cli import (
    print_error,
    print_header,
    print_pass,
    print_summary,
    print_warn,
    setup_safe_output,
)
from lib.project import resolve_project_root

DEFAULT_CONFIG_REL = ".agents/config/dist-profiles.toml"
SUPPORTED_PROFILES = ("starter", "prompt-pack")
ZIP_FIXED_DATETIME = (2026, 1, 1, 0, 0, 0)

_FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?", re.DOTALL)
_MD_LINK_RE = re.compile(r"(?<!\!)\[[^\]]+\]\(([^)]+)\)")
_FENCE_RE = re.compile(r"```[\s\S]*?```", re.MULTILINE)


@dataclass
class BuildResult:
    """单个分发档位的构建与验收结果。"""

    profile: str
    root_folder_name: str
    zip_path: Path | None = None
    unpacked_dir: Path | None = None
    zip_sha256: str = ""
    zip_bytes: int = 0
    raw_bytes: int = 0
    file_count: int = 0
    dry_run: bool = False
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0


def load_config(config_path: Path) -> dict:
    """读取并校验 dist-profiles.toml 声明式配置。"""
    if not config_path.is_file():
        raise FileNotFoundError(f"找不到分发配置文件: {config_path}")
    with config_path.open("rb") as fh:
        data = tomllib.load(fh)
    for section in ("meta", "security", "profiles"):
        if section not in data:
            raise ValueError(f"配置文件缺少必需节 [{section}]: {config_path}")
    return data


def get_tracked_files(repo_root: Path) -> list[str]:
    """通过 git ls-files 获取仓库已跟踪的 POSIX 相对路径列表。"""
    proc = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=str(repo_root),
        capture_output=True,
        check=True,
    )
    items = [
        raw.decode("utf-8", errors="strict").replace("\\", "/")
        for raw in proc.stdout.split(b"\0")
        if raw
    ]
    return sorted(items)


def get_git_commit(repo_root: Path) -> str:
    """获取当前 HEAD 短哈希，非 Git 环境下安全回退。"""
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        return proc.stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def detect_version(explicit_version: str | None = None, now_utc: datetime | None = None) -> str:
    """解析分发包版本号（未显式指定时使用 UTC 日期 YYYY.MM.DD）。"""
    if explicit_version:
        cleaned = explicit_version.strip().lstrip("vV")
        if not re.fullmatch(r"[A-Za-z0-9._-]+", cleaned):
            raise ValueError(f"非法版本号格式: {explicit_version!r}")
        return cleaned
    ts = now_utc or datetime.now(timezone.utc)
    return ts.strftime("%Y.%m.%d")


def _glob_to_regex(pattern: str) -> re.Pattern[str]:
    """将支持 `**` 跨零层或多层目录的 POSIX glob 转为正则表达式。"""
    norm = pattern.replace("\\", "/")
    out: list[str] = ["^"]
    idx = 0
    length = len(norm)
    while idx < length:
        if norm[idx : idx + 3] == "**/":
            out.append("(?:.*/)?")
            idx += 3
        elif norm[idx : idx + 2] == "**":
            out.append(".*")
            idx += 2
        elif norm[idx] == "*":
            out.append("[^/]*")
            idx += 1
        elif norm[idx] == "?":
            out.append("[^/]")
            idx += 1
        else:
            out.append(re.escape(norm[idx]))
            idx += 1
    out.append("$")
    return re.compile("".join(out))


def match_any_glob(rel_path: str, patterns: list[str]) -> bool:
    """判断 POSIX 相对路径是否命中任一 glob 规则。"""
    norm = rel_path.replace("\\", "/")
    return any(_glob_to_regex(pat).match(norm) is not None for pat in patterns)


def validate_security_entry(rel_path: str, size_bytes: int, security_cfg: dict) -> list[str]:
    """对单条待打包路径执行 fail-closed 安全与体积校验。"""
    errors: list[str] = []
    norm = rel_path.replace("\\", "/")
    parts = norm.split("/")

    if norm.startswith("/") or ".." in parts:
        errors.append(f"非法路径（含绝对前缀或父目录穿越）: {rel_path}")
        return errors

    lower_path = norm.lower()
    for prefix in security_cfg.get("forbidden_prefixes", []):
        p_low = prefix.lower().rstrip("/") + "/"
        if lower_path.startswith(p_low) or lower_path == p_low.rstrip("/"):
            errors.append(f"命中禁止目录前缀 '{prefix}': {rel_path}")

    basename_low = parts[-1].lower()
    forbidden_basenames = {b.lower() for b in security_cfg.get("forbidden_basenames", [])}
    if basename_low in forbidden_basenames:
        errors.append(f"命中禁止敏感文件名 '{parts[-1]}': {rel_path}")

    suffix = Path(norm).suffix.lower()
    forbidden_exts = {e.lower() for e in security_cfg.get("forbidden_extensions", [])}
    if suffix and suffix in forbidden_exts:
        errors.append(f"命中禁止文件后缀 '{suffix}': {rel_path}")

    max_single = int(security_cfg.get("max_single_file_bytes", 2097152))
    if size_bytes > max_single:
        errors.append(
            f"单文件超体积上限（{size_bytes} > {max_single} bytes）: {rel_path}"
        )

    return errors


def strip_frontmatter(text: str) -> str:
    """剥离 Markdown 顶部 YAML frontmatter，保留正文内容。"""
    return _FRONTMATTER_RE.sub("", text, count=1).lstrip("\r\n")


def parse_skill_frontmatter(skill_md_path: Path) -> tuple[str, str]:
    """从 SKILL.md 的 frontmatter 提取 name 与简短 description。"""
    text = skill_md_path.read_text(encoding="utf-8", errors="replace")
    match = _FRONTMATTER_RE.match(text)
    name = skill_md_path.parent.name
    desc = "SpecWeave 自研技能"
    if not match:
        return name, desc

    fm_lines = match.group(1).splitlines()
    for line in fm_lines:
        stripped = line.strip()
        if stripped.startswith("name:"):
            val = stripped.split(":", 1)[1].strip().strip("\"'")
            if val:
                name = val
        elif stripped.startswith("description:"):
            val = stripped.split(":", 1)[1].strip().strip("\"'")
            if val and val not in ("|", ">", "|-", ">-"):
                desc = val
    # 压缩单行并控制展示长度，避免表格断行
    desc = re.sub(r"\s+", " ", desc).replace("|", "｜").strip()
    if len(desc) > 96:
        desc = desc[:93].rstrip() + "..."
    return name, desc


def collect_starter_files(
    repo_root: Path,
    tracked_files: list[str],
    cfg: dict,
) -> tuple[list[str], list[str]]:
    """按 starter 档位白名单收集已跟踪文件并执行安全门禁。"""
    profile_cfg = cfg["profiles"]["starter"]
    security_cfg = cfg["security"]
    include_globs: list[str] = list(profile_cfg.get("include_globs", []))
    exclude_globs: list[str] = list(profile_cfg.get("exclude_globs", []))
    curated_skills: list[str] = list(profile_cfg.get("curated_skills", []))

    skill_globs = [f".agents/skills/{skill}/**" for skill in curated_skills]
    all_includes = include_globs + skill_globs

    selected: list[str] = []
    errors: list[str] = []
    found_skills: set[str] = set()

    for rel in tracked_files:
        if not match_any_glob(rel, all_includes):
            continue
        if exclude_globs and match_any_glob(rel, exclude_globs):
            continue
        abs_path = repo_root / rel
        if not abs_path.is_file():
            continue
        size_bytes = abs_path.stat().st_size
        sec_errs = validate_security_entry(rel, size_bytes, security_cfg)
        if sec_errs:
            errors.extend(sec_errs)
            continue
        selected.append(rel)
        if rel.startswith(".agents/skills/"):
            parts = rel.split("/")
            if len(parts) >= 3:
                found_skills.add(parts[2])

    for skill in curated_skills:
        if skill not in found_skills:
            errors.append(f"精选技能在已跟踪文件中不存在或为空: .agents/skills/{skill}/")
        elif f".agents/skills/{skill}/SKILL.md" not in selected:
            errors.append(f"精选技能缺少入口文件: .agents/skills/{skill}/SKILL.md")

    return sorted(selected), errors


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def render_starter_generated_files(
    repo_root: Path,
    selected_files: list[str],
    cfg: dict,
    version: str,
    commit: str,
    built_at_utc: str,
) -> dict[str, bytes]:
    """为 starter 离线包动态生成自洽入口文档与路由表（确保 0 断链）。"""
    meta = cfg["meta"]
    curated_skills: list[str] = list(cfg["profiles"]["starter"].get("curated_skills", []))
    selected_set = set(selected_files)

    # 1. 动态生成 .agents/skills/README.md（仅列出包内实际包含的技能）
    skill_rows: list[str] = []
    for skill in curated_skills:
        skill_md = repo_root / ".agents" / "skills" / skill / "SKILL.md"
        name, desc = parse_skill_frontmatter(skill_md)
        skill_rows.append(f"| `{name}` | {desc} | [SKILL.md]({skill}/SKILL.md) |")

    skills_readme = "\n".join(
        [
            "# SpecWeave 精选技能索引（离线开箱版）",
            "",
            f"> 本包收录 **{len(curated_skills)} 个**纯文本、零外部二进制依赖的自研方法论与工作流技能，可直接供 AI 智能体按需读取。",
            "",
            "| 技能 ID | 用途简介 | 入口 |",
            "|---|---|---|",
            *skill_rows,
            "",
        ]
    )

    # 2. 动态生成 .agents/context-routing.md（每一条链接都校验存在于包内）
    candidate_routes = [
        ("全局核心规则（沟通语言/按需读取/三阶段递进）", "global-core-rules.md"),
        ("角色能力边界声明", "capability-boundaries.md"),
        ("角色定义与职责分工（7大角色）", "standards/roles/README.md"),
        ("角色系统提示词与示例（Prompts）", "standards/prompts/README.md"),
        ("协作协议与任务交接（Protocols）", "standards/protocols/README.md"),
        ("标准开发与审查工作流（Workflows）", "standards/workflows/README.md"),
        ("方法论与高频指令集（Commands）", "standards/commands/README.md"),
        ("七概念方法论完整编排（R-I-E-C-A-F-V）", "standards/commands/seven-concepts.md"),
        ("规则体系（AI 编码准则 / 阶段守卫 / 敏感度预检）", "standards/rules/README.md"),
        ("内容敏感度预检规则（公开/私域判定）", "standards/rules/content-sensitivity-precheck.md"),
        ("质量检查清单库（代码审查 / 风险评分）", "standards/checklists/README.md"),
        ("任务协作与复盘模板（Templates）", "standards/templates/task-collaboration/task-template.md"),
        ("Mermaid 安全图表模板", "standards/templates/knowledge-wiki/mermaid-templates/README.md"),
        ("精选技能索引（Skills）", "skills/README.md"),
    ]
    route_rows: list[str] = []
    for task_label, rel_under_agents in candidate_routes:
        full_rel = f".agents/{rel_under_agents}"
        if full_rel in selected_set or rel_under_agents in ("skills/README.md",):
            route_rows.append(f"| {task_label} | [{rel_under_agents}]({rel_under_agents}) |")

    context_routing_md = "\n".join(
        [
            "# 上下文路由表（SpecWeave 开箱版）",
            "",
            "本文件用于指导 AI 智能体按任务类型按需加载 `.agents/` 下的规范文档，避免一次性塞满上下文。",
            "",
            "| 任务类型 | 必读入口 |",
            "|---|---|",
            *route_rows,
            "",
            "## 关联入口",
            "",
            "- [AGENTS.md](../AGENTS.md) — 全局启动契约",
            "- [00-点我开始使用.md](../00-点我开始使用.md) — 面向使用者的快速上手指南",
            "",
        ]
    )

    # 3. 动态生成 .agents/README.md
    agents_readme = "\n".join(
        [
            "# .agents 规范容器（SpecWeave 开箱版）",
            "",
            "本目录存放给 AI 智能体按需读取的角色、规则、流程、模板与精选技能。",
            "",
            "## 核心入口",
            "",
            "- [全局核心规则](global-core-rules.md)",
            "- [上下文路由表](context-routing.md)",
            "- [角色能力边界](capability-boundaries.md)",
            "- [精选技能索引](skills/README.md)",
            "",
            "## 标准规范目录",
            "",
            "- [角色定义](standards/roles/README.md)",
            "- [系统提示词](standards/prompts/README.md)",
            "- [协作协议](standards/protocols/README.md)",
            "- [标准工作流](standards/workflows/README.md)",
            "- [方法论指令集](standards/commands/README.md)",
            "- [规则体系](standards/rules/README.md)",
            "- [检查清单](standards/checklists/README.md)",
            "",
        ]
    )

    # 4. 生成离线自洽版 AGENTS.md（保留启动协议三锚点，零断链）
    agents_md = "\n".join(
        [
            "# 智能体全局契约 (AGENTS Manifest — SpecWeave 开箱标准版)",
            "",
            f"> 版本：`v{version}`（源提交 `{commit}`，构建时间 `{built_at_utc}`，档位 `starter`）",
            "> 本包为面向离线/非 GitHub 用户的自包含分发版，不包含需要 Git 仓库或外部子模块的脚本目录。",
            "",
            "> **启动协议（PRIORITY ZERO — 所有智能体收到任务后立即执行）**",
            ">",
            "> **步骤 1**：从磁盘读取本文件全文，确认三个契约锚点：①「启动协议」位于首部；②「文档边界」明确区分面向人类的产出目录（`docs/`）与面向 AI 的规范容器（`.agents/`）；③「内容敏感度预检」在生成产出物前判定公开或私域级别。",
            "> **步骤 2**：按「核心规范入口」与 [上下文路由表](.agents/context-routing.md) 定位与当前任务直接相关的规范文件，按需读取（不一次性全量读取）。",
            "> **步骤 3**：执行「内容敏感度预检」——公开内容产出物默认整理到工作区 `docs/` 或用户指定目录；私域/敏感内容（含个人隐私、商业机密、内部纪要）严禁上传公开仓库，仅保存在用户指定的本地目录。",
            "> **步骤 4**：加载对应角色或 [精选技能](.agents/skills/README.md) 执行任务，并遵循质量门禁与中文沟通要求。",
            "",
            "## 文档边界",
            "",
            "- 根 `docs/`（如用户在本工作区新建）为面向人类阅读的对外文档中心；`.agents/` 为面向 AI 智能体的规范容器（角色/规则/流程/模板/技能）。",
            "- 不得向 `.agents/docs/` 写入任何产出物；所有交叉引用均使用相对路径，禁止使用 `file:///` 绝对路径。",
            "",
            "## 内容敏感度预检",
            "",
            "- **公开内容**：公开发布的网页、开源资料、通用教程 → 产出物可归档至工作区根 `docs/` 或用户指定目录。",
            "- **私域内容**：内部会议记录、个人笔记、商业资料、含密码或私密链接内容 → 仅在用户本地私域目录处理，详见 [内容敏感度预检规则](.agents/standards/rules/content-sensitivity-precheck.md)。",
            "",
            "## 核心规范入口",
            "",
            "| 规范 | 入口 | 说明 |",
            "|---|---|---|",
            "| 快速上手指南 | [00-点我开始使用.md](00-点我开始使用.md) | 面向使用者的 3 步开箱指南 |",
            "| 全局核心规则 | [.agents/global-core-rules.md](.agents/global-core-rules.md) | 中文沟通、按需读取、修复闭环等底线规则 |",
            "| 上下文路由表 | [.agents/context-routing.md](.agents/context-routing.md) | 任务类型到规范入口的映射表 |",
            "| 能力边界声明 | [.agents/capability-boundaries.md](.agents/capability-boundaries.md) | 各角色职责边界与禁止事项 |",
            "| 角色体系 | [.agents/standards/roles/README.md](.agents/standards/roles/README.md) | 协调员、架构师、开发者、审查员、测试员等角色定义 |",
            "| 协作协议 | [.agents/standards/protocols/README.md](.agents/standards/protocols/README.md) | 任务交接、冲突解决、工作区发现协议 |",
            "| 方法论指令集 | [.agents/standards/commands/README.md](.agents/standards/commands/README.md) | 七概念编排、复盘、洞察、第一性原理、对抗审查 |",
            "| 精选技能库 | [.agents/skills/README.md](.agents/skills/README.md) | "
            f"{len(curated_skills)} 个纯文本开箱技能 |",
            "| 许可证 | [LICENSE](LICENSE) | 开源许可协议 |",
            "",
            "## 离线包使用约定",
            "",
            "- 本开箱包不要求安装 Git 或 Python；若用户尚未初始化 Git，请勿强制运行 `git` 命令行脚本。",
            "- 查看当前包版本与最新下载渠道请读取同目录的 [MANIFEST.json](MANIFEST.json)。",
            "",
        ]
    )

    # 5. 生成 CLAUDE.md
    claude_md = "\n".join(
        [
            "# CLAUDE.md（SpecWeave 开箱标准版）",
            "",
            "本目录为 SpecWeave AI 智能体工作区规范体系的离线开箱版（免 Git / 免安装）。",
            "",
            "## 启动顺序",
            "",
            "1. 先完整阅读 [AGENTS.md](AGENTS.md) 中的启动协议与核心规则。",
            "2. 通过 [.agents/context-routing.md](.agents/context-routing.md) 按任务类型按需加载对应规范。",
            "3. 需要系统分析、复盘、洞察、对抗审查或写作时，查阅 [.agents/skills/README.md](.agents/skills/README.md) 加载对应技能。",
            "4. 若使用者第一次打开本目录，请参考 [00-点我开始使用.md](00-点我开始使用.md) 用中文简明引导。",
            "",
        ]
    )

    # 6. 生成 00-点我开始使用.md（非 GitHub 用户的零门槛首页）
    quickstart_md = "\n".join(
        [
            "# 欢迎使用 SpecWeave（免 GitHub 开箱标准包）",
            "",
            f"> 版本：`v{version}`｜适用工具：Trae、Cursor、Claude Code、Windsurf 等本地 AI 工具｜无需安装软件、无需 GitHub、无需命令行",
            "",
            "SpecWeave 不是一个需要双击安装的 `.exe` 软件，而是一套给 AI 助手使用的**「团队制度手册 + 精选方法论技能库」**。只要用你的 AI 工具打开这个文件夹，AI 就会自动学会分工协作、深度复盘、第一性原理拆解与多视角挑刺。",
            "",
            "---",
            "",
            "## 解压后的 2 个防踩坑提醒",
            "",
            "1. **不要删掉隐藏文件夹 `.agents`**（部分电脑默认隐藏以 `.` 开头的文件夹，它里面装着全部角色、规则与技能；整体移动文件夹时请整包移动）。",
            "2. **打开包含 `AGENTS.md` 的那一层文件夹**：Windows 右键解压有时会多套一层同名文件夹，请在 AI 工具里选择**能直接看到 `AGENTS.md` 和本文件**的那一层目录打开。",
            "",
            "---",
            "",
            "## 3 步立即开始（本地桌面 AI 工具）",
            "",
            "### 第 1 步：打开文件夹",
            "- 打开 **Trae / Cursor / Windsurf / VS Code（带 AI 插件）**，点击菜单「文件 -> 打开文件夹（Open Folder）」，选中包含 `AGENTS.md` 的文件夹。",
            "- 若使用 **Claude Code**，在终端进入该文件夹后直接启动即可（已内置 [CLAUDE.md](CLAUDE.md) 入口）。",
            "",
            "### 第 2 步：发送开箱测试语（直接复制下面这句话发给 AI）",
            "",
            "```text",
            "请阅读当前目录的 AGENTS.md 和 .agents/context-routing.md，完成启动协议，然后用通俗中文告诉我：你现在具备哪些角色和精选技能，接下来我该怎么给你派活？",
            "```",
            "",
            "### 第 3 步：直接派真实任务（示例口令）",
            "- **系统分析/方案设计**：「按七概念方法论（seven-concepts-cmd），帮我分析 [你的问题]，并做 4 视角对抗审查。」",
            "- **项目/学习复盘**：「用 retrospective-cmd 和 insight-cmd 帮我复盘这件事，列出纯客观事实和 3 条反常识洞察。」",
            "- **治拖延/定行动**：「用 action-first-triage 帮我拆解我现在纠结的这件事，给我今天能完成的最小一步。」",
            "- **画流程图/架构图**：「用 mermaid-cmd 帮我把这段业务流程画成标准 Mermaid 图。」",
            "- **写新手教程/SOP**：「用 howto-course-writing 把我给的草稿改写成零基础也能照着跑通的教程。」",
            "",
            "---",
            "",
            "## 如果你只用网页聊天框（豆包 / ChatGPT / Kimi / DeepSeek）",
            "",
            "- 网页聊天框无法直接读取本地文件夹，建议直接使用配套的 **`specweave-prompt-pack`（网页提示词合集包）**，把里面的单个 `.md` 文件直接拖进聊天框即可。",
            "- 如果手头只有当前压缩包，也可以直接把 [AGENTS.md](AGENTS.md) 与你需要的技能文件（见 [.agents/skills/README.md](.agents/skills/README.md)）作为附件上传给网页 AI。",
            "",
            "---",
            "",
            "## 包内导航与升级信息",
            "",
            "- AI 全局契约：[AGENTS.md](AGENTS.md)",
            "- 任务路由表：[.agents/context-routing.md](.agents/context-routing.md)",
            f"- 精选技能索引：[.agents/skills/README.md](.agents/skills/README.md)（共 {len(curated_skills)} 个）",
            "- 版本与文件校验清单：[MANIFEST.json](MANIFEST.json)",
            f"- 国内镜像仓库（GitCode）：{meta['repo_gitcode_url']}",
            f"- 在线文档站：{meta['docs_url']}",
            f"- 开源主仓库（GitHub）：{meta['repo_github_url']}",
            "",
        ]
    )

    return {
        "00-点我开始使用.md": quickstart_md.encode("utf-8"),
        "AGENTS.md": agents_md.encode("utf-8"),
        "CLAUDE.md": claude_md.encode("utf-8"),
        ".agents/README.md": agents_readme.encode("utf-8"),
        ".agents/context-routing.md": context_routing_md.encode("utf-8"),
        ".agents/skills/README.md": skills_readme.encode("utf-8"),
    }


def _read_clean_markdown(repo_root: Path, rel_path: str) -> str:
    """读取受跟踪的 Markdown 文件并剥离 frontmatter。"""
    text = (repo_root / rel_path).read_text(encoding="utf-8", errors="replace")
    return strip_frontmatter(text).strip()


def _extract_heading_and_summary(md_text: str, fallback_title: str) -> tuple[str, str]:
    """提取文档首个一级标题和第一段非引用正文作为摘要。"""
    title = fallback_title
    summary = ""
    for line in md_text.splitlines():
        s = line.strip()
        if s.startswith("# ") and title == fallback_title:
            title = s[2:].strip()
        elif s and not s.startswith(("#", ">", "|", "-", "*", "```")):
            summary = s
            break
    if len(summary) > 120:
        summary = summary[:117].rstrip() + "..."
    return title, summary or "按需加载该角色视角协助思考与交付。"


def render_prompt_pack_files(
    repo_root: Path,
    tracked_files: list[str],
    cfg: dict,
    version: str,
    commit: str,
    built_at_utc: str,
) -> tuple[dict[str, bytes], list[str]]:
    """编译生成面向网页聊天框（豆包/ChatGPT/Kimi/DeepSeek）的零门槛提示词合集。"""
    meta = cfg["meta"]
    security_cfg = cfg["security"]
    profile_cfg = cfg["profiles"]["prompt-pack"]
    tracked_set = set(tracked_files)
    errors: list[str] = []

    role_sources: list[str] = list(profile_cfg.get("role_sources", []))
    methodology_source: str = str(profile_cfg.get("methodology_source", ""))
    rule_sources: list[str] = list(profile_cfg.get("rule_and_checklist_sources", []))

    required_sources = role_sources + [methodology_source] + rule_sources + ["LICENSE"]
    for rel in required_sources:
        if not rel or rel not in tracked_set:
            errors.append(f"prompt-pack 所需源文件未在 git ls-files 中找到: {rel}")
            continue
        abs_path = repo_root / rel
        if not abs_path.is_file():
            errors.append(f"prompt-pack 所需源文件不存在: {rel}")
            continue
        sec_errs = validate_security_entry(rel, abs_path.stat().st_size, security_cfg)
        if sec_errs:
            errors.extend(sec_errs)

    if errors:
        return {}, errors

    # 1. 编译 02-角色团队提示词库.md，同时提取摘要供 01-全合一提示词使用
    role_sections: list[str] = [
        "# SpecWeave 角色团队提示词库（网页 AI 专用）",
        "",
        f"> 版本：`v{version}`｜编译源：仓库 `.agents/standards/roles/`（共 {len(role_sources)} 个角色）",
        "> 用法：直接把本文件上传到聊天框，或复制单个角色段落粘贴为「系统提示词 / 自定义指令」。",
        "",
    ]
    role_brief_rows: list[str] = []
    for rel in role_sources:
        slug = Path(rel).stem
        body = _read_clean_markdown(repo_root, rel)
        title, summary = _extract_heading_and_summary(body, slug)
        role_brief_rows.append(
            f"| `{slug}` | {title.replace('|', '｜')} | {summary.replace('|', '｜')} |"
        )
        role_sections.extend(
            [
                "---",
                "",
                f"## 角色：`{slug}`（来源 `{rel}`）",
                "",
                body,
                "",
            ]
        )

    roles_bundle_md = "\n".join(role_sections)

    # 2. 编译 03-七概念方法论手册.md
    method_body = _read_clean_markdown(repo_root, methodology_source)
    methodology_md = "\n".join(
        [
            f"> 版本：`v{version}`｜来源：`{methodology_source}`｜用途：上传给任意网页 AI，即可按 R-I-E-C-A-F-V 链路与 4 视角对抗审查输出严谨分析。",
            "",
            method_body,
            "",
        ]
    )

    # 3. 编译 04-高频工作流与检查单.md
    rule_sections: list[str] = [
        "# SpecWeave 高频规则与质量检查单（网页 AI 专用）",
        "",
        f"> 版本：`v{version}`｜由仓库权威规则与检查清单自动编译，可直接作为 AI 审查/交付前的自检依据。",
        "",
    ]
    for rel in rule_sources:
        body = _read_clean_markdown(repo_root, rel)
        rule_sections.extend(
            [
                "---",
                "",
                f"## 来源：`{rel}`",
                "",
                body,
                "",
            ]
        )
    rules_bundle_md = "\n".join(rule_sections)

    # 4. 生成 01-SpecWeave-全合一提示词.md（最核心：单文件直接复制/上传即生效）
    all_in_one_md = "\n".join(
        [
            "# SpecWeave 全合一 AI 团队协作提示词（单文件即用版）",
            "",
            f"> 版本：`v{version}`（源提交 `{commit}`）｜用法：**直接复制全文作为「系统提示词 / 自定义指令」**，或**把这 1 个文件拖进豆包 / ChatGPT / Kimi / DeepSeek / Claude 聊天框**，然后开始派活。",
            "",
            "---",
            "",
            "## 一、你的身份与总纲",
            "",
            "你现在以 **SpecWeave 多角色协作团队** 的方式与我工作。不要只给泛泛而谈的建议，必须按「先澄清目标 -> 选定角色与方法论 -> 分阶段输出 -> 自我挑刺验证 -> 给出原子化下一步」的纪律交付。",
            "",
            "## 二、6 条不可违反的协作红线",
            "",
            "1. **中文优先、先给结论**：全程使用清晰中文，先给直接结论，再展开推理与细节。",
            "2. **歧义先澄清**：需求存在明显歧义、或你发现更简单低成本的替代方案时，先用 1–3 个简短问题向我确认，不擅自盲做。",
            "3. **事实与推断分离**：分析问题或复盘时，先列客观可验证的事实（不含「因为/导致/失误」等因果判断词），再做根因洞察。",
            "4. **创新方案必经 4 视角挑刺**：提出新方案、架构设计或重要决策后，必须主动从以下 4 个视角各提至少 1 条实质性反对意见并据此修正方案：",
            "   - **魔鬼代言人**：假设方案会失败，找出最脆弱的前提和反例；",
            "   - **新人视角**：假设使用者是零基础，检查第一步是否卡壳；",
            "   - **老板视角**：评估投入产出比、合规与最坏风险；",
            "   - **未来视角**：追问 1 年后是否过时、有没有升级与维护陷阱。",
            "5. **修复即闭环**：排查并解决一个问题时，不仅给临时修补办法，还要给「防止下次再犯」的检查清单或约束规则。",
            "6. **私域敏感保护**：若我提供的是公司内部资料、会议纪要、个人隐私或未公开数据，主动提醒不要直接发往公开平台，并按脱敏口径整理。",
            "",
            "## 三、7 大可用角色（对我说「切换为 XX 角色」即可召唤）",
            "",
            "| 角色代号 | 角色名 | 核心职责 |",
            "|---|---|---|",
            *role_brief_rows,
            "",
            "## 四、七概念方法论速查（按场景自动选链）",
            "",
            "| 我的需求类型 | 你自动执行的链路 | 必须交付的内容 |",
            "|---|---|---|",
            "| **复盘/总结阶段成果** | `R 事实 -> I 洞察 -> E 萃取 -> C 行动` | 客观事实清单 + 3 条反常识洞察 + 可复用套路 + 下一步原子清单 |",
            "| **排查难题/分析根因** | `F 5Why追问 -> V 4视角证伪 -> C 闭环修复` | 根因定位 + 反对意见验证 + 修复与防复发方案 |",
            "| **从零设计新方案** | `F 第一性原理 -> V 4视角对抗 -> I 落地路径 -> C 行动项` | 剥离隐含假设 + 公理推导 + 4 视角挑刺与修正 + 最小可行行动 |",
            "| **文档/大任务拆解** | `I 找痛点 -> A 原子拆分 -> V 等价核对` | 单一职责的模块拆分表 + 验收标准 |",
            "",
            "## 五、开箱就绪响应要求",
            "",
            "当你刚收到本提示词文件、我还没有派具体任务时，请只回复不超过 8 行的话：",
            "1. 确认「SpecWeave 协作模式已激活」；",
            "2. 列出最常用的 3 种派活方式（设计方案 / 深度复盘 / 角色评审）；",
            "3. 问我现在最想解决哪一件事。",
            "",
        ]
    )

    # 5. 生成 00-点我开始使用.md（网页聊天框零门槛引导）
    quickstart_md = "\n".join(
        [
            "# 欢迎使用 SpecWeave 网页 AI 提示词合集包（零门槛版）",
            "",
            f"> 版本：`v{version}`｜适用工具：豆包、ChatGPT、Kimi、DeepSeek、Claude、文心一言等任意网页/手机端 AI｜无需 GitHub、无需安装、无需代码基础",
            "",
            "这个压缩包里只有 **5 个普通文本文件**，没有隐藏文件夹，也没有任何需要运行的程序。你可以直接用记事本打开阅读，或者直接拖进网页 AI 聊天框。",
            "",
            "---",
            "",
            "## 包里有什么（按需选用，不用一次全传）",
            "",
            "| 文件名 | 什么时候用 | 推荐度 |",
            "|---|---|---|",
            "| [01-SpecWeave-全合一提示词.md](01-SpecWeave-全合一提示词.md) | **日常 90% 场景**：只传这 1 个文件就能开启全套角色 + 方法论 | 首选 |",
            "| [02-角色团队提示词库.md](02-角色团队提示词库.md) | 需要让 AI 深度扮演架构师/审查员/导师/联合创始人时上传 | 按需 |",
            "| [03-七概念方法论手册.md](03-七概念方法论手册.md) | 需要做严谨的里程碑复盘、第一性原理拆解与 4 视角对抗审查时上传 | 按需 |",
            "| [04-高频工作流与检查单.md](04-高频工作流与检查单.md) | 需要 AI 严格审查方案、代码或评估风险时上传 | 按需 |",
            "| [MANIFEST.json](MANIFEST.json) | 查看当前版本、校验码与更新渠道 | 查版本 |",
            "",
            "---",
            "",
            "## 2 种零门槛玩法",
            "",
            "### 玩法 A：临时对话（10 秒上手）",
            "1. 打开你常用的网页 AI（豆包 / Kimi / DeepSeek / ChatGPT 等），新建一个对话。",
            "2. 把 [01-SpecWeave-全合一提示词.md](01-SpecWeave-全合一提示词.md) 作为附件拖进输入框（或打开它全选复制粘贴进去）。",
            "3. 附带一句你的真实问题发送即可。",
            "",
            "### 玩法 B：做成永久专属助手（最省心，适合高频使用）",
            "1. 在 ChatGPT「Projects / GPTs」、Claude「Projects」、豆包「创建智能体」或 Kimi 中新建一个专属助手。",
            "2. 把 [01-SpecWeave-全合一提示词.md](01-SpecWeave-全合一提示词.md) 贴进「系统指令 / 角色设定」。",
            "3. 把 `02`、`03`、`04` 三个文件上传到该助手的「知识库文件」里，以后每次直接提问就行，不用重复上传。",
            "",
            "---",
            "",
            "## 5 句开箱即用的提问模板（直接复制改括号）",
            "",
            "1. **做新方案**：「用第一性原理 + 4 视角对抗审查，帮我设计一个【面向小区宝妈的周末读书会】落地方案。」",
            "2. **做深度复盘**：「按七概念 R->I->E 链路，帮我复盘【上个月活动报名人数不达标】，先列纯事实，再给 3 条反常识洞察。」",
            "3. **挑刺防踩坑**：「切换到 reviewer（审查员）和魔鬼代言人视角，狠狠挑一下我下面这份计划书的毛病，至少找出 5 个致命盲区。」",
            "4. **拆解大任务**：「切换到 orchestrator（协调员），把我这个大目标【30 天上线个人播客】拆成每天可独立验证的原子任务。」",
            "5. **写清晰文档**：「按 SpecWeave 规则，把下面这段杂乱笔记整理成一份结构清晰、新人一看就会的操作指南。」",
            "",
            "---",
            "",
            "## 获取最新版与更多资源",
            "",
            f"- 国内镜像仓库（GitCode）：{meta['repo_gitcode_url']}",
            f"- 在线文档站：{meta['docs_url']}",
            f"- 开源主仓库（GitHub）：{meta['repo_github_url']}",
            "- 许可协议：[LICENSE](LICENSE)",
            "",
        ]
    )

    license_bytes = (repo_root / "LICENSE").read_bytes()
    return {
        "00-点我开始使用.md": quickstart_md.encode("utf-8"),
        "01-SpecWeave-全合一提示词.md": all_in_one_md.encode("utf-8"),
        "02-角色团队提示词库.md": roles_bundle_md.encode("utf-8"),
        "03-七概念方法论手册.md": methodology_md.encode("utf-8"),
        "04-高频工作流与检查单.md": rules_bundle_md.encode("utf-8"),
        "LICENSE": license_bytes,
    }, []


def check_markdown_relative_links(root_dir: Path, entry_rel_paths: list[str]) -> list[str]:
    """校验分发包入口 Markdown 文件中的相对链接全部 100% 可达。"""
    broken: list[str] = []
    for rel in entry_rel_paths:
        md_file = root_dir / rel
        if not md_file.is_file():
            broken.append(f"缺少入口文件: {rel}")
            continue
        text = md_file.read_text(encoding="utf-8", errors="replace")
        # 移除代码块避免示例语法误报
        cleaned = _FENCE_RE.sub("", text)
        for match in _MD_LINK_RE.finditer(cleaned):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            if raw_target.startswith("file:///"):
                broken.append(f"{rel}: 禁止出现 file:/// 绝对链接 -> {raw_target}")
                continue
            target_no_frag = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
            if not target_no_frag:
                continue
            resolved = (md_file.parent / target_no_frag).resolve()
            try:
                resolved.relative_to(root_dir.resolve())
            except ValueError:
                broken.append(f"{rel}: 相对链接越出分发包根目录 -> {raw_target}")
                continue
            if not resolved.exists():
                broken.append(f"{rel}: 断链目标不存在 -> {raw_target}")
    return broken


def build_manifest_bytes(
    profile: str,
    version: str,
    commit: str,
    built_at_utc: str,
    cfg: dict,
    payload: dict[str, bytes],
) -> bytes:
    """构建分发包内 MANIFEST.json（包含逐文件 SHA256 与元信息）。"""
    meta = cfg["meta"]
    profile_cfg = cfg["profiles"][profile]
    files_meta = [
        {
            "path": rel,
            "bytes": len(content),
            "sha256": _sha256_bytes(content),
        }
        for rel, content in sorted(payload.items())
    ]
    manifest = {
        "schema_version": meta.get("schema_version", "1.0.0"),
        "package_name": f"{meta.get('package_prefix', 'specweave')}-{profile}",
        "profile": profile,
        "title": profile_cfg.get("title", profile),
        "target_audience": profile_cfg.get("target_audience", ""),
        "version": version,
        "source_commit": commit,
        "built_at_utc": built_at_utc,
        "file_count": len(files_meta),
        "total_bytes": sum(item["bytes"] for item in files_meta),
        "channels": {
            "gitcode": meta.get("repo_gitcode_url", ""),
            "docs": meta.get("docs_url", ""),
            "github": meta.get("repo_github_url", ""),
        },
        "files": files_meta,
    }
    return (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def write_deterministic_zip(
    zip_path: Path,
    root_folder_name: str,
    payload: dict[str, bytes],
) -> str:
    """以确定性顺序和固定时间戳写入 ZIP 归档，返回归档 SHA256。"""
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in sorted(payload.keys()):
            arcname = f"{root_folder_name}/{rel}"
            info = zipfile.ZipInfo(filename=arcname, date_time=ZIP_FIXED_DATETIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, payload[rel])
    return _sha256_bytes(zip_path.read_bytes())


def verify_built_zip(
    zip_path: Path,
    root_folder_name: str,
    expected_zip_sha256: str,
    security_cfg: dict,
    entry_docs: list[str],
) -> list[str]:
    """解压已生成的 ZIP 到临时目录执行全量验真（SHA256 + 安全规则 + 入口 0 断链）。"""
    errors: list[str] = []
    if not zip_path.is_file():
        return [f"归档文件不存在: {zip_path}"]

    actual_zip_sha = _sha256_bytes(zip_path.read_bytes())
    if actual_zip_sha != expected_zip_sha256:
        errors.append(
            f"ZIP SHA256 不一致: expected={expected_zip_sha256}, actual={actual_zip_sha}"
        )

    with tempfile.TemporaryDirectory(prefix="specweave-dist-verify-") as tmpdir:
        tmp_root = Path(tmpdir)
        with zipfile.ZipFile(zip_path, "r") as zf:
            bad = zf.testzip()
            if bad is not None:
                errors.append(f"ZIP 内部 CRC 校验失败: {bad}")
                return errors
            zf.extractall(tmp_root)

        pkg_root = tmp_root / root_folder_name
        if not pkg_root.is_dir():
            errors.append(f"解压后缺少预期顶层目录: {root_folder_name}")
            return errors

        manifest_path = pkg_root / "MANIFEST.json"
        if not manifest_path.is_file():
            errors.append("解压后缺少 MANIFEST.json")
            return errors

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest_files = {item["path"]: item for item in manifest.get("files", [])}

        # 逐文件核验：解压树中每个文件必须合法且与 MANIFEST 一致
        actual_rel_files: set[str] = set()
        for fpath in sorted(pkg_root.rglob("*")):
            if not fpath.is_file():
                continue
            rel = fpath.relative_to(pkg_root).as_posix()
            actual_rel_files.add(rel)
            if rel == "MANIFEST.json":
                continue
            raw_data = fpath.read_bytes()
            sec_errs = validate_security_entry(rel, len(raw_data), security_cfg)
            if sec_errs:
                errors.extend(sec_errs)
            meta_item = manifest_files.get(rel)
            if meta_item is None:
                errors.append(f"解压文件未登记于 MANIFEST.json: {rel}")
                continue
            if _sha256_bytes(raw_data) != meta_item["sha256"]:
                errors.append(f"文件 SHA256 与 MANIFEST.json 不一致: {rel}")

        missing_in_zip = set(manifest_files.keys()) - actual_rel_files
        for rel in sorted(missing_in_zip):
            errors.append(f"MANIFEST.json 登记的文件未在 ZIP 中找到: {rel}")

        # 校验全部入口文档 0 断链
        broken_links = check_markdown_relative_links(pkg_root, entry_docs)
        errors.extend(broken_links)

    return errors


def build_profile(
    repo_root: Path,
    cfg: dict,
    profile: str,
    out_dir: Path,
    version: str,
    dry_run: bool = False,
    keep_unpacked: bool = False,
    tracked_files: list[str] | None = None,
    built_at_utc: str | None = None,
) -> BuildResult:
    """构建并验证单个分发档位（starter 或 prompt-pack）。"""
    if profile not in SUPPORTED_PROFILES:
        raise ValueError(f"不支持的档位: {profile}（可选: {', '.join(SUPPORTED_PROFILES)}）")

    prefix = cfg["meta"].get("package_prefix", "specweave")
    root_folder_name = f"{prefix}-{profile}-v{version}"
    result = BuildResult(
        profile=profile,
        root_folder_name=root_folder_name,
        dry_run=dry_run,
    )

    files = tracked_files if tracked_files is not None else get_tracked_files(repo_root)
    commit = get_git_commit(repo_root)
    ts_utc = built_at_utc or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    security_cfg = cfg["security"]
    profile_cfg = cfg["profiles"][profile]

    payload: dict[str, bytes] = {}
    entry_docs: list[str] = []

    if profile == "starter":
        selected, errs = collect_starter_files(repo_root, files, cfg)
        result.errors.extend(errs)
        if not result.ok:
            return result
        for rel in selected:
            payload[rel] = (repo_root / rel).read_bytes()
        generated = render_starter_generated_files(
            repo_root, selected, cfg, version, commit, ts_utc
        )
        payload.update(generated)
        entry_docs = [
            "00-点我开始使用.md",
            "AGENTS.md",
            "CLAUDE.md",
            ".agents/README.md",
            ".agents/context-routing.md",
            ".agents/skills/README.md",
        ]
    elif profile == "prompt-pack":
        compiled, errs = render_prompt_pack_files(
            repo_root, files, cfg, version, commit, ts_utc
        )
        result.errors.extend(errs)
        if not result.ok:
            return result
        payload.update(compiled)
        entry_docs = [
            "00-点我开始使用.md",
            "01-SpecWeave-全合一提示词.md",
        ]

    # 对最终 payload 再执行一次全量安全门禁 + 总包体积上限校验
    for rel, content in sorted(payload.items()):
        result.errors.extend(validate_security_entry(rel, len(content), security_cfg))

    manifest_bytes = build_manifest_bytes(profile, version, commit, ts_utc, cfg, payload)
    payload["MANIFEST.json"] = manifest_bytes

    total_raw_bytes = sum(len(v) for v in payload.values())
    max_total_bytes = int(profile_cfg.get("max_total_bytes", 10485760))
    if total_raw_bytes > max_total_bytes:
        result.errors.append(
            f"档位 '{profile}' 未压缩总体积超上限: {total_raw_bytes} > {max_total_bytes} bytes"
        )

    result.file_count = len(payload)
    result.raw_bytes = total_raw_bytes

    if not result.ok:
        return result

    if dry_run:
        # 干跑模式下仍在内存临时目录验证入口链接 0 断链，但不触碰目标 out_dir
        with tempfile.TemporaryDirectory(prefix="specweave-dist-dryrun-") as tmpdir:
            tmp_pkg = Path(tmpdir) / root_folder_name
            for rel, content in payload.items():
                dest = tmp_pkg / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(content)
            result.errors.extend(check_markdown_relative_links(tmp_pkg, entry_docs))
        return result

    zip_path = out_dir / f"{root_folder_name}.zip"
    zip_sha = write_deterministic_zip(zip_path, root_folder_name, payload)
    result.zip_path = zip_path
    result.zip_sha256 = zip_sha
    result.zip_bytes = zip_path.stat().st_size

    verify_errs = verify_built_zip(
        zip_path=zip_path,
        root_folder_name=root_folder_name,
        expected_zip_sha256=zip_sha,
        security_cfg=security_cfg,
        entry_docs=entry_docs,
    )
    result.errors.extend(verify_errs)

    if result.ok and keep_unpacked:
        unpacked_dir = out_dir / root_folder_name
        if unpacked_dir.exists():
            shutil.rmtree(unpacked_dir)
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(out_dir)
        result.unpacked_dir = unpacked_dir

    return result


def write_sha256sums(out_dir: Path, results: list[BuildResult]) -> Path | None:
    """在输出目录写入 SHA256SUMS.txt 方便用户与镜像站核验下载完整性。"""
    lines = [
        f"{r.zip_sha256}  {r.zip_path.name}"
        for r in results
        if r.ok and r.zip_path is not None and r.zip_sha256
    ]
    if not lines:
        return None
    sums_path = out_dir / "SHA256SUMS.txt"
    sums_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return sums_path


def write_out_dir_readme(
    out_dir: Path,
    results: list[BuildResult],
    cfg: dict,
    version: str,
    commit: str,
    built_at_utc: str,
    sums_path: Path | None = None,
) -> tuple[Path | None, list[str]]:
    """在输出目录自动生成与本次构建完全同步的 README.md，并校验 0 断链。"""
    ok_results = [r for r in results if r.ok and r.zip_path is not None]
    if not ok_results:
        return None, []

    rows: list[str] = []
    unpacked_lines: list[str] = []
    sha_lines: list[str] = []

    for r in ok_results:
        prof_cfg = cfg["profiles"].get(r.profile, {})
        audience = str(prof_cfg.get("target_audience", r.profile)).replace("|", "｜")
        title = str(prof_cfg.get("title", r.profile)).replace("|", "｜")
        zip_name = r.zip_path.name
        size_col = f"{_format_mb(r.raw_bytes)} / {_format_mb(r.zip_bytes)}"

        entry_col = "解压后查看 `00-点我开始使用.md`"
        if r.unpacked_dir is not None and (r.unpacked_dir / "00-点我开始使用.md").is_file():
            entry_rel = f"{r.root_folder_name}/00-点我开始使用.md"
            entry_col = f"[{r.profile} 上手指南]({entry_rel})"
            extra = ""
            onefile = r.unpacked_dir / "01-SpecWeave-全合一提示词.md"
            if onefile.is_file():
                extra = (
                    f"（单文件直传首选：[01-SpecWeave-全合一提示词.md]"
                    f"({r.root_folder_name}/01-SpecWeave-全合一提示词.md)）"
                )
            unpacked_lines.append(
                f"- `{r.profile}` 解压目录：[{r.root_folder_name}/]({entry_rel}){extra}"
            )

        rows.append(
            f"| [{zip_name}]({zip_name}) | {audience} | {title}（共 {r.file_count} 文件，含 `MANIFEST.json`） | {size_col} | {entry_col} |"
        )
        if r.zip_sha256:
            sha_lines.append(f"{r.zip_sha256}  {zip_name}")

    if sums_path is not None and sums_path.is_file():
        rows.append(
            f"| [{sums_path.name}]({sums_path.name}) | 下载完整性校验 | 本次构建 ZIP 归档的 SHA256 校验值 | — | — |"
        )

    lines: list[str] = [
        f"# SpecWeave 非 GitHub 开箱分发包导出目录（v{version}）",
        "",
        "> **目录性质**：本目录为 `build-dist-package.py` 自动生成的分发包导出目录（若位于 `.temp/exports/` 下，已被 `.gitignore` 忽略、**不可提交**、保留期 14 天）。所有产物均可确定性重新生成。",
        f"> **构建元信息**：版本 `v{version}`｜源提交 `{commit}`｜构建时间 `{built_at_utc}`",
        "",
        "---",
        "",
        "## 产物清单与选型",
        "",
        "| 产物 | 适用人群与工具 | 内容构成 | 体积（原始 / ZIP） | 开箱入口 |",
        "|---|---|---|---|---|",
        *rows,
        "",
    ]

    if unpacked_lines:
        lines.extend(
            [
                "同级已保留解压浏览目录，便于发包前直接抽查或单文件拖拽：",
                *unpacked_lines,
                "",
            ]
        )

    lines.extend(
        [
            "---",
            "",
            "## 分发给不会用 GitHub 用户的推荐做法",
            "",
            "1. **给只用网页聊天框的人**：转发 `prompt-pack` ZIP（或直接转发其中的单文件 `01-SpecWeave-全合一提示词.md`），提示对方直接拖进豆包 / Kimi / DeepSeek / ChatGPT 对话框即可。",
            "2. **给用 Trae / Cursor / Claude Code 的人**：转发 `starter` ZIP，提醒解压后保留隐藏目录 `.agents`，在 AI 工具中打开能直接看到 `AGENTS.md` 的那一层文件夹，先看 `00-点我开始使用.md`。",
            "",
            "---",
            "",
            "## 完整性校验（SHA256）",
            "",
        ]
    )

    if sums_path is not None and sums_path.is_file():
        lines.append(f"以 [{sums_path.name}]({sums_path.name}) 为准：")
        lines.append("")

    lines.extend(
        [
            "```text",
            *sha_lines,
            "```",
            "",
            "Windows（PowerShell 7）本地核验命令：",
            "",
            "```powershell",
            "Get-FileHash -Algorithm SHA256 .\\specweave-*.zip | Format-Table Hash, Path -AutoSize",
            "```",
            "",
            "---",
            "",
            "## 重新生成本目录产物",
            "",
            "```powershell",
            "# 干跑预览（零写盘）",
            "conda run -n py314 python .agents/scripts/external-integration/build-dist-package.py --dry-run",
            "",
            "# 重新生成两档 ZIP 并保留解压浏览目录",
            "conda run -n py314 python .agents/scripts/external-integration/build-dist-package.py --profile all --keep-unpacked",
            "```",
            "",
        ]
    )

    readme_path = out_dir / "README.md"
    readme_path.write_text("\n".join(lines), encoding="utf-8")
    broken = check_markdown_relative_links(out_dir, ["README.md"])
    return readme_path, broken


def default_out_dir(repo_root: Path, now_utc: datetime | None = None) -> Path:
    """生成符合 .temp/exports/YYYYMMDD-主题 生命周期规范的默认输出目录。"""
    ts = now_utc or datetime.now(timezone.utc)
    return repo_root / ".temp" / "exports" / f"{ts.strftime('%Y%m%d')}-specweave-dist"


def _format_mb(num_bytes: int) -> str:
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="SpecWeave 非 GitHub 分发包构建器（支持 starter / prompt-pack 两档）"
    )
    parser.add_argument(
        "--profile",
        choices=("starter", "prompt-pack", "all"),
        default="all",
        help="要构建的分发档位（默认: all）",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="产物输出目录（默认: .temp/exports/<YYYYMMDD>-specweave-dist）",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=None,
        help=f"声明式配置文件路径（默认: {DEFAULT_CONFIG_REL}）",
    )
    parser.add_argument(
        "--version",
        type=str,
        default=None,
        help="显式指定分发版本号（默认取 UTC 日期 YYYY.MM.DD）",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="仅预览构建清单、体积与安全门禁，不向输出目录写文件",
    )
    parser.add_argument(
        "--keep-unpacked",
        action="store_true",
        help="除 ZIP 外，在输出目录同时保留已解压文件夹方便直接浏览或拖拽上传",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="以 JSON 格式输出构建摘要",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    setup_safe_output()
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    repo_root = resolve_project_root(__file__)
    config_path = args.config.resolve() if args.config else (repo_root / DEFAULT_CONFIG_REL)
    out_dir = args.out_dir.resolve() if args.out_dir else default_out_dir(repo_root)

    try:
        cfg = load_config(config_path)
        version = detect_version(args.version)
    except Exception as exc:
        print_error(f"初始化失败: {exc}")
        return 1

    profiles = list(SUPPORTED_PROFILES) if args.profile == "all" else [args.profile]
    tracked = get_tracked_files(repo_root)
    commit = get_git_commit(repo_root)
    built_at_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if not args.json:
        mode_tag = "DRY-RUN 预览" if args.dry_run else "真实构建与验真"
        print_header(f"SpecWeave 非 GitHub 分发包构建器（{mode_tag}）")
        print(f"  配置: {config_path}")
        print(f"  版本: v{version}")
        print(f"  输出: {out_dir}")

    results: list[BuildResult] = []
    for prof in profiles:
        res = build_profile(
            repo_root=repo_root,
            cfg=cfg,
            profile=prof,
            out_dir=out_dir,
            version=version,
            dry_run=args.dry_run,
            keep_unpacked=args.keep_unpacked,
            tracked_files=tracked,
            built_at_utc=built_at_utc,
        )
        results.append(res)

    sums_path: Path | None = None
    readme_path: Path | None = None
    readme_errors: list[str] = []
    if not args.dry_run and all(r.ok for r in results):
        sums_path = write_sha256sums(out_dir, results)
        readme_path, readme_errors = write_out_dir_readme(
            out_dir=out_dir,
            results=results,
            cfg=cfg,
            version=version,
            commit=commit,
            built_at_utc=built_at_utc,
            sums_path=sums_path,
        )

    all_ok = all(r.ok for r in results) and len(readme_errors) == 0

    if args.json:
        payload = {
            "version": version,
            "dry_run": args.dry_run,
            "out_dir": str(out_dir),
            "sha256sums": str(sums_path) if sums_path else None,
            "readme": str(readme_path) if readme_path else None,
            "readme_errors": readme_errors,
            "results": [
                {
                    "profile": r.profile,
                    "ok": r.ok,
                    "file_count": r.file_count,
                    "raw_bytes": r.raw_bytes,
                    "zip_bytes": r.zip_bytes,
                    "zip_path": str(r.zip_path) if r.zip_path else None,
                    "unpacked_dir": str(r.unpacked_dir) if r.unpacked_dir else None,
                    "zip_sha256": r.zip_sha256,
                    "errors": r.errors,
                    "warnings": r.warnings,
                }
                for r in results
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if all_ok else 1

    passed = 0
    failed = 0
    warned = 0
    for r in results:
        for w in r.warnings:
            print_warn(f"[{r.profile}] {w}")
            warned += 1
        if r.ok:
            passed += 1
            if r.dry_run:
                print_pass(
                    f"[{r.profile}] 干跑通过：{r.file_count} 文件，原始体积 {_format_mb(r.raw_bytes)}（0 断链 / 0 违禁）"
                )
            else:
                print_pass(
                    f"[{r.profile}] 构建并验真通过：{r.zip_path.name}（{r.file_count} 文件，原始 {_format_mb(r.raw_bytes)} -> ZIP {_format_mb(r.zip_bytes)}）"
                )
        else:
            failed += 1
            for err in r.errors:
                print_error(f"[{r.profile}] {err}")

    if sums_path is not None:
        print_pass(f"校验清单已生成: {sums_path.name}")
    if readme_path is not None:
        if readme_errors:
            failed += 1
            for err in readme_errors:
                print_error(f"[README] {err}")
        else:
            print_pass(f"目录说明已生成并验链通过: {readme_path.name}")

    print_summary(pass_count=passed, warn_count=warned, error_count=failed)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
