"""check-hardcode.py 单元测试。"""


# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import importlib.util
import sys
import tempfile
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parent.parent.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

_spec = importlib.util.spec_from_file_location(
    "check_hardcode", SCRIPTS_DIR / "docs-metadata" / "check-hardcode.py"
)
hc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hc)


def _write_py(content: str) -> Path:
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8")
    tmp.write(content)
    tmp.close()
    return Path(tmp.name)


class TestUrlDetection:
    def test_hardcoded_external_url_detected(self):
        code = 'API_URL = "https://api.example.com/v1/users"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-URL" in cats
        finally:
            f.unlink()

    def test_localhost_url_skipped(self):
        code = 'TEST_URL = "http://localhost:8000/api/test"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-URL" not in cats
        finally:
            f.unlink()

    def test_url_scheme_prefix_not_detected(self):
        code = 'prefix = "https://"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-URL" not in cats
        finally:
            f.unlink()

    def test_127_url_skipped(self):
        code = 'URL = "http://127.0.0.1:5000"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-URL" not in cats
        finally:
            f.unlink()

    def test_test_hostname_url_skipped(self):
        code = 'HA_URL = "http://test:8123"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-URL" not in cats
        finally:
            f.unlink()

    def test_no_duplicate_url_report(self):
        code = 'FORUM_URL = "https://forum.example.com/api"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            url_issues = [i for i in report.issues if i.category == "HARD-URL"]
            assert len(url_issues) <= 1
        finally:
            f.unlink()


class TestPathDetection:
    def test_hardcoded_absolute_path_detected(self):
        code = 'CONFIG = "/etc/app/config.yaml"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-PATH" in cats
        finally:
            f.unlink()

    def test_relative_path_dot_prefix_skipped(self):
        code = 'TEMPLATE = "./templates/email.html"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-PATH" not in cats
        finally:
            f.unlink()

    def test_project_relative_path_not_error(self):
        code = 'DOCS = "docs/knowledge/architecture.md"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            path_errors = [i for i in report.issues if i.category == "HARD-PATH" and i.severity == "error"]
            assert len(path_errors) == 0
        finally:
            f.unlink()

    def test_user_agent_string_skipped(self):
        code = 'headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            path_issues = [i for i in report.issues if i.category == "HARD-PATH"]
            assert len(path_issues) == 0
        finally:
            f.unlink()

    def test_windows_absolute_path_detected(self):
        code = 'DATA = "C:\\\\Users\\\\admin\\\\data.csv"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-PATH" in cats
        finally:
            f.unlink()


class TestChineseStringDetection:
    def test_raise_chinese_message_detected(self):
        code = 'raise ValueError("配置文件格式不正确")\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-STR" in cats
        finally:
            f.unlink()

    def test_docstring_chinese_skipped(self):
        code = '"""模块文档字符串。这是中文描述。"""\n\ndef foo():\n    pass\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            str_issues = [i for i in report.issues if i.category == "HARD-STR" and i.line == 1]
            assert len(str_issues) == 0
        finally:
            f.unlink()

    def test_test_function_chinese_skipped(self):
        code = 'def test_foo():\n    msg = "中文测试消息"\n    assert msg\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            str_issues = [i for i in report.issues if i.category == "HARD-STR"]
            assert len(str_issues) == 0
        finally:
            f.unlink()


class TestConfigParamDetection:
    def test_timeout_hardcoded_detected(self):
        code = 'response = requests.get(url, timeout=30)\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cats = [i.category for i in report.issues]
            assert "HARD-CFG" in cats
        finally:
            f.unlink()

    def test_sentinel_zero_skipped(self):
        code = 'val = 0\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            cfg_issues = [i for i in report.issues if i.category == "HARD-CFG"]
            assert len(cfg_issues) == 0
        finally:
            f.unlink()

    def test_http_status_code_skipped(self):
        code = 'if resp.status_code == 404:\n    return None\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            num_issues = [i for i in report.issues if i.category == "HARD-NUM"]
            assert len(num_issues) == 0
        finally:
            f.unlink()


