"""SpecWeave Bridge 插件常量定义。"""

PLUGIN_NAME = "specweave-bridge"
PLUGIN_VERSION = "0.2.1"
SPECWEAVE_SIGNATURE_KEYWORD = "启动协议"
AGENTS_MD_FILENAME = "AGENTS.md"
SUBREGIONS = ("apps", "projects", "vendor")
SKILLS_DIR_NAME = "skills"
SCRIPTS_DIR_NAME = "scripts"
AGENTS_DIR_NAME = ".agents"

# 工作区识别信号名（detector.detect_workspace_signal 返回值）
SIGNAL_AGENTS_MD = "agents_md"    # 主信号：AGENTS.md 存在且含「启动协议」关键词
SIGNAL_AGENTS_DIR = "agents_dir"  # 兼容信号：.agents/ 存在且含特征子目录

# 兼容信号特征子目录（须全部存在才视为 SpecWeave 兼容工作区）。
# 参照 .agents/protocols/workspace-discovery.md 五步发现流程步骤 3，但刻意更严格：
# 仅 roles/ 或仅 skills/ 不判定——排除通用技能管理器目录（如仅含 skills/ 的
# ~/.agents/），避免用户主目录被误判为兼容工作区、污染所有非 SpecWeave 会话。
AGENTS_DIR_REQUIRED_SUBDIRS = ("skills",)
# roles 有两种受支持布局：旧工作区的 roles/，以及本仓物理分组后的 standards/roles/。
AGENTS_ROLES_CANDIDATE_SUBDIRS = ("roles", "standards/roles")

# 路由表（任务关键词 → 规范文件相对路径）。
# 2026-10-21 对齐仓库实名修正 17 处漂移：命令文件无 -cmd.md 后缀；技能路由
# 指向 *-cmd/SKILL.md 目录门面；硬编码治理/数据安全/阶段守卫/应用生命周期
# 对齐 context-routing.md 实际入口。存在性由
# .agents/scripts/tests/specs/test_specweave_bridge_detector.py::TestRoutesIntegrity 守护。
ROUTES = {
    "skill创建": ".agents/skills/README.md",
    "skill调试": ".agents/skills/README.md",
    "内容敏感度预检": ".agents/standards/rules/content-sensitivity-precheck.md",
    "角色定义": ".agents/standards/roles/README.md",
    "复盘": ".agents/standards/commands/retrospective.md",
    "洞察": ".agents/standards/commands/insight.md",
    "七概念": ".agents/standards/commands/seven-concepts.md",
    "CI检查": ".agents/skills/ci-check-cmd/SKILL.md",
    "链接检查": ".agents/skills/link-check-cmd/SKILL.md",
    "原子化": ".agents/standards/commands/atomization.md",
    "原子提交": ".agents/standards/commands/atomic-commit.md",
    "Mermaid": ".agents/standards/commands/mermaid.md",
    "知识沉淀": ".agents/standards/commands/extraction.md",
    "文档生成": ".agents/skills/docgen-cmd/SKILL.md",
    "重复代码检测": ".agents/skills/check-duplication-cmd/SKILL.md",
    "vendor协同": ".agents/VENDOR-INTEGRATION.md",
    "硬编码治理": ".agents/standards/rules/README.md",
    "数据安全": ".agents/standards/rules/data-security/README.md",
    "阶段守卫": ".agents/standards/rules/stage-guardrails.md",
    "功能开发": ".agents/standards/workflows/feature-development.md",
    "代码审查": ".agents/standards/workflows/code-review.md",
    "测试流程": ".agents/standards/workflows/testing.md",
    "上下文路由": ".agents/context-routing.md",
    "全局核心规则": ".agents/global-core-rules.md",
    "能力注册中心": ".agents/capability-registry.md",
    "工作区发现": ".agents/standards/protocols/workspace-discovery.md",
    "提示词自举": ".agents/standards/protocols/prompt-bootstrap.md",
    "导出报告": ".agents/standards/commands/export-report.md",
    "Token优化": ".agents/standards/commands/token-optimize.md",
    "应用生命周期": ".agents/standards/protocols/app-development-workflow.md",
}
