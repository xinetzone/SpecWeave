+++
# 此文件由 check-vendor 自动生成，请根据实际情况完善
+++

# Vendor 依赖总览

本目录存放项目引入的外部依赖库。
- **git 子模块**：通过 `.gitmodules` 管理，提交 gitlink 至版本控制，子模块内部文件由各自仓库管理
- **手动管理依赖**：仅提交元数据（README.md/VERSION.md），源码和二进制文件不入库；如放入源码须自行配置 .gitignore 规则

子模块分为两种类型：
- **third_party（第三方只读）**：外部项目，固定 commit，禁止本地修改
- **owned_collab（自有协作）**：团队拥有完全控制权的项目，允许子模块内开发，跟踪分支

## 依赖清单

| 库名称 | 版本 | 类型 | 引入日期 | 用途 |
|---|---|---|---|---|
| flexloop | main@d618849a (子模块) | owned_collab | 2026-06-27 | AgentForge AI Agent 协作框架（自有协作子模块，跟踪 main 分支） |
| ark-cli | main@88313923 (子模块) | third_party | 2026-07-07 | 火山引擎方舟大模型平台 CLI 工具（第三方只读依赖） |
| awesome-okf | main@f6c70627 (子模块) | third_party | 2026-08-06 | 中文OKF（Open Knowledge Format）生态项目，含7个零依赖插件与Skill集 |
| awesome-okf-bundle | main@ebe906b7 (子模块) | third_party | 2026-08-06 | linyiru/awesome-okf 上游 OKF 列表与 bundle 构建器 |
| awesome-okf-kit | main@5e862eeb (子模块) | third_party | 2026-08-06 | OKF bundle 注册表工具集 |
| okf-bundle-template | main@a0883c7b (子模块) | third_party | 2026-08-06 | OKF bundle 发布模板 |
| knowledge-catalog | (子模块) | third_party | 2026-08-06 | Google Cloud Knowledge Catalog 元数据管理平台（第三方只读依赖） |
| jira-skill | v3.29.0@b0dba28 (子模块) | third_party | 2026-08-28 | Netresearch Jira MCP Skill 工具集（Jira CLI 与 Agent Skills，第三方只读依赖） |
| veadk-python | 1.0.10@ffbf295 (子模块) | third_party | 2026-08-29 | 火山引擎 Agent 开发框架（Volcengine Agent Development Kit，veadk-python Wiki 信源，第三方只读依赖） |
| podman-compose | main@e3df1047 (子模块) | third_party | 2026-09-08 | containers 官方容器编排工具链：podman-compose 声明式编排（只读依赖，gitlink pin commit） |
| podman-py | main@5dd81b49 (子模块) | third_party | 2026-09-08 | containers 官方容器编排工具链：podman-py SDK（只读依赖，gitlink pin commit） |
| toolbox | main@81401f64 (子模块) | third_party | 2026-09-08 | containers 官方容器编排工具链：toolbox 工具（只读依赖，gitlink pin commit） |
| netease-youdao/BCEmbedding | N/A@1aa07ea (子模块) | third_party | 2026-09-09 | 网易有道 BCEmbedding 语义 Embedding/RAG 工具链（只读依赖，gitlink pin commit） |
| netease-youdao/Confucius4-TTS | N/A@4fb32c4 (子模块) | third_party | 2026-09-09 | 网易有道 Confucius4-TTS 语音合成（只读依赖，gitlink pin commit） |
| netease-youdao/EmotiVoice | v0.3-17-g59f0f36 (子模块) | third_party | 2026-09-09 | 网易有道 EmotiVoice 情感语音合成（只读依赖，pin commit，HEAD 超前 v0.3 17 commits） |
| netease-youdao/LobsterAI | 2026.9.4@7592cd0 (子模块) | third_party | 2026-09-09 | 网易有道 LobsterAI AI Agent 桌面应用（只读依赖，固定 tag 2026.9.4） |
| netease-youdao/QAnything | v2.0.0-69-g615417a (子模块) | third_party | 2026-09-09 | 网易有道 QAnything 企业级 RAG 问答（只读依赖，pin commit，HEAD 超前 v2.0.0 69 commits） |
| netease-youdao/ScholarClaw | N/A@97bdb5e (子模块) | third_party | 2026-09-09 | 网易有道 ScholarClaw 学术搜索 Agent（只读依赖，gitlink pin commit） |
| WecomTeam/wecom-cli | 1.3.4@1d48b6c (子模块) | third_party | 2026-11-09 | 企业微信官方 CLI（Rust 实现，经 npm `@wecom/cli` 分发；覆盖消息/邮件/文档/表格/待办/日程/会议/微盘/通讯录，内置 14 个 Agent Skills，只读依赖，gitlink pin commit） |
| WecomTeam/wecom-unified | N/A@cae8a5b (子模块) | third_party | 2026-11-09 | 企业微信全能 Skill 套件（wecom-unified SKILL.md + 业务域 references + 辅助脚本，依赖 wecom-cli ≥1.2.1，只读依赖，gitlink pin commit） |
| WecomTeam/wecom-aibot-python-sdk | 1.0.1@6bcb59a (子模块) | third_party | 2026-11-09 | 企业微信智能机器人 Python SDK（WebSocket 长连接、流式回复、模板卡片、事件回调、文件下载解密，只读依赖，gitlink pin commit） |

## 使用说明

1. 新增 git 子模块：`git submodule add <url> vendor/<name>`
2. 新增手动管理依赖：运行 `python .agents/scripts/git-repo/repo-check.py vendor --fix` 创建标准模板
3. 手动管理依赖的每个子目录必须包含 `README.md` 元数据文件
4. 所有依赖版本需同步更新至 `VERSION.md`（标注类型和跟踪分支）
5. 定期运行 `python .agents/scripts/git-repo/repo-check.py vendor --scan-refs` 检查未使用依赖
6. 自有协作子模块开发详见 [VENDOR-INTEGRATION.md](../.agents/VENDOR-INTEGRATION.md)

## 管理规范

详见 [临时依赖管理流程](../.agents/standards/protocols/dependency-management.md) 和 [VENDOR-INTEGRATION.md](../.agents/VENDOR-INTEGRATION.md)