class TestEncodingDetection:
    def test_nonstandard_encoding_detected_as_warn(self):
        code = 'content = data.decode("gbk")\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            enc_issues = [i for i in report.issues if i.category == "HARD-ENC"]
            assert len(enc_issues) == 1
            assert enc_issues[0].severity == "warn"
        finally:
            f.unlink()

    def test_utf8_standard_encoding_skipped(self):
        code = 'content = data.encode("utf-8")\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            enc_issues = [i for i in report.issues if i.category == "HARD-ENC"]
            assert len(enc_issues) == 0
        finally:
            f.unlink()

    def test_mime_type_detected(self):
        code = 'header = {"Content-Type": "application/json"}\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            enc_issues = [i for i in report.issues if i.category == "HARD-ENC"]
            assert len(enc_issues) >= 1
        finally:
            f.unlink()


class TestRegexLiteralExclusion:
    """正则字面量不得被误报为硬编码路径/URL。

    负向自证：test_script_refs.py 的
        _PY_FILE = r'\\s*/\\s*"([A-Za-z0-9_.-]+\\.py)"'
    变量名以 _file 结尾命中路径配置检查，值又含 `/` 与 `.py`，
    曾被误报为「硬编码文件路径」。
    """

    def test_regex_assigned_to_file_suffix_var_not_reported(self):
        code = (
            'import re\n'
            '_PY_FILE = r\'\\s*/\\s*"([A-Za-z0-9_.-]+\\.py)"\'\n'
            'REF_RE = re.compile(_PY_FILE)\n'
        )
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            errors = [i for i in report.issues if i.severity == "error"]
            assert errors == [], f"正则字面量被误报：{[i.message for i in errors]}"
        finally:
            f.unlink()

    def test_backreference_template_not_reported(self):
        code = 'import re\nNEW = r"\\1review.md"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            errors = [i for i in report.issues if i.severity == "error"]
            assert errors == [], f"反向引用模板被误报：{[i.message for i in errors]}"
        finally:
            f.unlink()

    def test_real_absolute_path_still_reported(self):
        """放宽不得过头：真实绝对路径仍须检出。"""
        code = 'SPEC = "/spec.md"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            paths = [i for i in report.issues if i.category == "HARD-PATH"]
            assert len(paths) >= 1, "真实绝对路径漏报"
        finally:
            f.unlink()

    def test_real_url_still_reported(self):
        code = 'DOCS = "https://docs.python.org/3.14"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            urls = [i for i in report.issues if i.category == "HARD-URL"]
            assert len(urls) >= 1, "真实 URL 漏报"
        finally:
            f.unlink()

    def test_windows_path_not_treated_as_regex(self):
        """Windows 路径含 \\s 前缀（如 \\scripts）不得被误判为正则。"""
        code = 'TARGET = "C:////scripts////foo.py"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            paths = [i for i in report.issues if i.category == "HARD-PATH"]
            assert len(paths) >= 1, "Windows 路径被误判为正则而漏报"
        finally:
            f.unlink()


class TestReservedHostExclusion:
    """RFC 2606 保留/占位域名不得被报为硬编码 URL 端点。

    负向自证：test_saas_doc_extractor.py 的 _make_result 辅助方法用
    url="https://test.com" 造夹具——函数名不含 test/mock，in_test_function
    也不成立，旧判据只认 host 恰为占位词，故落网。
    """

    def test_placeholder_host_not_reported(self):
        code = (
            'class R://n'
            '    def _make_result(self):\n'
            '        return R(url="https://test.com")\n'
        )
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            urls = [i for i in report.issues if i.category == "HARD-URL"]
            assert urls == [], f"占位域名被误报：{[i.message for i in urls]}"
        finally:
            f.unlink()

    def test_reserved_subdomain_not_reported(self):
        code = 'API = "https://api.mock.internal/v1"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            urls = [i for i in report.issues if i.category == "HARD-URL"]
            assert urls == [], f"占位域子域被误报：{[i.message for i in urls]}"
        finally:
            f.unlink()

    def test_example_domain_still_reported(self):
        """example.com 不在放行名单——既有契约要求外部端点必须检出。"""
        code = 'API = "https://api.example.com/v1"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            urls = [i for i in report.issues if i.category == "HARD-URL"]
            assert len(urls) >= 1, "example 域被误放，破坏既有契约"
        finally:
            f.unlink()

    def test_real_domain_still_reported(self):
        code = 'DOCS = "https://docs.python.org/3.14"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            urls = [i for i in report.issues if i.category == "HARD-URL"]
            assert len(urls) >= 1, "真实域名漏报"
        finally:
            f.unlink()

    def test_lookalike_domain_still_reported(self):
        """段匹配不得退化为前缀匹配：testbed.io 是真实域名。"""
        code = 'SITE = "https://testbed.io/"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            urls = [i for i in report.issues if i.category == "HARD-URL"]
            assert len(urls) >= 1, "相似真实域名被误放"
        finally:
            f.unlink()

    def test_contest_domain_still_reported(self):
        """host 段为 contest 而非 test，不得放行。"""
        code = 'SITE = "https://contest.com/"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            urls = [i for i in report.issues if i.category == "HARD-URL"]
            assert len(urls) >= 1, "contest.com 被误放"
        finally:
            f.unlink()


