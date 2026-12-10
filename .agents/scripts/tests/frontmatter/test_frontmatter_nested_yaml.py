"""lib.frontmatter 嵌套 YAML 行为单元测试（A-1 甲 + 乙 已落地）。

背景：``extract_all_yaml_fields`` 曾逐行按首个冒号切分键值，**完全不看缩进层级**。
由此产生两类缺陷（A-0 统计：9 个直接调用文件 / 27 处命中 / 23 个间接下游）：

1. **顶层键被嵌套同名键静默覆盖**（块对象形态）——且覆盖后加密/解密往返
   ``valid=True``，完整性校验无法发现；``x-toml-ref`` 被覆盖会静默篡改元数据镜像指向。
2. **列表项产生 ``- key`` 形态脏键**——不在 ``DEFAULT_SENSITIVE_FIELDS`` 中，
   敏感值以明文残留，绕过加密。

修复分两步落地：

- **甲**（``48e5eea67``）：丢弃 ``- `` 前缀键，清除脏键。
- **乙**（本文件对应）：引入缩进判定——只认行首无缩进的顶层键，嵌套一律跳过。
  实测全仓 31419 个 md / 24363 个含 frontmatter：敏感字段值变化 **0**、
  ``x-toml-ref`` 只存于嵌套的处数 **0**、``has_source`` 回归 **0**；
  门禁 ``docs`` 错误 2485→2485、警告 4512→4459，``.agents`` 错误 901→901、警告 1252→1246
  ——**只消除误报，不制造新红**。

本文件曾是双轨设计（现状锁定 + ``xfail(strict=True)`` 锁期望）。乙落地后
期望契约全部成为真身，xfail 标记已按设计摘除——**这正是 strict xfail 的用途：
修复后 XPASS 会强制回来清理标记，防止契约静默漂移**。

实测真身（Python 3.14 / 2026-12-10）记录在
``.temp/experiments/20261210-a0-nested-yaml/`` 的探针脚本中，可复跑。
"""

# 版本校验：导入共享库
import sys as _sys
from pathlib import Path as _Path
_lib_parent = _Path(__file__).resolve().parent
while not (_lib_parent / "lib").is_dir():
    _lib_parent = _lib_parent.parent
_sys.path.insert(0, str(_lib_parent / "lib"))

from python310_version_check import enforce_python310

enforce_python310()

import pytest

from lib import frontmatter as fm


class TestNestedYamlTopLevelOnly:
    """乙方案：只认顶层键，嵌套结构一律跳过。"""

    def test_block_object_nested_key_does_not_overwrite_top_level(self):
        """块对象内同名键不再覆盖顶层键（乙已修）。

        ``meta:`` 下的缩进 ``title:`` / ``id:`` 属嵌套内容，整体跳过；
        顶层 ``title`` 保持原值，``meta`` 因值为空不产出。
        """
        text = 'title: "T"\nmeta:\n  title: "Nested"\n  id: "n1"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result == {"title": "T"}

    def test_top_level_wins_regardless_of_order(self):
        """覆盖行为与出现顺序无关——顶层键无论在前在后都胜出。

        乙之前是纯顺序覆盖（后写胜出），与层级无关；乙按层级判定后，
        两种书写顺序得到同一结果。
        """
        top_first = 'title: "Top"\nmeta:\n  title: "Nested"\n'
        nested_first = 'meta:\n  title: "Nested"\ntitle: "Top"\n'
        assert fm.extract_all_yaml_fields(top_first) == {"title": "Top"}
        assert fm.extract_all_yaml_fields(nested_first) == {"title": "Top"}

    def test_list_item_does_not_yield_dirty_key(self):
        """列表项映射（``  - source:``）不产生 ``- source`` 脏键。"""
        text = 'source: "top.md"\nsources:\n  - source: "nested.md"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result == {"source": "top.md"}
        assert not [k for k in result if k.startswith("- ")]

    def test_block_object_continuation_not_collected(self):
        """块对象续行（``    name:``，无 ``- `` 前缀）不再混入顶层。

        这是甲方案未能覆盖、由乙解决的部分。
        """
        text = 'title: "Top Title"\nsources:\n  - url: "https://a"\n    name: "n1"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result == {"title": "Top Title"}

    def test_nested_only_frontmatter_yields_empty(self):
        """仅有嵌套内容的 frontmatter 解析为空字典。

        ``sources:`` 值为空被跳过，其下嵌套内容按层级跳过。
        """
        text = 'sources:\n  - title: "Only Nested"\n'
        assert fm.extract_all_yaml_fields(text) == {}

    def test_pure_nested_config_yields_empty(self):
        """纯嵌套配置（顶层键值为空）解析为空字典。

        真实案例：``projects/xuanspace/.../sphinx-pyscript/index.md`` 的
        ``py-config:`` 下全是缩进块。乙前后均为 ``{}``——不是乙造成的丢失。
        """
        text = (
            "py-config:\n  splashscreen:\n    autoclose: true\n"
            "  packages:\n  - matplotlib\n"
        )
        assert fm.extract_all_yaml_fields(text) == {}

    def test_indentation_marks_nesting(self):
        """缩进即嵌套：两空格缩进的键不进入顶层字段字典。"""
        text = 'title: "T"\n  id: "indented"\n'
        assert fm.extract_all_yaml_fields(text) == {"title": "T"}

    def test_tab_indentation_marks_nesting(self):
        """制表符缩进同样判为嵌套。"""
        text = 'title: "T"\ns:\n\t- source: "tab"\n'
        assert fm.extract_all_yaml_fields(text) == {"title": "T"}

    def test_whole_frontmatter_indented_yields_empty(self):
        """整体缩进的 frontmatter 解析为空——已登记的边界。

        真实文档中未出现此形态；记录以防未来误判为回归。
        """
        text = '  title: "T"\n  version: "1"\n'
        assert fm.extract_all_yaml_fields(text) == {}

    def test_block_list_bare_scalars_skipped(self):
        """块级列表的裸标量项（无冒号）整行被跳过。

        文档化的既有行为：「块级 YAML（块列表、块对象）跳过不解析」。
        """
        text = 'tags:\n  - "a"\n  - "b"\n'
        assert fm.extract_all_yaml_fields(text) == {}

    def test_unquoted_nested_value_also_skipped(self):
        """无引号嵌套值同样跳过——引号不是触发条件。"""
        text = 'title: Top\nsources:\n  - title: Nested\n'
        assert fm.extract_all_yaml_fields(text) == {"title": "Top"}


