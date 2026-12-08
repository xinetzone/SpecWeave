# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

"""`origin` 镜像声明判据契约测试。

对应事实：skill-quality 剩余 53 项 error 中 51 项落在第三方镜像 skill 上
（`source: 镜像自 Trae IDE builtin…`，源镜像已清理、无同步源）。改这些正文
等于与上游永久分叉，因此引入 frontmatter 的 `origin` 显式声明：

    origin: mirror  —— vendor-owned，本地不改其正文；超长与缺 dry-run 降级为 warn
    origin: local   —— 本仓自研，全部门禁生效
    未声明          —— 按 local 处理（保守：未声明不等于可豁免）

防后门是本判据的核心：`origin: mirror` 必须同时有指向镜像来源的 `source`
佐证，否则声明无效并按 local 处理 + 报 error。豁免必须可追溯到真实来源。
"""

import re
from pathlib import Path

import pytest

from lib.check_skill_quality.checks_content import (
    check_file_length,
    check_safety_write_ops,
)
from lib.check_skill_quality.cli import (
    _parse_origin,
    check_origin_declaration,
    resolve_origin,
)

MIRROR_FM = 'name: x\nsource: "镜像自 Trae IDE builtin（源镜像已清理）"\nwrites-state: true\norigin: mirror\n'
LOCAL_FM = "name: x\nwrites-state: true\norigin: local\n"
NO_ORIGIN_FM = "name: x\nwrites-state: true\n"
FAKE_MIRROR_FM = "name: x\nsource: 会话 abc123 的复盘萃取\nwrites-state: true\norigin: mirror\n"

WRITE_CONTENT = "本 skill 会写入文件。\n"
LONG_CONTENT = "\n".join(f"第{i}行" for i in range(600))


def _result(results, name):
    for r in results:
        if r.name == name:
            return r
    return None


class TestResolveOrigin:
    def test_mirror_with_mirror_source(self):
        is_mirror, problem = resolve_origin(MIRROR_FM)
        assert is_mirror is True and problem is None

    def test_local_declared(self):
        assert resolve_origin(LOCAL_FM) == (False, None)

    def test_undeclared_is_local(self):
        """未声明不得当作镜像——保守方向。"""
        assert resolve_origin(NO_ORIGIN_FM) == (False, None)

    def test_empty_frontmatter(self):
        assert resolve_origin(None) == (False, None)

    def test_invalid_value_rejected(self):
        is_mirror, problem = resolve_origin("name: x\norigin: vendor\n")
        assert is_mirror is False
        assert problem and "取值非法" in problem

    @pytest.mark.parametrize("src", ["镜像自 Trae IDE builtin", "镜像于上游仓库", "Mirrored from upstream"])
    def test_mirror_source_variants(self, src):
        fm = f'name: x\nsource: "{src}"\norigin: mirror\n'
        assert resolve_origin(fm) == (True, None)

    def test_mirror_without_mirror_source_is_backdoor(self):
        """负向自证：自称镜像但拿不出镜像来源 ⇒ 声明无效，按 local 处理。"""
        is_mirror, problem = resolve_origin(FAKE_MIRROR_FM)
        assert is_mirror is False
        assert problem and "source 未指向镜像来源" in problem

    def test_mirror_without_any_source_is_backdoor(self):
        is_mirror, problem = resolve_origin("name: x\norigin: mirror\n")
        assert is_mirror is False and problem


class TestOriginDeclarationCheck:
    def test_backdoor_reports_error(self):
        r = _result(check_origin_declaration(FAKE_MIRROR_FM), "origin.declaration")
        assert r is not None and not r.passed and r.severity == "error"

    def test_valid_declarations_pass(self):
        for fm in (MIRROR_FM, LOCAL_FM, NO_ORIGIN_FM):
            r = _result(check_origin_declaration(fm), "origin.declaration")
            assert r is not None and r.passed and r.severity == "info"


