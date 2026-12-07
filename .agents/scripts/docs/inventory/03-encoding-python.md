---
id: "scripts-inventory-encoding-python"
title: "编码与Python环境（概念归属 21 = 物理落点 19 + 留根 2）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/03-encoding-python.toml"
---
# 编码与Python环境（概念归属 21 = 物理落点 19 + 留根 2）


| 脚本 | 职责 |
|---|---|
| `check-encoding.ps1` | Windows PowerShell 编码诊断 |
| `check-powershell-pipe-safety.py` | 检查 Windows PowerShell 文本管道写中文文档的高风险模式。 |
| `check-pwsh7-compliance.py` | PowerShell 7 合规性检查脚本。 |
| `check-python310-compliance.py` | Python 3.10+ 合规性检查脚本。 |
| `check-rules-id-uniqueness.ps1` | 规则文档 id 唯一性检查（PowerShell 7） |
| `constants.py` | 脚本共用常量 |
| `fix-screenshot-tool.ps1` | 截图工具配置修复 |
| `fix-screenshot.cmd` | 截图工具编码修复（chcp 65001） |
| `Install-Profile.ps1` | 安装 PowerShell Profile |
| `normalize-eol.ps1` | 行尾归一（PowerShell） |
| `normalize-eol.sh` | 行尾归一（Bash） |
| `pickle_diagnosis_checklist.py` | DataLoader Pickle 序列化问题诊断检查清单脚本 |
| `profile.ps1` | PowerShell 会话启动配置 |
| `safe-kill.py` | 安全进程终止工具 |
| `setup-cmd-utf8.ps1` | CMD UTF-8 环境配置 |
| `setup-utf8-env.ps1` | UTF-8 环境变量配置 |
| `sitecustomize.py` | Python 启动时自动执行的站点定制模块，配置 UTF-8 编码环境。 |
| `test-encoding-safety.ps1` | 编码安全测试 |
| `verify-batch2-lib.py` | lib/ 共享库 Python 3.10+ 迁移验证 |
| `verify-encoding.ps1` | UTF-8 编码验证 |
| `verify-sitecustomize-autoload.py` | sitecustomize.py 自动加载验证脚本。 |
