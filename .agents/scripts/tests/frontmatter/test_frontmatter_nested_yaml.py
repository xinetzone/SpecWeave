"""lib.frontmatter 嵌套 YAML 行为单元测试（A-1 基线）。

背景：``extract_all_yaml_fields`` 逐行按首个冒号切分键值，**完全不看缩进层级**。
由此产生两类缺陷（A-0 统计：9 个直接调用文件 / 27 处命中 / 23 个间接下游）：

1. **顶层键被嵌套同名键静默覆盖**（块对象形态）——且覆盖后加密/解密往返
   ``valid=True``，完整性校验无法发现；``x-toml-ref`` 被覆盖会静默篡改元数据镜像指向。
2. **列表项产生 ``- key`` 形态脏键**——不在 ``DEFAULT_SENSITIVE_FIELDS`` 中，
   敏感值以明文残留，绕过加密。

本文件采用双轨设计，避免与 CI 冲突（``ci-quality-gates.yml`` 第 63 行跑全量 tests/）：

- ``TestNestedYamlCurrentBehavior``：**现状锁定**，断言当前真实行为（含缺陷），
  作为 A-1 改动的回归护栏。改动实现时必须同步更新这些断言。
- ``TestNestedYamlExpectedBehavior``：标记 ``xfail(strict=True)``，断言期望契约。
  A-1 修复后这些用例会 XPASS 并**使 CI 变红**，强制摘除标记——防止契约静默漂移。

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


class TestNestedYamlCurrentBehavior:
    """现状锁定：当前真实行为。

    A-1（清脏键）已落地：列表项映射不再产生 ``- key`` 脏键。
    仍存在的缺陷：块对象（``meta:\\n  title:``）嵌套同名键仍会覆盖顶层键，
    属 A-1 乙方案（引入缩进状态机）范围，待加密往返基线就绪后处理。
    """

    def test_block_object_nested_key_overwrites_top_level(self):
        """块对象内同名键覆盖顶层键——尚未修复（A-1 乙方案范围）。

        ``meta:`` 下的缩进 ``title:`` 被当作顶层键处理，覆盖先前的顶层值。
        顺序敏感：顶层在前时被覆盖（D 情形反之）。
        """
        text = 'title: "T"\nmeta:\n  title: "Nested"\n  id: "n1"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result["title"] == "Nested"
        assert result["id"] == "n1"
        assert "meta" not in result

    def test_order_reversal_top_level_wins_when_last(self):
        """顶层键出现在嵌套块之后时，顶层值胜出（后写覆盖）。

        与上一条合起来说明：当前行为是**纯顺序覆盖**，与层级无关。
        """
        text = 'sources:\n  - title: "Nested"\ntitle: "Top"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result["title"] == "Top"

    def test_list_item_no_longer_yields_dirty_key(self):
        """A-1 已修：列表项映射不再产生 ``- key`` 脏键。

        列表项（``  - source:``）属块级列表嵌套内容，按既有约定跳过。
        顶层 ``source`` 不受影响。
        """
        text = 'source: "top.md"\nsources:\n  - source: "nested.md"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result["source"] == "top.md"
        assert not [k for k in result if k.startswith("- ")]

    def test_list_item_nested_keys_not_collected(self):
        """A-1 已修：列表项行（``- key:``）不再产生脏键。

        但**块对象续行**（``    name:``，无 ``- `` 前缀）仍会混入顶层——
        这是甲方案（仅丢弃 ``- `` 前缀键）的真实边界，属乙方案范围。
        """
        text = 'title: "Top Title"\nsources:\n  - url: "https://a"\n    name: "n1"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result["title"] == "Top Title"
        # 甲方案已清除列表项脏键
        assert not [k for k in result if k.startswith("- ")]
        # 块对象续行仍混入顶层（乙方案待修）
        assert result["name"] == "n1"

    def test_nested_only_frontmatter_yields_empty(self):
        """A-1 已修：仅有列表项内容的 frontmatter 解析为空字典。

        ``sources:`` 值为空被跳过，其下列表项按块级约定跳过。
        """
        text = 'sources:\n  - title: "Only Nested"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result == {}

    def test_indentation_is_ignored_entirely(self):
        """缩进不参与层级判定——两空格缩进的键等同顶层键。

        这是块对象覆盖缺陷的根因：实现无任何缩进状态机。
        """
        text = 'title: "T"\n  id: "indented"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result == {"title": "T", "id": "indented"}

    def test_block_list_bare_scalars_skipped(self):
        """块级列表的裸标量项（无冒号）整行被跳过，结果为空。

        文档化的既有行为：「块级 YAML（块列表、块对象）跳过不解析」。
        """
        text = 'tags:\n  - "a"\n  - "b"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result == {}

    def test_dash_without_space_is_not_filtered(self):
        """V-1 登记边界：``-key:``（无空格）不属列表项，不过滤。

        甲方案的过滤条件是 ``key.startswith('- ')``（带空格），依赖 YAML
        列表项必须有空格。这不是回归——修复前后行为一致，属既有缺陷，
        由乙方案（缩进状态机）一并解决。

        同时确认不会误伤：值侧负号、引号内 ``- ``、行内列表元素均不受影响。
        """
        # 不误伤：无空格 ``-key`` 仍作为键保留
        assert fm.extract_all_yaml_fields('list:\n  -key: "v"\n') == {"-key": "v"}
        # 不误伤：值以 ``- `` 开头
        assert fm.extract_all_yaml_fields('title: "- not a list"\n') == {
            "title": "- not a list"
        }
        # 不误伤：负数值
        assert fm.extract_all_yaml_fields("count: -5\n") == {"count": "-5"}
        # 不误伤：行内列表元素含 ``- ``
        assert fm.extract_all_yaml_fields('tags: ["- a", "- b"]\n') == {
            "tags": ["- a", "- b"]
        }
        # 正确过滤：制表符缩进的列表项
        assert fm.extract_all_yaml_fields('title: "T"\ns:\n\t- source: "tab"\n') == {
            "title": "T"
        }

    def test_unquoted_list_item_also_skipped(self):
        """A-1 已修：无引号列表项同样跳过——引号不是触发条件。"""
        text = 'title: Top\nsources:\n  - title: Nested\n'
        result = fm.extract_all_yaml_fields(text)
        assert result == {"title": "Top"}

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

    def test_no_plaintext_leak_after_fix(self):
        """A-1 已修：脏键消失后，嵌套敏感值不再以明文残留。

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
        # 嵌套敏感值不再进入 metadata，无明文残留
        assert not [k for k in enc_meta if k.startswith("- ")]
        assert "nested-secret.md" not in str(enc_meta)

    def test_overwritten_top_level_value_survives_roundtrip_undetected(self):
        """被覆盖的顶层值经加密往返后 ``valid=True``——完整性校验查不出篡改。

        块对象覆盖缺陷（乙方案）比脏键更隐蔽：不是泄漏，而是静默改写元数据。
        """
        pytest.importorskip("cryptography", reason="CI 依赖清单未含 cryptography")
        from lib.knowledge.knowledge_crypto import decrypt_entry, encrypt_entry

        fields = fm.extract_all_yaml_fields(
            'source: "top.md"\nmeta:\n  source: "nested-secret.md"\n'
        )
        assert fields["source"] == "nested-secret.md"
        enc_meta, enc_content, _ = encrypt_entry(fields, "正文\n", "internal", b"0" * 32)
        dec_meta, _, _, is_valid = decrypt_entry(enc_meta, enc_content, b"0" * 32)
        assert is_valid is True
        assert dec_meta["source"] == "nested-secret.md"


