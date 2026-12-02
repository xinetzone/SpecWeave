"""xmnn-deploy-kit 交付树守卫（交付侧派生构建期 root + devuser 双跑）。

运行方式（基底镜像 base env cp314 GIL 解释器）：
  /opt/conda/bin/python /opt/deploykit-smoke/_tree_smoke.py

职责：校验**派生镜像内**交付树已落位 /opt/xmnn_deploy_kit 且结构完整。
与 wheel 载荷守卫 _runtime_smoke.py 不同：本守卫不做 pip 安装校验（树载荷不走
`pip install`），只断言目录树落位、包标记、版本单一来源文件与离线资产齐备。

任何断言失败即非零退出（派生构建 RUN 失败、run --rm 冒烟失败）。
"""

import re
import sys
from pathlib import Path

TREE_ROOT = Path("/opt/xmnn_deploy_kit")
SETTINGS = TREE_ROOT / "tasks/python/xmsdk/settings.toml"

failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    mark = "  [OK]" if ok else "  [FAIL]"
    print(f"{mark} {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def first_match(pattern: str) -> Path | None:
    hits = sorted(TREE_ROOT.glob(pattern))
    return hits[0] if hits else None


print("== 1. 交付树根目录 ==")
check("交付树已落位 /opt/xmnn_deploy_kit", TREE_ROOT.is_dir(), str(TREE_ROOT))

print("\n== 2. 包标记（settings.toml [path] pkg_markers）==")
for marker in ("README.md", "cpp_examples"):
    check(f"包标记存在 {marker}", (TREE_ROOT / marker).exists())

print("\n== 3. 版本单一来源文件 ==")
check("settings.toml 存在", SETTINGS.is_file(), str(SETTINGS))
version = ""
if SETTINGS.is_file():
    text = SETTINGS.read_text(encoding="utf-8", errors="replace")
    m = re.search(r'(?ms)^\[release\].*?^\s*version\s*=\s*"([^"]+)"', text)
    version = m.group(1) if m else ""
    check("settings.toml [release] version 可解析", bool(version),
          version or "未找到 [release] version")

print("\n== 4. 离线资产：基座归档 + 载荷 wheel + 校验和 ==")
base_archive = first_match("xmflow_assets/containers/xmflow-base-*.tar.zst")
check("基座归档 xmflow-base-*.tar.zst 存在", base_archive is not None,
      str(base_archive) if base_archive else "未找到")
wheel = first_match("xmflow_assets/wheels/xmnn-*.whl")
check("载荷 wheel xmnn-*.whl 存在", wheel is not None,
      str(wheel) if wheel else "未找到")
check("containers/CHECKSUMS 存在",
      (TREE_ROOT / "xmflow_assets/containers/CHECKSUMS").is_file())
check("wheels/CHECKSUMS 存在",
      (TREE_ROOT / "xmflow_assets/wheels/CHECKSUMS").is_file())

print("\n== 5. xmsdk CLI 入口（tasks/python/xmsdk）==")
check("xmsdk 包目录存在", (TREE_ROOT / "tasks/python/xmsdk").is_dir())

print("")
print(f"(记录: 交付版本 {version or '未知'})")
if failures:
    print(f"[FAIL] 交付树守卫未通过：{len(failures)} 项 — {failures}")
    sys.exit(1)
print("[OK] xmnn-deploy-kit tree smoke all passed (/opt/xmnn_deploy_kit)")
