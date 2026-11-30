---
type: Concept
id: "gemini-api-cli-01-install-auth"
title: "安装与认证：三种装法、四级凭据、先 dry-run"
category: "tech"
description: "从零跑通 gemini-api：按平台选择安装方式、固定 v0.5.0、配置 API Key 的四种位置与优先级、用 whoami 与 dry-run 自证配置正确；含 main 分支 install-skill 尚未发布的版本陷阱。"
tags: [gemini-api-cli, installation, authentication, dry-run]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "三种安装方式（脚本/Go/预编译包）、凭据优先级 flag>env>keyring>config、dry-run 不读钥匙串也不联网；v0.5.0 无 install-skill。"
sources:
  - id: S03
    resource: /references/source-inventory.md
    title: README @ v0.5.0
---

# 安装与认证

> ⚠️ **先看版本**：本教程以 **v0.5.0**（2026-11-20 发布）为准。Google 的 `main` 分支 README 在 2026-11-27 已新增 `gemini-api install-skill`，但该命令**不在 v0.5.0 的二进制里**；照着 main 的 README 装 release 版会得到 `unknown command "install-skill"` [F-050]。

## 1. 安装

### macOS / Linux

```bash
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
```

脚本默认装到 `/usr/local/bin`，无写权限时改用 `~/.local/bin`；要固定版本：

```bash
GEMINI_VERSION=v0.5.0 curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
```

[F-009]

### Windows（PowerShell）

```powershell
iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
```

[F-010]

### Go

```bash
go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@v0.5.0
```

`@latest` 会拿最新 tag；`@main` 需要 Go 1.26.10+ 并构建开发版 [F-011]。

### 预编译包

Releases 页提供 macOS/Linux/Windows 压缩包，解压后把 `gemini-api` 放进 `PATH` [F-012]。

## 2. 配置 API Key 的四种位置

按解析优先级从高到低 [F-016]：

| 优先级 | 位置 | 写法 | 适用 |
|---|---|---|---|
| 1 | 命令行 flag | `--api-key sk-...` | 一次性调试；会进 shell 历史，慎用 |
| 2 | 环境变量 | `export GEMINI_API_KEY=...` | CI、容器、Agent 子进程 |
| 3 | 系统钥匙串 | `gemini-api configure --api-key ...` | 个人工作站（macOS Keychain / Secret Service / Windows Credential Manager）[F-015] |
| 4 | 配置文件 | `~/.config/gemini-api/config.yaml` | 无钥匙串环境；可用 `--no-keyring` 强制走这里 [F-014] |

> **安全提示**：不要把 Key 写进命令示例、截图或提交记录。CI 用环境变量或密钥管理服务注入；本地优先钥匙串。

## 3. 自证配置正确

```bash
gemini-api whoami                      # 看当前认证方式、来源与全局参数
gemini-api generate "Hello" --dry-run  # 只校验、不联网、不读钥匙串
gemini-api generate "Hello"            # 真正调用
```

`--dry-run` 会打印解析后的 HTTP 请求，凭据打码；它明确跳过钥匙串读取，避免锁屏时卡住 [F-016][F-017]。`whoami` 会告诉你 Key 来自 flag、env、keyring 还是 config [F-017]。

## 4. 常见安装故障

| 症状 | 原因 | 处理 |
|---|---|---|
| `command not found: gemini-api` | `~/.local/bin` 不在 `PATH` | 把 `export PATH="$HOME/.local/bin:$PATH"` 写进 shell rc |
| `unknown command "install-skill"` | 装的是 v0.5.0，命令来自 main README | 忽略该节，直接把 Agent 指令块写进 `AGENTS.md`/`CLAUDE.md` [F-050] |
| `exit code 3` | 认证/授权失败 | 跑 `whoami` 确认 Key 来源；检查 Key 是否属于当前项目 [F-047] |
| `exit code 2` | 用法或校验错误 | 用 `gemini-api <cmd> --usage` 查正确 flag [F-045] |
| 锁屏后命令卡住 | 钥匙串读取被阻塞 | 加 `--no-keyring`，或把 Key 放环境变量 [F-015] |

## 5. 给宿主 Agent 的最小指令

v0.5.0 没有 `install-skill`，因此把下面这段手动放进宿主的指令文件（`AGENTS.md`、`CLAUDE.md` 或等价配置）[S03]：

```text
You have access to gemini-api through the shell.
Use it to call Gemini models, generate or edit media, analyze files, or launch managed agents.
1. Inspect --help or --usage to choose a command, and --schema when building a --body payload.
2. Preview API calls with --dry-run.
3. For discrete JSON, pass --stream=false --output-format json.
4. Capture returned file paths and interaction IDs to continue multi-step tasks.
```

## 相关概念

- [命令地图](02-command-map.md)
- [机器接口](06-machine-interface.md)
- [P0 核验报告](../references/verification.md)
