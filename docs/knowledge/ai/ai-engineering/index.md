# AI Engineering 知识库

本目录存放AI Agent工程化领域的知识库文档。

## 文档列表

| 文档ID | 名称 | 日期 | 核心内容 | 链接 |
|--------|------|------|---------|------|
| loop-engineering-kb-v1 | Loop Engineering标准化知识库 | 2026-08-01 | Harness外层执行机制、五步循环框架、三要素、四项适用标准、双层自动研究、理解债/认知让渡风险 | [loop-engineering-knowledge-base.md](/concepts/loop-engineering-knowledge-base.md) |
| dsh-context-v1 | dsh-context 上下文生命周期可视化插件教程 | 2026-10-10 | DeepSeek Harness 开源插件：四类查看入口、Context Insights/Context 标签页/Context Browser 观测面、安装命令与兼容矩阵时效口径、观测先行治理方法论 | [dsh-context](dsh-context/index.md) |
| orca-bots-v1 | Orca Bots 编排器教程 | 2026-12-10 | Orca 的 bot/worker 分工、连接器、触发器、自治与记忆、远程运行、权限边界及安装适配；含 137 条事实与 P0 信源核验 | [orca-bots](orca-bots/index.md) |
| anthropic-agent-13-steps-v1 | Anthropic 13 步 Agent 落地法教程 | 2026-12-11 | Anthropic FDE 五阶段 13 步企业 Agent 落地手册：两道关卡十条判据、验收六类因素、黄金数据集六条规则、hillclimb 四步、影子模式与上线签核；含 108 条事实与 36 项核验（含三手转述的判据缺失清单） | [anthropic-agent-13-steps](anthropic-agent-13-steps/index.md) |
| ai-compute-and-inference-v1 | 从智能到算力：AI 算力栈与推理工程教程 | 2026-12-11 | 公众号专辑 27 篇（24 篇可读）核验转化：具身/物理 AI、GPT-2→6 五档与 272K 跳档、五阶段生产线、CPU/GPU/TPU/NPU/LPU 光谱、预填充 vs 解码、KV Cache 显存经济学、Agent 五部件与记忆、Coding Agent 九层上下文；含 139 条事实与 24 项 P0 核验 | [ai-compute-and-inference](ai-compute-and-inference/index.md) |
| hundred-x-prompt-v1 | 100 倍提示词：用妄想目标换思考层级 | 2026-12-15 | 公众号文章核验转化：目标量级如何抬升思考层级、四句模板各堵住哪种失败、探索/验证/实现三角分工、`/swarm` 与 Codex Ultra 官方口径对照、六项验证清单与八条反模式；含 82 条事实（含正文 12 张截图逐图转录）与 28 项核验（✅12 / ⚠️14 / ❌2） | [hundred-x-prompt](hundred-x-prompt/index.md) |
| gemini-official-skills-wiki-v1 | Gemini 官方 4 个 Skills 写法解剖与核验教程 | 2026-12-15 | 公众号文章核验转化：一行 `npx skills add` 安装与宿主矩阵、四个 Skill 的机制与边界（前端设计／deep-research／modern-web-guidance／gemini-api-dev）、常驻最小+事实外置+有无对照的「克制式 Skill 写法」六步与七反模式、四层口径核验；含 60 条事实（29 页面事实 + 7 作者主张 + 24 官方核验）与 17 项声明核验（✅10 / ⚠️4 / 单源3） | [gemini-official-skills-wiki](gemini-official-skills-wiki/index.md) |
| agent-ambition-bottleneck-v1 | Agent 野心瓶颈：2×→100× 四级推演、约束三分类与验证阶梯 | 2026-12-15 | 公众号译介核验转化：代码变快后瓶颈迁移到验证/决策/止损、四级量级各自的墙、估算除以 30 的三类约束、待办四象限与五级实验漏斗、四层验证与三信号；含 128 条事实与 25 项核验（✅16 / ⚠️8 / ❌1） | [agent-ambition-bottleneck](agent-ambition-bottleneck/index.md) |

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
ai-compute-and-inference/index
hundred-x-prompt/index
gemini-official-skills-wiki/index
agent-ambition-bottleneck/index
log
```