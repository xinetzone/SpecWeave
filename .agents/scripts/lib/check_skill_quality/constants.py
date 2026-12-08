# 版本校验：相对导入共享库（depth=1）
from ..python310_version_check import enforce_python310

enforce_python310()

import re

SKILLS_DIR = ".agents/skills"
MAX_SKILL_LINES = 500
MIN_DESCRIPTION_LENGTH = 50
RECOMMENDED_DESCRIPTION_LENGTH = 150

FRONTMATTER_REQUIRED_FIELDS = {"name", "description"}
FRONTMATTER_RECOMMENDED_FIELDS = {"version", "argument-hint", "user-invocable", "paths"}

OPEN_STANDARD_ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
OPEN_STANDARD_MAX_NAME_LENGTH = 64
OPEN_STANDARD_MAX_DESCRIPTION_LENGTH = 1024
OPEN_STANDARD_MIN_DESCRIPTION_LENGTH_FOR_STANDARD = 20
OPEN_STANDARD_OPTIONAL_DIRS = ["scripts", "references", "assets", "evals"]

MANDATORY_TRIGGER_PHRASES = ["必须使用", "Use this skill", "必须", "MUST use"]
WRITE_OPERATION_KEYWORDS = ["编辑", "创建", "删除", "发布", "更新", "写", "edit", "create", "delete", "post", "update", "write"]
DRY_RUN_KEYWORDS = ["dry-run", "dry_run", "dryrun", "预览", "试运行", "预演", "预检", "预检查", "预提交", "质量门"]

# `writes-state` 显式声明：skill 是否会改变用户可见状态（写盘 / 调外部写接口 /
# 发消息 / 支付 / 部署等）。缺省按 true 保守处理——宁可多要求一次 dry-run，
# 也不放过真写操作。
#
# 为什么不用关键词识别写操作：`WRITE_OPERATION_KEYWORDS` 里的 create / write /
# 编辑 / 创建 在中文技术文档中随处可见（"Create View" 这类 UI 文案示例、
# "创建项目"这类集成指导），全文匹配会把 asr（转录音频）、21th-design（设计
# token 库）、aily-pdm（PDM 咨询）这类纯只读 skill 一并判为写操作。四轮正则
# 收紧实验都在消解旧误报的同时引入新误报——枚举判据在 238 个异质 skill 上
# 无法收敛。声明式把判断交回给 skill 作者，可审计、零误报。
WRITES_STATE_FIELD = "writes-state"
WRITES_STATE_TRUE = {"true", "yes", "1", "on"}
WRITES_STATE_FALSE = {"false", "no", "0", "off"}

# `origin` 显式声明：SKILL.md 正文的来源归属。
#   mirror —— 第三方镜像（vendor-owned）。本地不改其正文：改写即与上游永久分叉，
#             且源镜像已清理、无同步源可回灌。
#   local  —— 本仓自研，必须满足全部门禁。
# 未声明按 local 处理——保守方向：未声明不等于可以豁免。
#
# 为什么要独立字段而不是直接解析 `source` 散文：`source` 是自由文本（会话 ID、
# 复盘出处、镜像说明混用），用它当判据等于把豁免权交给一段可以被随手改写的
# 描述。声明式字段可审计，且由 MIRROR_SOURCE_PATTERN 做交叉校验防后门。
ORIGIN_FIELD = "origin"
ORIGIN_MIRROR = "mirror"
ORIGIN_LOCAL = "local"
ORIGIN_VALUES = {ORIGIN_MIRROR, ORIGIN_LOCAL}

# 交叉校验：`origin: mirror` 必须同时有指向镜像来源的 `source`。
# 缺少佐证的 mirror 声明一律无效——豁免必须能被追溯到真实来源，否则它就是个
# 可以随手打开的逃检开关。
MIRROR_SOURCE_PATTERN = re.compile(r"镜像自|镜像于|mirrored\s+from", re.IGNORECASE)
IDEMPOTENT_KEYWORDS = ["幂等", "idempotent", "重复检查", "已存在", "skipped", "验证结果", "无遗漏", "无残留", "收尾验证", "无断链", "已更新"]
POST_VERIFY_PATTERN = re.compile(r"步骤\d+[：:].*(?:验证|确认|检查)", re.MULTILINE)
CHECKLIST_VERIFY_PATTERN = re.compile(r"^- \[ \].*(?:已验证|已确认|已检查|已更新|已完成|已区分|已明确|无断链|无遗漏|无残留|更新了)", re.MULTILINE)
CONFIRMATION_KEYWORDS = ["确认", "confirm", "获得.*确认", "用户确认"]
WHY_EXPLANATION_PATTERN = re.compile(r">\s*\*\*为什么", re.MULTILINE)
DECISION_TREE_PATTERNS = [
    re.compile(r"决策树", re.MULTILINE),
    re.compile(r"方案选择", re.MULTILINE),
    re.compile(r"├─", re.MULTILINE),
    re.compile(r"└─", re.MULTILINE),
    re.compile(r"flowchart", re.MULTILINE),
]
SAFETY_CHECKLIST_PATTERN = re.compile(r"安全检查清单|检查清单.*逐项", re.MULTILINE)
CHECKLIST_ITEM_PATTERN = re.compile(r"^- \[ \]", re.MULTILINE)

