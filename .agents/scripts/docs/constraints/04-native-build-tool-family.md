---
id: "scripts-constraints-native-build-tool-family"
title: "原生扩展构建工具族（归属待定，勿归档）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/constraints/04-native-build-tool-family.toml"
---
# 原生扩展构建工具族（归属待定，勿归档）


根目录 8 个脚本构成**完整工具族**，不是散落的治理脚本：

| 脚本 | 角色 |
|---|---|
| `build_native_ext.ps1` | 通用构建器（scikit-build-core + MSVC），经 `lib/NativeBuild.psm1` 自动发现项目/conda/VS |
| `build_caffe_ffi.ps1` / `build_npu_ffi.ps1` / `build_demo_ffi.ps1` / `build_xuan_ext_demo.ps1` | 薄包装，各自 `Join-Path $PSScriptRoot "build_native_ext.ps1"` 调用通用构建器并传入项目名 |
| `verify_native_ext.ps1` / `verify_caffe_ffi.ps1` | 构建产物验证 |
| `build_caffe_ffi.bat` | Windows 批处理入口，转调 `.ps1` |

**归属问题**：这族工具服务于具体应用（`caffe-ffi` / `npu-ffi` / `demo-ffi` / `xuan-ext-demo`），但 4 个目标项目中有 5 个位于 `projects/` submodule，按 AGENTS.md「submodule ❌ 不可直接修改」无法迁出，故暂留本目录。

**为何不可归档**（2026-12-05 复核）：

- `tests/powershell/test_build_scripts.Tests.ps1`（991 行，117 用例）以 `$script:repoScripts` 硬编码在本目录定位这 8 个脚本，含 60+ 处存在性与内容断言；归档即整套 Pester 失效。
- 该测试套件于 `ced2425d1` 随「按被测物族重组测试目录」一并维护，并新增 `tests/governance/test_layout_contract.py` 把「锚点必须解析到 `.agents/scripts`」固化为断言。
- `data/mermaid-baseline.json` 含 2 处 `build_native_ext.ps1` 基线条目，移动会触发 Mermaid 增量基线门禁。

> 该族**未接入 CI**（`.github/workflows` 与 `ci-check.ps1` 均无 Pester 调用），需手动运行：`pwsh -NoProfile -Command "Invoke-Pester -Path .agents/scripts/tests/powershell/test_build_scripts.Tests.ps1 -Output Detailed"`。未接 CI 是接入缺口，不是废弃信号。
