# specweave-bridges — 宿主入口桥

把 SpecWeave 工作区的 `AGENTS.md` + `.agents/` 规范容器接入**各个 AI 宿主**会话入口的插件**规范源码**，按宿主一目录。本目录纳入版本控制、可直接修改，是仓库内宿主桥的**唯一归位处**：根层不再新增 `specweave-<宿主>-bridge/` 形式的并列目录。

> 桥只做入口，不做规范同步：规范真源始终是磁盘上的 `AGENTS.md` 与 `.agents/`。为什么采用「每宿主一桥」而不是复制规范或改造 `.agents/`，见[规范主权桥接模式](../docs/retrospective/patterns/methodology-patterns/ai-collaboration/sovereign-spec-bridge.md)。

## 目录

| 宿主 | 目录 | 形态 | 安装 / 部署 | 仓库内自测 |
|---|---|---|---|---|
| Hermes Agent | [hermes/](hermes/README.md) | Python 插件，零第三方依赖 | 在 `hermes/` 下执行 `python install.py install`（拷贝到 `<HERMES_HOME>/plugins/specweave-bridge/` 并启用） | 在仓库根执行 `pytest .agents/scripts/tests/specs/test_specweave_bridge_detector.py` |
| DeepSeek Harness（dsh） | [dsh/](dsh/README.md) | Cordis 插件（Node），自包含、不导入宿主包 | `plugin_manager(action: "install_bundle", target: "<dsh 目录的绝对路径>")` | 在 `dsh/` 下执行 `node tests/bridge.test.js` |

使用者接入指南：[hermes/ACCESS.md](hermes/ACCESS.md)、[dsh/ACCESS.md](dsh/ACCESS.md)。

## 归位判定树

| 要新增的集成是…… | 落位 |
|---|---|
| 仓库内的一个插件包（需要工作区识别、工具或命令注册） | 本目录下新建 `<宿主小写短名>/` |
| 只是一个入口文件（如根目录 `CLAUDE.md`）或用户级目录联接（如 `~/.workbuddy/skills/`） | 不进本目录——没有仓库内的包可放 |
| 拿不准属于哪一级 | 先按[规范主权桥接模式](../docs/retrospective/patterns/methodology-patterns/ai-collaboration/sovereign-spec-bridge.md)的 B0–B2 分级定性，再落位 |

**收拢阈值**：根层同类集成包 **≥2 个 → 收拢为一个命名空间**；只有 1 个时可先单目录 + `AGENTS.md` 表行。本目录设立时已有 Hermes 与 dsh 两个桥，阈值条件已满足，且不随桥的增减回退——此后新桥一律落此处（来源：[根目录治理复盘](../docs/retrospective/reports/governance/project-governance/root-directory-governance-audit-20261204.md) B5）。

## 新增或移动宿主桥时的契约

1. **目录名**用宿主的小写短名（`hermes`、`dsh`），不带 `specweave-` 前缀——前缀由父目录承担。
2. **必备两份文档**：`README.md`（是什么、怎么装、怎么验、设计约束）与 `ACCESS.md`（使用者接入指南）。`ACCESS.md` 与 `SKILL.md` 带 frontmatter，因此同时受元数据分层约束（见下文「元数据归属」）。
3. **运行时代码只以自身目录为定位基准**，不向上回溯假设仓库结构。两桥现状：`hermes/install.py` 用 `Path(__file__).resolve().parent`，`dsh/index.js` 用 `new URL('.', import.meta.url)`。桥识别工作区靠的是**会话工作目录**（从 cwd 向上找 `AGENTS.md` 与 `.agents/`），因此本目录在仓库中的位置变化不影响识别结果。
4. **凡是按相对路径回溯仓库的引用，都随嵌套深度变化**，共三类：测试里的仓库根常量、文档里的相对链接、frontmatter `source` 字段里的路径。目录每加深一级，硬编码的「向上 N 级」就错一级：2026-12-04 归位时，`dsh/tests/bridge.test.js` 的 `REPO_ROOT`、pytest 侧的 `SKELETON_DIR`、`dsh/skills/specweave-protocol/SKILL.md` 的 `source` 都需要同步修正。按旧目录名搜索找不到它们——可靠的验收是移动后对整个目录跑两套桥自测与 `check-links.py --path specweave-bridges --check-frontmatter-paths`。注意链接门会跳过散文式 `source`（形如 `A.md + B.md` 的写法），这类字段不按路径校验，层级需要人工核对。
5. **包名与插件标识是身份，不随目录位置改名**：`@specweave/dsh-bridge`、装配行 id `specweave-bridge`、Hermes 部署目录 `plugins/specweave-bridge/`、各桥文档标题里的插件名，均保持原样；只修改表示仓库路径的地方。
6. **同步登记面**：[`AGENTS.md`](../AGENTS.md) 核心规范入口表的「宿主入口桥」行、[`.agents/context-routing.md`](../.agents/context-routing.md) 的宿主桥路由行、[规范主权桥接模式](../docs/retrospective/patterns/methodology-patterns/ai-collaboration/sovereign-spec-bridge.md)的 B2 实例与参考链接。历史记录（复盘报告、`.trae/specs/`）中的纯文本提及记录的是当时的事实，不改写。

## 元数据归属

本目录**已纳入**元数据分层。判定不以根目录为准，而以单个文件是否带 frontmatter 为准（规则见 [`.meta/README.md`](../.meta/README.md)「适用范围」）：一旦带 frontmatter，就必须有 `id` 与 `x-toml-ref`，并在 `.meta/toml/` 下有同路径的 TOML 镜像。

| 文件 | 带 frontmatter | 镜像位置 |
|---|---|---|
| `hermes/ACCESS.md`、`hermes/skills/protocol/SKILL.md` | 是 | `.meta/toml/specweave-bridges/hermes/` 下同路径 |
| `dsh/ACCESS.md`、`dsh/skills/specweave-protocol/SKILL.md` | 是 | `.meta/toml/specweave-bridges/dsh/` 下同路径 |
| 本文件、`hermes/README.md`、`dsh/README.md` | 否，不纳入 | 无 |

新增宿主桥时：`ACCESS.md` 与 `SKILL.md` 沿用带 frontmatter 的写法，须同时写好 `id`、`x-toml-ref` 并建立镜像；`README.md` 保持不带 frontmatter。