class TestHardcodeAllow:
    """`# hardcode-allow: <理由>` 显式豁免机制。

    用于协议/生态常量（如 docs.python.org、manifest.json）——这类值不存在
    「换环境要改」的问题，外部化反而割裂配置与用法。豁免必须给出可审计
    的理由；空理由是本机制唯一的防滥用闸门，不可放宽。
    """

    def test_trailing_comment_exempts_line(self):
        code = 'SPEC = "/spec.md"  # hardcode-allow: 约定文件名\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            assert [i for i in report.issues if i.category == "HARD-PATH"] == []
        finally:
            f.unlink()

    def test_preceding_comment_exempts_next_line(self):
        code = (
            '# hardcode-allow: Docker 归档格式规范名\n'
            'if name.endswith("/manifest.json"):\n'
            '    pass\n'
        )
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            assert [i for i in report.issues if i.category == "HARD-PATH"] == []
        finally:
            f.unlink()

    def test_empty_reason_not_exempted(self):
        """空理由不得豁免——否则沦为绕过门禁的后门。"""
        code = 'SPEC = "/spec.md"  # hardcode-allow:\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            paths = [i for i in report.issues if i.category == "HARD-PATH"]
            assert len(paths) >= 1, "空理由被接受，防滥用闸门失效"
        finally:
            f.unlink()

    def test_blank_reason_not_exempted(self):
        code = 'SPEC = "/spec.md"  # hardcode-allow:    \n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            paths = [i for i in report.issues if i.category == "HARD-PATH"]
            assert len(paths) >= 1, "纯空格理由被接受"
        finally:
            f.unlink()

    def test_exemption_scoped_to_declared_line_only(self):
        """豁免只作用于声明所在行，不得波及相邻行。"""
        code = (
            'A = "/spec.md"  # hardcode-allow: 约定文件名\n'
            'B = "/index.md"\n'
        )
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            paths = [i for i in report.issues if i.category == "HARD-PATH"]
            assert len(paths) == 1, f"豁免范围越界：{[i.line for i in paths]}"
            assert paths[0].line == 2
        finally:
            f.unlink()

    def test_no_declaration_still_reported(self):
        code = 'SPEC = "/spec.md"\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            paths = [i for i in report.issues if i.category == "HARD-PATH"]
            assert len(paths) >= 1, "无声明仍须检出"
        finally:
            f.unlink()

    def test_collect_allow_lines_unit(self):
        from lib.check_hardcode.scanner import collect_allow_lines
        assert collect_allow_lines(['X = "/a.py"  # hardcode-allow: 理由']) == {1: "理由"}
        assert collect_allow_lines(['# hardcode-allow: 理由', 'X = "/a.py"']) == {1: "理由", 2: "理由"}
        assert collect_allow_lines(['X = "/a.py"  # hardcode-allow:']) == {}
        assert collect_allow_lines(['X = "/a.py"']) == {}


class TestCleanFile:
    def test_clean_code_no_issues(self):
        code = (
            '"""Clean module."""\n'
            'import os\n'
            'from config import API_BASE_URL, HTTP_TIMEOUT\n'
            'def fetch():\n'
            '    url = f"{API_BASE_URL}/v1/data"\n'
            '    return requests.get(url, timeout=HTTP_TIMEOUT)\n'
        )
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            errors = [i for i in report.issues if i.severity == "error"]
            assert len(errors) == 0
        finally:
            f.unlink()

    def test_syntax_error_handled(self):
        code = 'def foo(\n'
        f = _write_py(code)
        try:
            report = hc.scan_python_file(f, f.parent)
            parse_issues = [i for i in report.issues if i.category == "parse-error"]
            assert len(parse_issues) == 1
        finally:
            f.unlink()

