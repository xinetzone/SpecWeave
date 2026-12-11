# AI Engineering 知识库

本目录存放AI Agent工程化领域的知识库文档。

## 文档列表

| 文档ID | 名称 | 日期 | 核心内容 | 链接 |
|--------|------|------|---------|------|
| loop-engineering-kb-v1 | Loop Engineering标准化知识库 | 2026-08-01 | Harness外层执行机制、五步循环框架、三要素、四项适用标准、双层自动研究、理解债/认知让渡风险 | [loop-engineering-knowledge-base.md](/concepts/loop-engineering-knowledge-base.md) |
| dsh-context-v1 | dsh-context 上下文生命周期可视化插件教程 | 2026-10-10 | DeepSeek Harness 开源插件：四类查看入口、Context Insights/Context 标签页/Context Browser 观测面、安装命令与兼容矩阵时效口径、观测先行治理方法论 | [dsh-context](dsh-context/index.md) |
| orca-bots-v1 | Orca Bots 编排器教程 | 2026-12-10 | Orca 的 bot/worker 分工、连接器、触发器、自治与记忆、远程运行、权限边界及安装适配；含 137 条事实与 P0 信源核验 | [orca-bots](orca-bots/index.md) |
| anthropic-agent-13-steps-v1 | Anthropic 13 步 Agent 落地法教程 | 2026-12-11 | Anthropic FDE 五阶段 13 步企业 Agent 落地手册：两道关卡十条判据、验收六类因素、黄金数据集六条规则、hillclimb 四步、影子模式与上线签核；含 108 条事实与 36 项核验（含三手转述的判据缺失清单） | [anthropic-agent-13-steps](anthropic-agent-13-steps/index.md) |

## 配套资产

- **技能工具**：`.agents/skills/loop-engineering-cmd/`（设计验证与知识查询命令行工具）
- **专家角色**：`.agents/roles/loop-engineering-expert/`（Harness架构师专家角色）
- **模式库**：`docs/retrospective/reports/milestone/loop-engineering-patterns-20260801.md`（5个最佳实践+5个反模式）

```{toctree}
:maxdepth: 2

concepts/index
dsh-context/index
orca-bots/index
anthropic-agent-13-steps/index
log
```