class TestMirrorDowngrade:
    def test_mirror_missing_dry_run_is_warn(self):
        r = _result(check_safety_write_ops(WRITE_CONTENT, True, True), "safety.dry_run")
        assert r is not None and not r.passed and r.severity == "warn"

    def test_local_missing_dry_run_still_error(self):
        """回归保护：自研 skill 的 dry-run 缺失必须仍是 error。"""
        r = _result(check_safety_write_ops(WRITE_CONTENT, True, False), "safety.dry_run")
        assert r is not None and not r.passed and r.severity == "error"

    def test_default_signature_still_error(self):
        """不传 is_mirror（既有调用方）不得被静默豁免。"""
        r = _result(check_safety_write_ops(WRITE_CONTENT, True), "safety.dry_run")
        assert r is not None and r.severity == "error"

    def test_mirror_with_dry_run_passes(self):
        r = _result(check_safety_write_ops("支持 dry-run 预览。\n", True, True), "safety.dry_run")
        assert r is not None and r.passed

    def test_mirror_overlength_is_warn(self):
        r = _result(check_file_length(Path("SKILL.md"), LONG_CONTENT, True), "file.length")
        assert r is not None and not r.passed and r.severity == "warn"

    def test_local_overlength_still_error(self):
        r = _result(check_file_length(Path("SKILL.md"), LONG_CONTENT, False), "file.length")
        assert r is not None and not r.passed and r.severity == "error"

    def test_downgrade_does_not_flip_passed(self):
        """降级只改 severity，不得把未通过伪装成通过。"""
        r = _result(check_safety_write_ops(WRITE_CONTENT, True, True), "safety.dry_run")
        assert r.passed is False


class TestParseOrigin:
    @pytest.mark.parametrize("raw,expected", [
        ("mirror", "mirror"), ("MIRROR", "mirror"), ('"mirror"', "mirror"),
        ("local", "local"), ("Local", "local"),
    ])
    def test_valid_values(self, raw, expected):
        assert _parse_origin(f"name: x\norigin: {raw}\n") == expected

    @pytest.mark.parametrize("fm", [None, "", "name: x\n", "name: x\norigin: vendor\n"])
    def test_missing_or_invalid_returns_none(self, fm):
        assert _parse_origin(fm) is None


def _skills_root() -> Path:
    p = Path(__file__).resolve()
    while not (p / ".agents" / "skills").is_dir():
        if p.parent == p:
            raise RuntimeError("未找到 .agents/skills")
        p = p.parent
    return p / ".agents" / "skills"


MIRROR_SRC_RE = re.compile(r"镜像自|镜像于|mirrored\s+from", re.IGNORECASE)


class TestRepoWideConsistency:
    """全仓双向一致性：豁免不得是选择性的，也不得无佐证。"""

    def _scan(self):
        mirrors_declared = []
        mirrors_by_source = []
        for md in sorted(_skills_root().glob("*/SKILL.md")):
            text = md.read_text(encoding="utf-8")
            m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
            if not m:
                continue
            fm = m.group(1)
            src = re.search(r"^source:\s*(.+)$", fm, re.M)
            has_mirror_source = bool(src and MIRROR_SRC_RE.search(src.group(1)))
            declared = re.search(r"^origin:\s*(\S+)", fm, re.M)
            declared = declared.group(1).strip("\"'").lower() if declared else None
            if declared == "mirror":
                mirrors_declared.append(md.parent.name)
            if has_mirror_source:
                mirrors_by_source.append(md.parent.name)
        return mirrors_declared, mirrors_by_source

    def test_declared_mirror_all_have_mirror_source(self):
        declared, _ = self._scan()
        assert declared, "仓库中应存在镜像 skill"
        for name in declared:
            fm = (_skills_root() / name / "SKILL.md").read_text(encoding="utf-8")
            head = re.match(r"^---\n(.*?)\n---\n", fm, re.S).group(1)
            assert resolve_origin(head) == (True, None), f"{name} 的 origin: mirror 缺镜像来源佐证"

    def test_every_mirror_source_is_declared(self):
        """反向：镜像来源必须显式声明，不得靠未声明蒙混过关。"""
        declared, by_source = self._scan()
        missing = sorted(set(by_source) - set(declared))
        assert not missing, f"以下 skill 有镜像来源却未声明 origin: mirror：{missing}"
