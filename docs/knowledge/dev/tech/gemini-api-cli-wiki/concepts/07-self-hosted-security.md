---
type: Concept
id: "gemini-api-cli-07-self-hosted-security"
title: "自托管与安全：两种拓扑、七个工具、三道边界"
category: "tech"
description: "Self-Hosted Environments 的执行模型：connect 单 worker 与 poll+serve 控制面分离、7 个内置工具、7 个 provider、lease token 与零 API Key 沙箱；以及 execute_bash 的隔离红线与 egress 控制。"
tags: [gemini-api-cli, self-hosted, security, sandbox]
status: "verified"
date: "2026-11-27"
last_verified: "2026-11-27"
author: "SpecWeave Agent（七概念 R→I→E→V→C）"
summary: "自托管把工具执行放进你控制的算力：connect 单 worker 或 poll+serve 分离；7 个内置工具；生产必须容器/微虚机隔离、沙箱零 Key、egress 白名单。"
sources:
  - id: S10
    resource: /references/source-inventory.md
    title: self-hosted 文档 @ v0.5.0
---

# 自托管与安全

> ⚠️ **先读这条**：`local/` 模式被官方文档标为 **Unsafe**，只适用于一次性开发环境。`execute_bash` 会执行模型生成的任意 shell 命令；文件工具的限制不等于 shell 安全 [F-051]。

## 1. 为什么需要自托管

默认的托管环境里，agent 的工具调用跑在 Google 的算力上。自托管把执行面搬到你控制的容器、微虚机或集群里，同时保持 **100% 出站 HTTPS、无需开放入站端口** [S10]。适合：数据不能出内网、需要访问私有依赖、需要自定义镜像。

## 2. 两种拓扑

### 单 worker：`environments connect`

```bash
gemini-api environments connect \
  --environment-key "$GEMINI_ENVIRONMENT_KEY" \
  --root-dir /workspace \
  --workdir /workspace
```

worker 轮询 `environments:leaseInteractions`，在 `--root-dir` 内执行工具调用。认证用 **scoped environment key**，不用项目级 API Key [F-049]。

### 控制面/沙箱分离：`poll` + `serve`

```bash
# 控制面：持有 Key，领租约，拉起沙箱
gemini-api environments poll --provision-cmd ./provision.sh

# 沙箱内：零 API Key，只拿短期 lease token
gemini-api environments serve \
  --interaction-id "$INTERACTION_ID" \
  --lease-token "$LEASE_TOKEN" \
  --root-dir /workspace --workdir /workspace
```

poller 通过 stdin 把 `v1` JSON（interaction_id、environment_id、lease_token、custom_config）交给 provisioner；沙箱只拿 `lt_v1_...` 短期令牌 [F-049]。

## 3. 七个内置工具

| 类别 | 工具（含别名） | 约束 |
|---|---|---|
| Shell | `execute_bash`（`run_command`、`bash` 等） | 需要 OS/容器/微虚机隔离；`--command-timeout`；输出上限 4 MiB；可用 `--disable-bash` 关闭 |
| 读与搜 | `view_file`/`read_file`、`list_dir`、`grep_search`、`find_by_name` | 经 `os.Root` 限制在 `--root-dir`，阻断 `..` 与逃逸符号链接 |
| 写与改 | `write_to_file`/`write_file`、`replace_file_content`/`edit_file` | 同样限制在 `--root-dir` |

[F-051]

## 4. 七个 provider

Cloud Run、Cloudflare、Daytona、E2B、Fly.io（Sprites & Machines）、Modal、Vercel [F-050]。每个 provider 目录给的是「三步接入」脚本，不是托管服务承诺；官方把它们定位为 reference implementations，问题走 GitHub Issues [S10]。

## 5. 三道边界

1. **隔离边界**：`execute_bash` 只能在容器、微虚机或虚机里跑；裸机 `local/` 仅限一次性环境 [F-051]。
2. **密钥边界**：`connect` 用 `GEMINI_ENVIRONMENT_KEY`；`poll`/`serve` 让沙箱零 Key，只拿 lease token [F-049]。
3. **网络边界**：限制出站流量，阻断云元数据端点 `169.254.169.254/32`；用 `custom_config.egress_policy` 或容器网络策略 [S10]。

## 6. 最小权限清单

- 运行用户用非 root（文档示例 `1000:1000`），`--cap-drop=ALL`，`no-new-privileges` [S10]。
- 不需要 shell 的任务加 `--disable-bash`，只留文件工具。
- 每个环境单独 key，不共用项目级 Key。
- 定期轮换 `environment_key`；创建时只返回一次 [S10]。

## 7. 什么时候不要自托管

- 只是本地试一条命令 → 直接用托管 API，别搭 worker。
- 团队没有容器/网络策略能力 → 自托管的收益抵不过误配风险。
- 需要强合规审计但还没有日志管道 → 先补审计，再谈自托管。

## 相关概念

- [托管 Agent 与异步](05-agent-async.md)
- [边界与模式](08-boundaries-pattern.md)
- [信源登记](../references/source-inventory.md)
