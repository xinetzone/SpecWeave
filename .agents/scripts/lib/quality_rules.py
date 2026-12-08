# 版本校验：相对导入共享库（depth=0）
from .python310_version_check import enforce_python310

enforce_python310()

import re


FILE_URL_PATTERN = re.compile(r"(?:\[[^\]]*\]\(|<)file:///[^)\s>]+(?:\)|>)", re.MULTILINE)

# 文档中演示 file:/// 语法用的**占位路径**，不是真实绝对路径，不应判违规。
# 特征：path/to、路径内的 <...> / {...}、xxx、your-、example 这类明确非真实
# 路径的片段。
#
# 尖括号只在**路径内部**才算占位标记：`<file:///D:/a/b.md>` 整体是合法的
# autolink 语法，尖括号是定界符而非占位符，必须继续检出。
# 刻意不按「是否含盘符」判——C:/x/y.md 这类真实路径同样必须检出。
PLACEHOLDER_PATH_RE = re.compile(
    r"file:///(?:[^)\s>]*/)?(?:path/to|path\\to|xxx|your[-_]|example|placeholder)"
    r"|file:///[^)\s>]*[<{][^)\s>]*[>}]",
    re.IGNORECASE,
)


def count_file_urls(content: str) -> int:
    """统计真实 file:/// 绝对路径数量（演示语法用的占位路径不计）。"""
    return sum(
        1
        for match in FILE_URL_PATTERN.findall(content)
        if not PLACEHOLDER_PATH_RE.search(match)
    )


def check_no_file_url(content: str, make_result) -> list:
    file_url_count = count_file_urls(content)
    has_file_url = file_url_count > 0
    return [
        make_result(
            name="paths.no_file_url",
            passed=not has_file_url,
            severity="error",
            message="无file:///绝对路径"
            if not has_file_url
            else f"发现{file_url_count}处file:///绝对路径（应使用相对路径）",
        )
    ]