class TestTopLevelKeyFormsNotMisfiltered:
    """不误伤：值侧与键侧的 ``-`` / 缩进形态须保持原行为。"""

    def test_top_level_dash_key_without_space_is_a_key(self):
        """无缩进 ``-key:``（无空格）是合法顶层键名，保留。

        YAML 中行首 ``-key: v`` 是映射键 ``-key``；行首 ``- key: v`` 才是序列项。
        本函数按此区分，不做额外过滤。
        """
        assert fm.extract_all_yaml_fields('-key: "v"\n') == {"-key": "v"}

    def test_top_level_dash_item_with_space_is_a_sequence(self):
        """无缩进 ``- key:``（带空格）是序列项，不作为顶层字段。"""
        assert fm.extract_all_yaml_fields('- key: "v"\n') == {}

    def test_value_starting_with_dash_preserved(self):
        """值以 ``- `` 开头时完整保留——只判键侧，不动值侧。"""
        assert fm.extract_all_yaml_fields('title: "- not a list"\n') == {
            "title": "- not a list"
        }

    def test_negative_number_value_preserved(self):
        """负数值完整保留。"""
        assert fm.extract_all_yaml_fields("count: -5\n") == {"count": "-5"}

    def test_inline_list_with_dash_elements_preserved(self):
        """行内流列表元素含 ``- `` 时完整解析为列表。"""
        assert fm.extract_all_yaml_fields('tags: ["- a", "- b"]\n') == {
            "tags": ["- a", "- b"]
        }


class TestSensitiveFieldProtection:
    """敏感字段保护：嵌套不得产生绕过加密的路径。"""

    def test_dirty_key_not_in_sensitive_field_set(self):
        """脏键不在敏感字段集合中——这是脏键曾导致明文残留的原因。

        仅比较键名，**不导入 knowledge_crypto**（其依赖 cryptography，
        不在 CI 依赖清单内）。集合内容与
        ``lib/knowledge/knowledge_crypto.py`` 的 ``DEFAULT_SENSITIVE_FIELDS``
        保持一致。
        """
        sensitive = {"author", "source", "source_url", "x-toml-ref"}
        for dirty in ("- source", "- author", "- source_url", "- x-toml-ref"):
            assert dirty not in sensitive

    def test_no_sensitive_field_name_variant_may_escape_encryption(self):
        """敏感字段名不得因嵌套产生绕过加密的变体。"""
        sensitive = {"author", "source", "source_url", "x-toml-ref"}
        text = 'source: "top.md"\nsources:\n  - source: "nested.md"\n'
        result = fm.extract_all_yaml_fields(text)
        variants = {
            k for k in result
            if k.lstrip("- ").strip() in sensitive and k not in sensitive
        }
        assert variants == set()

    def test_no_plaintext_leak(self):
        """嵌套敏感值不以明文残留。

        回归护栏：若未来重新引入脏键，此用例转红。
        """
        pytest.importorskip("cryptography", reason="CI 依赖清单未含 cryptography")
        from lib.knowledge.knowledge_crypto import encrypt_entry

        fields = fm.extract_all_yaml_fields(
            'source: "top.md"\nsources:\n  - source: "nested-secret.md"\n'
        )
        enc_meta, _, is_encrypted = encrypt_entry(
            fields, "正文\n", "internal", b"0" * 32
        )
        assert is_encrypted is True
        assert enc_meta["source"].startswith("enc:")
        assert not [k for k in enc_meta if k.startswith("- ")]
        assert "nested-secret.md" not in str(enc_meta)

    def test_top_level_value_not_silently_rewritten_by_nesting(self):
        """顶层敏感值不再被嵌套同名键静默改写（乙已修）。

        乙之前：``meta:\\n  source:`` 会覆盖顶层 ``source``，且加密往返
        ``valid=True``——完整性校验查不出篡改。乙之后顶层值原样保留。
        """
        pytest.importorskip("cryptography", reason="CI 依赖清单未含 cryptography")
        from lib.knowledge.knowledge_crypto import decrypt_entry, encrypt_entry

        fields = fm.extract_all_yaml_fields(
            'source: "top.md"\nmeta:\n  source: "nested-secret.md"\n'
        )
        assert fields["source"] == "top.md"

        enc_meta, enc_content, _ = encrypt_entry(fields, "正文\n", "internal", b"0" * 32)
        dec_meta, _, _, is_valid = decrypt_entry(enc_meta, enc_content, b"0" * 32)
        assert is_valid is True
        assert dec_meta["source"] == "top.md"
