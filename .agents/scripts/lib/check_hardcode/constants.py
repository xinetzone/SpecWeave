# 版本校验：相对导入共享库（depth=1）
from ..python310_version_check import enforce_python310

enforce_python310()

import re

HTTP_STATUS_CODES = {100, 101, 102, 103, 200, 201, 202, 203, 204, 205, 206, 207, 208, 226,
                     300, 301, 302, 303, 304, 305, 306, 307, 308,
                     400, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413,
                     414, 415, 416, 417, 418, 421, 422, 423, 424, 425, 426, 428, 429, 431,
                     451, 500, 501, 502, 503, 504, 505, 506, 507, 508, 510, 511}
CONTROL_FLOW_NUMS = {-1, 0, 1, 2}
UNIT_CONVERSION_NUMS = {8, 16, 32, 64, 100, 128, 256, 512, 1000, 1024, 2048, 4096, 8192,
                        60, 3600, 86400}
SENTINEL_NUMS = {-1, 0, 1}

CHINESE_RE = re.compile(r'[\u4e00-\u9fff]')
FULL_EN_SENTENCE_RE = re.compile(r'^[A-Z][a-z]+(\s+[a-zA-Z]+){3,}[.!?]?$')
URL_RE = re.compile(r'^https?://[a-zA-Z0-9]')
LOCALHOST_RE = re.compile(r'^https?://(localhost|127\.0\.0\.1|0\.0\.0\.0)(:\d+)?')
FULL_URL_RE = re.compile(r'^https?://[a-zA-Z0-9][a-zA-Z0-9.-]+(?::\d+)?(/|$)')
PATH_SEP_RE = re.compile(r'[/\\]')
FILE_EXT_RE = re.compile(r'\.\w{1,5}$')
HEX_COLOR_RE = re.compile(r'^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$')
CSS_UNIT_RE = re.compile(r'^\d+(\.\d+)?(px|em|rem|pt|vh|vw|%)$')
ENCODING_RE = re.compile(r'^(utf-?8|ascii|latin-?1|gbk|gb2312|utf-?16|utf-?32|big5)$', re.IGNORECASE)
MIME_RE = re.compile(r'^(text|application|image|audio|video|message|multipart)/[a-zA-Z0-9.+-]+(;\s*charset=\S+)?$')
REGEX_PREFIX_RE = re.compile(r'^r["\']')

# ── 显式豁免声明 ────────────────────────────────────────────────────
# 写法：同行尾注释，或上一行独立注释
#     DOCS = "https://docs.python.org/3.14"  # hardcode-allow: Sphinx intersphinx 官方域，协议常量
#     # hardcode-allow: Docker 归档格式规范名，不可外部化
#     member.name.endswith("/manifest.json")
#
# 理由为空视为无效声明（不豁免）——否则 `# hardcode-allow:` 会退化成
# 绕过门禁的后门。豁免只作用于声明所在行，且必须给出可审计的理由。
HARDCODE_ALLOW_RE = re.compile(r'#\s*hardcode-allow\s*[:：]\s*(.*)$')

# ── 保留/占位域名（RFC 2606 + 常见测试域） ──────────────────────────
# 旧判据 `^https?://(test|mock|fake|...)[:/]` 只认 host 恰为 test/mock 等词，
# 于是 `https://test.com` 这类占位域名落网——而 test_saas_doc_extractor.py
# 的 _make_result 辅助方法（函数名不含 test/mock，in_test_function 也不成立）
# 正是靠这种占位 URL 造夹具。
#
# 只放行确定的占位形式，避免误放真实域名：host 中**某一段**恰为占位词
# （test.com / foo.test / mock.internal），外加 loopback 地址。
# 刻意按「段」而非「前缀」匹配——`test[a-z0-9-]*` 会把 testbed.io 这类
# 真实域名一并放走，而段匹配下 `testbed` ≠ `test`、`contest` ≠ `test`。
#
# 刻意**不含 example**：既有契约 test_hardcoded_external_url_detected 断言
# https://api.example.com/v1/users 必须被检出（视为外部端点）。RFC 2606 虽把
# example.com 列为保留域，但推翻既有治理契约不是判据修正该顺带做的事；
# 报出来的代价只是提示外部化，漏报的代价才是真端点写死。
RESERVED_HOST_RE = re.compile(
    r'^https?://(?:[^@/]*@)?'
    r'(?:[a-z0-9\-]+\.)*'
    r'(?:test|mock|fake|dummy|sample|invalid|localhost|local)'
    r'(?:\.[a-z0-9\-]+)*'
    r'(?::\d+)?(?:/|$)'
    r'|^https?://(?:127\.0\.0\.1|0\.0\.0\.0)(?::\d+)?(?:/|$)',
    re.IGNORECASE,
)

# ── 正则表达式字面量识别 ────────────────────────────────────────────
# 用途：HARD-PATH / HARD-URL 判定前排除正则字面量。
# 反例（负向自证）：test_script_refs.py 的
#   _PY_FILE = r'\s*/\s*"([A-Za-z0-9_.-]+\.py)"'
# 变量名以 _file 结尾命中路径配置检查，值又同时含 `/` 与 `.py`，
# 于是被误报为「硬编码文件路径」——但它是正则，不是路径。
#
# 只认强特征，避免误放真路径：
#   · `\s*` `\d+` `\w?` 这类「转义类字符 + 量词」组合——Windows 路径不会出现
#     （注意不能只判 `\s`，`\scripts` 会被误伤，故必须要求紧跟量词或边界）
#   · `\.` 转义点、`\1` 反向引用
#   · `(?: (?= (?! (?<= (?<!` 非捕获/断言分组
#   · `[A-Za-z0-9_.-]` 这类含 `-` 范围的字符类
REGEX_LITERAL_RE = re.compile(
    r'\\[sSdDwWbBAZ]\s*[*+?{|]'      # 转义类字符 + 量词：\s* \d+ \w?
    r'|\\[sSdDwWbBAZ]\b'              # 转义类字符作为边界：\b \B
    r'|\\\.'                           # 转义点 \.
    r'|\\[0-9]'                        # 反向引用 \1
    r'|\(\?:|\(\?=|\(\?!|\(\?<='       # 非捕获 / 断言分组
    r'|\[[^\]]*-[^\]]*\]'              # 含范围的字符类 [A-Za-z0-9_.-]
)

LOGGING_CALLS = {"debug", "info", "warning", "error", "critical", "exception", "log", "warn"}
PRINT_LIKE = {"print"}
RAISE_CALLS = {"raise"}
TEST_LOCAL_VARS = {"expected", "result", "actual", "mock_data", "test_str", "sample"}
RA_ALLOWED_FUNCS = {"resolve_project_root", "resolve_agents_dir", "resolve_scripts_dir", "Path"}

SAFE_STRING_VALUES = {
    "", " ", "\n", "\t", "\r", ",", ".", ":", ";", "-", "_", "/", "\\",
    "|", "*", "?", "!", "@", "#", "$", "%", "^", "&", "(", ")", "[", "]",
    "{", "}", "<", ">", "=", "+", "~", "`",
    "utf-8", "utf8", "UTF-8", "UTF8",
    "r", "w", "a", "rb", "wb", "ab", "r+", "w+", "a+",
    ".", "..",
}

