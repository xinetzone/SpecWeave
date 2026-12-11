---
id: "orca-bots-09-install-and-fit"
type: Tutorial
title: "安装与选型：装不装、怎么装、值不值得"
x-toml-ref: "../../../../../../.meta/toml/docs/knowledge/ai/ai-engineering/orca-bots/concepts/09-install-and-fit.toml"
status: draft
stale_after: "2027-03-10"
source: "wechat-article"
sources:
    - id: wechat-article
    - id: github-repo
    - id: github-api
    - id: orca-docs
    - id: orca-docs-bots
---

# 安装与选型：装不装、怎么装、值不值得

## 安装

### macOS（Homebrew）

**必须写全名**——裸 `orca` 是另一个不相干的 Plotly cask[F-040](../references/facts.md)：

```bash
brew install --cask stablyai/orca/orca
```

升级[F-130](../references/facts.md)：

```bash
brew upgrade --cask stablyai/orca/orca
```

装 Release Candidate（**与稳定版 cask 冲突，需先卸载稳定版**）[F-130](../references/facts.md)：

```bash
brew install --cask stablyai/orca/orca@rc
```

### Windows / Linux

Releases 页有现成的包[F-042](../references/facts.md)，官方下载页 `orca.dev/download` 提供 `orca-macos-arm64.dmg`、`orca-macos-x64.dmg`、`orca-windows-setup.exe`、`orca-linux.AppImage`[F-131](../references/facts.md)。

### Arch Linux（AUR）

两个包[F-042][F-131](../references/facts.md)：

```bash
yay -S stably-orca-bin    # 稳定二进制包
yay -S stably-orca-git    # 从源码构建
```

移动端入口见 [06 运行环境与手机端](06-run-anywhere-and-mobile.md)。

### 装完之后

它会自己扫描本机已安装的 CLI Agent，登过账号的直接就能用[F-043](../references/facts.md)。但官方 quickstart 把前置条件写得更严格[F-064](../references/facts.md)：

1. Orca 是最新版；
2. Claude Code、Codex 或其他受支持的 agent **已安装并在该电脑登录**；
3. bot 的工作计入你选的那个 agent 的订阅。

## 值不值得装：三问速判

| 问题 | 是 → 值得 | 否 → 可不装 |
|------|----------|-----------|
| 是否已有 Claude Code / Codex / 其他 CLI Agent 的付费订阅？ | 值得，它编排的是你已有的订阅[F-060](../references/facts.md) | **先别装**——没有 agent 可编排，Orca 不提供模型 |
| 是否常需要多个 agent 并行处理同一仓库的不同任务？ | 值得，worktree 隔离是它的核心能力[F-008][F-069](../references/facts.md) | 单线程用 CLI 就够，隔离收益不大 |
| 是否认真读 diff、在意提交质量？ | 值得，它假设你这么做[F-061](../references/facts.md) | 只想「让 AI 把活干完」的话，它不是那个工具 |

## 四类人：不建议用

| 情况 | 原因 | 出处 |
|------|------|------|
| **没有已登录的 CLI Agent** | Orca 不做模型，没东西可编排 | [F-060](../references/facts.md) |
| **要免代码工具** | 官方明示 "If you're looking for a no-code tool, Orca is not that." | [F-061](../references/facts.md) |
| **要求数据严格本地闭环** | 四个连接器经 Orca Cloud 中转，bot 读到的内容还会到模型提供商 | [F-090](../references/facts.md) [F-109](../references/facts.md) |
| **不能接受默认 Full access** | 新 bot 从 Full access 起步，需手动改 | [F-112](../references/facts.md) |

## 成本口径

| 项 | 说明 |
|----|------|
| Orca 本身 | MIT 开源，免费[F-052](../references/facts.md) |
| agent 用量 | 走你自己的订阅[F-064](../references/facts.md) |
| Look around | 默认工作日 8–20 点每 4 小时跑一次，消耗订阅额度[F-085](../references/facts.md) |
| Memory upkeep | 有新对话的当晚 3 点后跑，消耗订阅额度[F-087](../references/facts.md) |
| 事件自动化 | 按触发频率消耗订阅额度 |

