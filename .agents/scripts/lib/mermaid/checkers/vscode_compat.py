"""VS Code 预览兼容检查器。

与图表类型无关的横切规则：对所有 Mermaid 代码块生效，故不继承
BaseDiagramChecker（基类模板会额外跑空行/\\n 检查，本规则集不含）。
与 SecurityChecker 同构，由调用方在类型检查器之外单独串联。
"""

# 版本校验：相对导入共享库（depth=2）
from ...python310_version_check import enforce_python310

enforce_python310()

import re
from typing import List, Tuple

from ..common import (
    ARROW_SYMBOL_RE,
    BR_TAG_RE,
    CIRCLED_NUMBERS_RE,
    CJK_BRACKET_RE,
    ESCAPED_QUOTE_RE,
    MermaidIssue,
    strip_inline_comment,
)

_SUBGRAPH_RE = re.compile(r'^\s*subgraph\s+')
_END_RE = re.compile(r'^\s*end\s*$')
_NESTED_DIRECTION_RE = re.compile(r'^\s+direction\s+(TB|BT|LR|RL)\b')


class VscodeCompatChecker:
    """VS Code 预览最小兼容子集检查。

    覆盖 5 条带稳定 rule_id 的 error 规则与 1 条无 rule_id 的 warning：
    - mermaid.vscode.br_tag
    - mermaid.vscode.escaped_quote
    - mermaid.vscode.circled_digit
    - mermaid.vscode.cjk_bracket
    - mermaid.vscode.nested_subgraph_direction
    - Unicode 箭头符号（warning，刻意不带 rule_id）
    """

    def check(self, block_text: str, start_line: int) -> List[Tuple[int, str, str]]:
        issues = []
        lines = block_text.split("\n")
        in_subgraph_depth = 0
        for i, line in enumerate(lines):
            code_part = strip_inline_comment(line)
            stripped = code_part.strip()
            if not stripped:
                continue
            lb = start_line + i
            if _SUBGRAPH_RE.match(code_part):
                in_subgraph_depth += 1
            if _END_RE.match(code_part) and in_subgraph_depth > 0:
                in_subgraph_depth -= 1
            if BR_TAG_RE.search(code_part):
                issues.append(MermaidIssue(
                    lb,
                    "error",
                    'Mermaid 代码块内使用了 <br/> HTML标签，VS Code预览不支持，应移除换行保持单行',
                    rule_id="mermaid.vscode.br_tag",
                ))
            if ESCAPED_QUOTE_RE.search(code_part):
                issues.append(MermaidIssue(
                    lb,
                    "error",
                    'Mermaid 标签文本中使用了反斜杠转义双引号 \\"，词法器不支持该转义（Mermaid 10/11 均解析失败），'
                    '标签内嵌套引用请改用中文弯引号 “”',
                    rule_id="mermaid.vscode.escaped_quote",
                ))
            if CIRCLED_NUMBERS_RE.search(code_part):
                ch = CIRCLED_NUMBERS_RE.search(code_part).group()
                issues.append(MermaidIssue(
                    lb,
                    "error",
                    f'Mermaid 代码块内使用了带圈数字 {ch}，VS Code预览解析中断，应使用普通阿拉伯数字',
                    rule_id="mermaid.vscode.circled_digit",
                ))
            if CJK_BRACKET_RE.search(code_part):
                ch = CJK_BRACKET_RE.search(code_part).group()
                issues.append(MermaidIssue(
                    lb,
                    "error",
                    f'Mermaid 代码块内使用了中文方括号 {ch}，VS Code预览误解析为语法边界，应改用()或删除',
                    rule_id="mermaid.vscode.cjk_bracket",
                ))
            if ARROW_SYMBOL_RE.search(code_part):
                ch = ARROW_SYMBOL_RE.search(code_part).group()
                issues.append((lb, "warning",
                              f'Mermaid 代码块内使用了Unicode箭头符号 {ch}，可能导致VS Code预览兼容性问题，建议改用连字符-'))
            if in_subgraph_depth > 0 and _NESTED_DIRECTION_RE.match(code_part):
                issues.append(MermaidIssue(
                    lb,
                    "error",
                    'subgraph 内嵌套 direction 语句，VS Code预览布局异常，应仅在顶层定义direction',
                    rule_id="mermaid.vscode.nested_subgraph_direction",
                ))
        return issues
