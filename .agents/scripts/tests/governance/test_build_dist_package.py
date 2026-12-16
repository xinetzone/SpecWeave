"""非 GitHub 分发包构建器（build-dist-package.py）单元测试。

覆盖：
- dist-profiles.toml 声明式配置完整性
- 安全门禁 fail-closed 拦截（私域前缀、敏感文件名、违禁二进制后缀、路径穿越、超限体积）
- starter / prompt-pack 两档干跑（零写盘）与真实打包 + 解压全量验真
- 确定性构建（同输入产同 SHA256）
- 篡改与断链负向检测（证明验真门禁非摆设）
- Python 红线守卫（禁止 from __future__ import annotations）
"""

import ast
import importlib.util
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = Path(__file__).resolve().parents[4]
SCRIPT_PATH = SCRIPTS_DIR / "external-integration" / "build-dist-package.py"
CONFIG_PATH = REPO_ROOT / ".agents" / "config" / "dist-profiles.toml"


def _load_module():
    spec = importlib.util.spec_from_file_location("build_dist_package", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def dist_mod():
    return _load_module()


def test_config_loads_and_declares_required_profiles(dist_mod) -> None:
    cfg = dist_mod.load_config(CONFIG_PATH)
    assert "starter" in cfg["profiles"]
    assert "prompt-pack" in cfg["profiles"]
    assert ".exe" in cfg["security"]["forbidden_extensions"]
    assert ".chaos/" in cfg["security"]["forbidden_prefixes"]
    assert "playground/" in cfg["security"]["forbidden_prefixes"]


@pytest.mark.parametrize(
    ("rel_path", "size_bytes", "expected_keyword"),
    [
        (".chaos/out/secret.md", 128, "禁止目录前缀"),
        ("playground/private/note.md", 128, "禁止目录前缀"),
        (".temp/exports/20261216-x/a.md", 128, "禁止目录前缀"),
        (".git/config", 128, "禁止目录前缀"),
        (".env", 64, "禁止敏感文件名"),
        (".agents/skills/demo/tool.exe", 512, "禁止文件后缀"),
        (".agents/skills/demo/video.mp4", 512, "禁止文件后缀"),
        ("../outside.md", 64, "非法路径"),
        (".agents/standards/rules/huge.md", 3 * 1024 * 1024, "单文件超体积上限"),
    ],
)
def test_security_gate_blocks_unsafe_entries(
    dist_mod, rel_path: str, size_bytes: int, expected_keyword: str
) -> None:
    cfg = dist_mod.load_config(CONFIG_PATH)
    errs = dist_mod.validate_security_entry(rel_path, size_bytes, cfg["security"])
    assert errs, f"预期拦截 {rel_path}，但未报错"
    assert any(expected_keyword in err for err in errs), f"报错不含 {expected_keyword}: {errs}"


def test_default_out_dir_matches_temp_lifecycle_convention(dist_mod) -> None:
    fixed_dt = datetime(2026, 12, 16, 8, 0, 0, tzinfo=timezone.utc)
    out = dist_mod.default_out_dir(REPO_ROOT, now_utc=fixed_dt)
    rel = out.relative_to(REPO_ROOT).as_posix()
    assert rel == ".temp/exports/20261216-specweave-dist"


def test_dry_run_writes_nothing_and_passes_both_profiles(dist_mod, tmp_path: Path) -> None:
    out_dir = tmp_path / "should-not-exist"
    rc = dist_mod.main(
        [
            "--profile",
            "all",
            "--out-dir",
            str(out_dir),
            "--version",
            "2026.12.16-test",
            "--dry-run",
            "--json",
        ]
    )
    assert rc == 0
    assert not out_dir.exists(), "--dry-run 模式不得创建输出目录或写入任何产物"


def test_cli_human_output_succeeds_without_json_flag(dist_mod, tmp_path: Path, capsys) -> None:
    out_dir = tmp_path / "human-dry-run"
    rc = dist_mod.main(
        [
            "--profile",
            "all",
            "--out-dir",
            str(out_dir),
            "--version",
            "2026.12.16-test",
            "--dry-run",
        ]
    )
    assert rc == 0
    captured = capsys.readouterr()
    assert "检查摘要" in captured.out
    assert not out_dir.exists()


def test_starter_build_produces_verified_self_contained_zip(dist_mod, tmp_path: Path) -> None:
    cfg = dist_mod.load_config(CONFIG_PATH)
    res = dist_mod.build_profile(
        repo_root=REPO_ROOT,
        cfg=cfg,
        profile="starter",
        out_dir=tmp_path,
        version="2026.12.16",
        dry_run=False,
        keep_unpacked=True,
        built_at_utc="2026-12-16T00:00:00Z",
    )
    assert res.ok, f"starter 构建失败: {res.errors}"
    assert res.zip_path is not None and res.zip_path.is_file()
    assert res.unpacked_dir is not None and res.unpacked_dir.is_dir()
    assert res.raw_bytes < cfg["profiles"]["starter"]["max_total_bytes"]

    # 校验启动协议 3 个锚点与关键文件均存在
    agents_text = (res.unpacked_dir / "AGENTS.md").read_text(encoding="utf-8")
    for anchor in ("启动协议", "文档边界", "内容敏感度预检"):
        assert anchor in agents_text, f"分发版 AGENTS.md 缺少锚点: {anchor}"

    assert (res.unpacked_dir / "00-点我开始使用.md").is_file()
    assert (res.unpacked_dir / "CLAUDE.md").is_file()
    assert (res.unpacked_dir / ".agents" / "context-routing.md").is_file()
    assert (res.unpacked_dir / ".agents" / "skills" / "README.md").is_file()

    manifest = json.loads((res.unpacked_dir / "MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["profile"] == "starter"
    assert manifest["file_count"] == len(manifest["files"])


def test_prompt_pack_build_produces_verified_web_ready_zip(dist_mod, tmp_path: Path) -> None:
    cfg = dist_mod.load_config(CONFIG_PATH)
    res = dist_mod.build_profile(
        repo_root=REPO_ROOT,
        cfg=cfg,
        profile="prompt-pack",
        out_dir=tmp_path,
        version="2026.12.16",
        dry_run=False,
        keep_unpacked=True,
        built_at_utc="2026-12-16T00:00:00Z",
    )
    assert res.ok, f"prompt-pack 构建失败: {res.errors}"
    assert res.zip_path is not None and res.zip_path.is_file()
    assert res.unpacked_dir is not None and res.unpacked_dir.is_dir()
    assert res.raw_bytes < cfg["profiles"]["prompt-pack"]["max_total_bytes"]

    expected_files = [
        "00-点我开始使用.md",
        "01-SpecWeave-全合一提示词.md",
        "02-角色团队提示词库.md",
        "03-七概念方法论手册.md",
        "04-高频工作流与检查单.md",
        "LICENSE",
        "MANIFEST.json",
    ]
    for fname in expected_files:
        assert (res.unpacked_dir / fname).is_file(), f"prompt-pack 缺少文件: {fname}"

    # 确认无隐藏 .agents 目录，网页聊天框用户开箱即拖
    assert not (res.unpacked_dir / ".agents").exists()

    # 编译产物正文不应残留内部 x-toml-ref frontmatter
    roles_text = (res.unpacked_dir / "02-角色团队提示词库.md").read_text(encoding="utf-8")
    assert "x-toml-ref:" not in roles_text


def test_deterministic_zip_produces_identical_sha256(dist_mod, tmp_path: Path) -> None:
    cfg = dist_mod.load_config(CONFIG_PATH)
    out1 = tmp_path / "run1"
    out2 = tmp_path / "run2"
    r1 = dist_mod.build_profile(
        repo_root=REPO_ROOT,
        cfg=cfg,
        profile="prompt-pack",
        out_dir=out1,
        version="2026.12.16",
        built_at_utc="2026-12-16T00:00:00Z",
    )
    r2 = dist_mod.build_profile(
        repo_root=REPO_ROOT,
        cfg=cfg,
        profile="prompt-pack",
        out_dir=out2,
        version="2026.12.16",
        built_at_utc="2026-12-16T00:00:00Z",
    )
    assert r1.ok and r2.ok
    assert r1.zip_sha256 == r2.zip_sha256


def test_verify_built_zip_detects_tampering_and_broken_link(dist_mod, tmp_path: Path) -> None:
    cfg = dist_mod.load_config(CONFIG_PATH)
    root_name = "specweave-prompt-pack-v0.0.1"
    payload = {
        "00-点我开始使用.md": "[坏链接](not-exists.md)\n".encode("utf-8"),
        "01-SpecWeave-全合一提示词.md": "# 正常内容\n".encode("utf-8"),
    }
    manifest_bytes = dist_mod.build_manifest_bytes(
        "prompt-pack", "0.0.1", "abc1234", "2026-12-16T00:00:00Z", cfg, payload
    )
    payload["MANIFEST.json"] = manifest_bytes

    # 篡改 01 文件但不更新 MANIFEST.json，且 00 文件含断链
    payload["01-SpecWeave-全合一提示词.md"] = "# 被篡改的内容\n".encode("utf-8")
    zip_path = tmp_path / f"{root_name}.zip"
    sha = dist_mod.write_deterministic_zip(zip_path, root_name, payload)

    errs = dist_mod.verify_built_zip(
        zip_path=zip_path,
        root_folder_name=root_name,
        expected_zip_sha256=sha,
        security_cfg=cfg["security"],
        entry_docs=["00-点我开始使用.md", "01-SpecWeave-全合一提示词.md"],
    )
    assert any("SHA256 与 MANIFEST.json 不一致" in e for e in errs), f"未检出篡改: {errs}"
    assert any("断链目标不存在" in e for e in errs), f"未检出断链: {errs}"

    # 顺带确认写入 ZIP 成员均为正常文件
    with zipfile.ZipFile(zip_path, "r") as zf:
        assert len(zf.namelist()) == 3


def test_main_generates_verified_readme_with_unpacked_links(dist_mod, tmp_path: Path, capsys) -> None:
    out_dir = tmp_path / "dist-all"
    rc = dist_mod.main(
        [
            "--profile",
            "all",
            "--out-dir",
            str(out_dir),
            "--version",
            "2026.12.16",
            "--keep-unpacked",
            "--json",
        ]
    )
    assert rc == 0
    data = json.loads(capsys.readouterr().out)
    assert data["readme"] is not None
    assert data["readme_errors"] == []

    readme = out_dir / "README.md"
    assert readme.is_file()
    text = readme.read_text(encoding="utf-8")
    assert "specweave-starter-v2026.12.16.zip" in text
    assert "specweave-prompt-pack-v2026.12.16.zip" in text
    assert "01-SpecWeave-全合一提示词.md" in text
    for item in data["results"]:
        assert item["zip_sha256"] in text
    assert dist_mod.check_markdown_relative_links(out_dir, ["README.md"]) == []


def test_main_generates_verified_readme_without_unpacked_single_profile(
    dist_mod, tmp_path: Path, capsys
) -> None:
    out_dir = tmp_path / "dist-single"
    rc = dist_mod.main(
        [
            "--profile",
            "prompt-pack",
            "--out-dir",
            str(out_dir),
            "--version",
            "2026.12.16",
            "--json",
        ]
    )
    assert rc == 0
    data = json.loads(capsys.readouterr().out)
    assert data["readme"] is not None
    assert data["readme_errors"] == []

    readme = out_dir / "README.md"
    text = readme.read_text(encoding="utf-8")
    assert "specweave-prompt-pack-v2026.12.16.zip" in text
    assert "specweave-starter-v2026.12.16.zip" not in text
    assert "specweave-prompt-pack-v2026.12.16/00-点我开始使用.md" not in text
    assert dist_mod.check_markdown_relative_links(out_dir, ["README.md"]) == []


def test_no_future_annotations_in_script_and_test() -> None:
    """遵循仓库 Python 红线：禁止引入 from __future__ import annotations。"""
    for py_file in (SCRIPT_PATH, Path(__file__).resolve()):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module == "__future__":
                imported = [alias.name for alias in node.names]
                assert "annotations" not in imported, f"{py_file} 不允许导入 future annotations"
