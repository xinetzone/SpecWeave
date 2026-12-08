# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

"""`writes-state` 声明式判据契约测试。

对应缺陷：
    check_safety_write_ops 原用 WRITE_OPERATION_KEYWORDS 全文匹配识别写操作
    （create / write / 编辑 / 创建 …）。这类词在中文技术文档中随处可见——
    "Create View" 这类 UI 文案示例、"创建项目"这类集成指导——导致 asr
    （转录音频）、21th-design（设计 token 库）、aily-pdm（PDM 咨询）、
    alipay-payment-integration（支付集成指导）这类纯只读 skill 被判「缺少
    dry-run」。四轮正则收紧实验都在消解旧误报的同时引入新误报。

修法：改由 frontmatter 的 `writes-state` 显式声明；未声明按 true 保守处理，
宁可多要求一次 dry-run，也不放过真写操作。
"""

import pytest
from pathlib import Path

from lib.check_skill_quality.checks_content import check_safety_write_ops
from lib.check_skill_quality.cli import _parse_writes_state

WRITE_CONTENT = "本 skill 会写入文件。\n"
READ_CONTENT = "本 skill 只做转录，不写盘。\n"


def _dry_run_result(content: str, writes_state):
    for r in check_safety_write_ops(content, writes_state):
        if r.name == "safety.dry_run":
            return r
    return None


class TestWritesStateDeclaration:
    def test_declared_false_skips_dry_run(self):
        """声明只读 ⇒ 不要求 dry-run。"""
        assert _dry_run_result(READ_CONTENT, False) is None

    def test_declared_true_requires_dry_run(self):
        r = _dry_run_result(WRITE_CONTENT, True)
        assert r is not None and not r.passed and r.severity == "error"

    def test_undeclared_defaults_to_conservative(self):
        """未声明不得当作只读——保守判红。"""
        r = _dry_run_result(READ_CONTENT, None)
        assert r is not None and not r.passed

    def test_declared_false_with_dry_run_still_passes(self):
        """声明只读但正文有 dry-run，不应报错。"""
        assert _dry_run_result("支持 dry-run 预览。\n", False) is None

    def test_readonly_skill_mentioning_create_not_flagged(self):
        """负向自证：正文出现 create 不再触发写操作判定。"""
        content = '界面文案示例："Create View"、"Export CSV"。\n'
        assert _dry_run_result(content, False) is None


class TestParseWritesState:
    @pytest.mark.parametrize("raw,expected", [
        ("true", True), ("True", True), ("yes", True), ("1", True), ("on", True),
        ("false", False), ("False", False), ("no", False), ("0", False), ("off", False),
        ('"true"', True), ("'false'", False),
    ])
    def test_valid_values(self, raw, expected):
        assert _parse_writes_state(f"name: x\nwrites-state: {raw}\n") is expected

    @pytest.mark.parametrize("fm", [
        None,
        "",
        "name: x\ndescription: y\n",
        "name: x\nwrites-state: maybe\n",
    ])
    def test_missing_or_invalid_returns_none(self, fm):
        """未声明或取值非法 ⇒ None ⇒ 调用方按 true 保守处理。"""
        assert _parse_writes_state(fm) is None


class TestNoRegressionOnKeywordPath:
    def test_write_keywords_no_longer_used(self):
        """判据不得回退到关键词匹配。"""
        from lib.check_skill_quality import checks_content
        src = Path(checks_content.__file__).read_text(encoding="utf-8")
        assert "WRITE_OPERATION_KEYWORDS" not in src
