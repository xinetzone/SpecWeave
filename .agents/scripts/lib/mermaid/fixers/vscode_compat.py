"""VS Code 预览兼容修复器。

与图表类型无关的横切修复，故不继承 BaseDiagramFixer（基类要求
get_diagram_type()，而本修复器对所有类型生效）。与 VscodeCompatChecker 配对。
"""

# 版本校验：相对导入共享库（depth=2）
from ...python310_version_check import enforce_python310

enforce_python310()

from typing import List, Tuple

from ..common import (
    ARROW_SYMBOL_RE,
    BR_TAG_RE,
    CIRCLED_NUMBERS,
    CIRCLED_NUMBERS_RE,
    CJK_BRACKET_RE,
)


class VscodeCompatFixer:
    """修复 VS Code 预览不兼容的可自动修复项。

    刻意不修复两处需人工决策的项：
    - 反斜杠转义双引号（改写语义，须改用中文弯引号）
    - subgraph 内嵌 direction（须调整结构，非文本替换）
    """

    def fix(self, text: str) -> Tuple[str, List[str]]:
        fixes = []
        lines = text.split("\n")
        result = []
        for line in lines:
            stripped = line.lstrip()
            if stripped.startswith("%%"):
                result.append(line)
                continue
            if "%%" in line:
                code, comment = line.split("%%", 1)
            else:
                code, comment = line, ""
            new_code = code
            if BR_TAG_RE.search(new_code):
                new_code = BR_TAG_RE.sub(" ", new_code)
                if "br标签移除" not in fixes:
                    fixes.append("br标签移除")
            if CIRCLED_NUMBERS_RE.search(new_code):
                def _crep(m): return CIRCLED_NUMBERS.get(m.group(), m.group())
                new_code = CIRCLED_NUMBERS_RE.sub(_crep, new_code)
                if "带圈数字替换" not in fixes:
                    fixes.append("带圈数字替换")
            if CJK_BRACKET_RE.search(new_code):
                new_code = new_code.replace("【", "(").replace("】", ")")
                if "中文方括号替换" not in fixes:
                    fixes.append("中文方括号替换")
            if ARROW_SYMBOL_RE.search(new_code):
                new_code = ARROW_SYMBOL_RE.sub("-", new_code)
                if "箭头符号替换" not in fixes:
                    fixes.append("箭头符号替换")
            result.append(new_code + ("%%" + comment if comment else ""))
        return "\n".join(result), fixes
