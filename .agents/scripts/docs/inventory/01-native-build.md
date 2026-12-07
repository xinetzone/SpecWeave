---
id: "scripts-inventory-native-build"
title: "原生扩展构建（11）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/01-native-build.toml"
---
# 原生扩展构建（11）


| 脚本 | 职责 |
|---|---|
| `build_caffe_ffi.bat` | Windows 批处理入口，转调 build_caffe_ffi.ps1 |
| `build_caffe_ffi.ps1` | caffe-ffi C++ 扩展构建（薄包装，转调通用构建器） |
| `build_demo_ffi.ps1` | demo-ffi C++ 扩展构建（薄包装） |
| `build_native_ext.ps1` | 通用原生 C++ 扩展构建器（scikit-build-core + MSVC） |
| `build_npu_ffi.ps1` | npu-ffi C++ 扩展构建（薄包装） |
| `build_xuan_ext_demo.ps1` | xuan-ext-demo C/C++ 扩展构建（薄包装） |
| `check-cmake-naming.py` | 版本校验：导入共享库 |
| `check_conda_recipe.py` | Conda Recipe 配置自动化检查脚本 |
| `test-dockerfiles.ps1` | Dockerfile 合法性与构建测试 |
| `verify_caffe_ffi.ps1` | caffe-ffi 构建产物加载与功能验证 |
| `verify_native_ext.ps1` | 通用原生扩展构建产物验证 |