文章没有提成本。本包按官方口径补一句：**自主行为是持续的订阅消耗**，不需要就调低频率或关掉[F-086][F-087](../references/facts.md)。

## 发布者提到的两个缺点

文章提了两条[F-047][F-048](../references/facts.md)，核验情况：

| 缺点 | 核验 |
|------|------|
| Electron 应用，安装包和内存占用都不算小 | ⚠️ **单源观察**。官方未在核验页面给出体积或内存数据，引用时标为发布者观点（V-19） |
| 连接器配置不是点一下就完，Slack 要一次性 App Configuration Token | ✅ **确认**。Refresh Token 以 `xoxe-` 开头，Orca Cloud 加密保存，workspace 可能还需 admin 批准[F-097](../references/facts.md) |

## 本包补充的三个风险面

文章没提，但按官方口径判断，这三条比上面两条更值得先看：

1. **默认 Full access**——新 bot 从此起步，别人能问的 bot 需手动切 Ask for approval[F-112][F-113](../references/facts.md)；
2. **授权面有三套**——Who can ask、event automations、webhooks 各自独立[F-083][F-119][F-104](../references/facts.md)；
3. **电脑必须醒着**——Mac 合盖仍会睡[F-076](../references/facts.md)。

完整内容见 [07 安全模型](07-security-permissions.md)。

## 可迁移的方法论

从 Orca 提炼的 8 条中立实践（详见 knowledge-map.md Transfer 层），与具体产品解耦：

| # | 实践 |
|---|------|
| T-1 | **并发先隔离，再谈调度**——多 agent 并行的前提是每任务独立工作区 |
| T-2 | **把「等人」做成显式状态**——区分「需你决策」与「等外部系统」，每项带原因 |
| T-3 | **强制与告知分栏写**——区分「平台拦得住的」与「只靠模型自觉的」 |
| T-4 | **默认权限按最坏情况设**——可被他人触发的自动化默认应需审批 |
| T-5 | **触发面与授权面分开审计**——收窄授权面不等于收窄触发面 |
| T-6 | **无人值守动作必须无工具**——定期自跑的巡检/整理应只读或无工具 |
| T-7 | **记忆落成可读可改的纯文本**——可 diff、可审、可回滚 |
| T-8 | **凭据按「谁持有」分层**——能由宿主代持的别交给 agent |

## 未来视角：这是过渡形态吗

**多 agent 编排 + 人在环上**这个品类正在快速演化。本包判断（hypothesis）：

- **底层趋势成立**：并发隔离、显式等待状态、可审记忆是长期需求，不随产品形态消失；
- **形态可能迭代**：从「管多个 agent」到「养一堆 bot」半年内就变过一次[F-002][F-004](../references/facts.md)；Activity 收件箱仍标实验性[F-126](../references/facts.md)，说明交互层还在找形态；
- **该盯的信号**：agent 侧原生能力是否吞掉编排层；Orca Cloud 的合规资质与数据驻留是否明确。

把它当作**当下的编排与审查工具**，而非长期依赖的架构组件，更稳妥。

## 已知边界

- **未真机实测**：信源层核验，命令与界面描述经官方文档逐字比对，未实际安装运行。
- **版本强时效**：核验时点 v1.4.300（2026-12-09）[F-128](../references/facts.md)，发布接近每日[F-039](../references/facts.md)；`stale_after` 2027-03-10 前须复核。
- **单源未核项**：中文界面完整度、冷启动性能、Electron 体积与内存占用（V-18/V-19）。
- **连接器范围**：Sentry / Vercel / Datadog 未在文档站出现，但 V-23 已证明连接器范围大于文档所列，不构成「不存在」的判据。

## 本页结论

> **已有订阅 + 需要并发 + 认真读 diff** 三条同时成立时 Orca 值得装；缺第一条就不用看了。装之前先读 [07 安全模型](07-security-permissions.md)——默认 Full access 与三套独立授权面，比安装本身更值得花时间。

## 相关文档

- [00 Orca 是什么](00-orca-overview.md)
- [07 安全模型](07-security-permissions.md)
- [verification.md](../references/verification.md) — P0 核验记录
- [knowledge-map.md](../references/knowledge-map.md) — 三层知识地图与洞察