class TestNestedYamlExpectedBehavior:
    """期望契约。

    A-1 甲方案（清脏键）已落地，对应用例已转为普通断言。
    余下用例标记 ``xfail(strict=True)``，属 A-1 乙方案（引入缩进状态机）范围，
    因 ``cryptography`` 不在 CI 依赖清单、加密往返基线尚未就绪而暂缓。

    乙方案落地后这些用例会 XPASS 并使 CI 变红，强制摘除标记——
    防止契约静默漂移。
    """

    def test_list_item_must_not_yield_dirty_key(self):
        """A-1 甲方案已修：列表项不得产生 ``- key`` 脏键。"""
        text = 'source: "top.md"\nsources:\n  - source: "nested.md"\n'
        result = fm.extract_all_yaml_fields(text)
        assert not [k for k in result if k.startswith("- ")]
        assert result["source"] == "top.md"

    def test_no_sensitive_field_name_variant_may_escape_encryption(self):
        """A-1 甲方案已修：敏感字段名不得因嵌套产生绕过加密的变体。"""
        sensitive = {"author", "source", "source_url", "x-toml-ref"}
        text = 'source: "top.md"\nsources:\n  - source: "nested.md"\n'
        result = fm.extract_all_yaml_fields(text)
        variants = {
            k for k in result
            if k.lstrip("- ").strip() in sensitive and k not in sensitive
        }
        assert variants == set()

    @pytest.mark.xfail(
        strict=True,
        reason="A-1 乙方案待修：块对象嵌套同名键仍会覆盖顶层键",
    )
    def test_nested_key_must_not_overwrite_top_level(self):
        text = 'title: "T"\nmeta:\n  title: "Nested"\n  id: "n1"\n'
        result = fm.extract_all_yaml_fields(text)
        assert result["title"] == "T"

    @pytest.mark.xfail(
        strict=True,
        reason="A-1 乙方案待修：覆盖行为须与出现顺序无关",
    )
    def test_top_level_value_must_win_regardless_of_order(self):
        """顶层键无论出现在嵌套块之前还是之后，都必须胜出。

        用块对象形态（列表形态已被甲方案修好，不足以暴露顺序敏感性）。
        """
        top_first = 'title: "Top"\nmeta:\n  title: "Nested"\n'
        nested_first = 'meta:\n  title: "Nested"\ntitle: "Top"\n'
        assert fm.extract_all_yaml_fields(top_first)["title"] == "Top"
        assert fm.extract_all_yaml_fields(nested_first)["title"] == "Top"

    @pytest.mark.xfail(
        strict=True,
        reason="A-1 乙方案待修：块对象内缩进键不得混入顶层字段字典",
    )
    def test_nested_keys_must_not_leak_into_top_level(self):
        text = 'title: "Top Title"\nmeta:\n  name: "n1"\n'
        result = fm.extract_all_yaml_fields(text)
        assert "name" not in result
