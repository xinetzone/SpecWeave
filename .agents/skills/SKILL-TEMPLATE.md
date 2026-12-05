---
name: skill-template
version: 1.0.0
description: "【填写说明】这是Skill模板。创建新Skill时复制此文件到新目录，替换所有占位符。Description必须包含：所有触发词/同义词、强制措辞（必须使用此技能）、核心优势说明。针对Claude undertrigger倾向，description需要'pushy'——明确声明何时必须使用，即使没有明说'用skill'。"
argument-hint: "<操作类型> [参数]"
disable-model-invocation: false
user-invocable: true
paths:
  - ".agents/skills/<skill-name>/**"
title: "Skill 名称 (Skill Name)"
x-toml-ref: "../../.meta/toml/.agents/skills/SKILL-TEMPLATE.toml"
---
# Skill 名称 (Skill Name)

> **使用说明**：复制此模板到 `.agents/skills/<skill-name>/SKILL.md`，替换所有 `<placeholder>` 占位符，删除本提示块。遵循 [skill-development.md](../standards/rules/skill-development.md) 规范的五要素模型。（注意：模板位于 `.agents/skills/` 根目录，所有 `../` 相对路径在复制到子目录后需改为 `../../` 以增加一层深度）

## 1. Skill ID
`<skill-name>`

## 2. 功能描述

【要素1：一句话说明核心功能】提供**<方案数量>方案支持**，由技能根据场景自动选择，也可由用户指定：

| 方案 | 推荐场景 | 优势 |
|------|---------|------|
| **`<方案1>`** | ⭐ `<适用场景>` | `<核心优势>` |
| **`<方案2>`** | ⭐ `<适用场景>` | `<核心优势>` |

核心功能：<列举3-5个核心操作>。

> **为什么双方案/多方案？** 【要素4：Why-Explanation】解释为什么需要多方案——不同场景的需求差异是什么，单一方案的局限性是什么。帮助Agent在边界情况下做出正确判断。

## 3. 何时使用本技能

【要素1补充：Trigger-Ready Description的详细展开】当用户提到以下任何内容时触发：
- "<触发词1>"、"<触发词2>"、"<同义词1>"
- "<口语化表达>"、"<相关操作词>"
- 任何涉及 <领域/系统> 的操作请求

> **关于触发**：【要素4：Why-Explanation】即使没有明确说"用 skill"，只要涉及<领域>操作就应该使用本技能，不要自己手动拼接——本Skill已经封装了最佳实践、安全检查和错误处理。

## 4. 方案选择决策

【要素2：Decision Tree】提供清晰的选型决策树，而非简单罗列方案。

```
需要执行<领域>操作？
├─ 在 Trae IDE 内临时操作、环境已就绪？ → 方案<N>（第X节）
├─ 需要独立运行/命令行/CI/dry-run预览？ → 方案<M>（第Y节）
└─ 首次使用未初始化？ → 先执行<初始化步骤>
```

**写操作（创建/编辑/删除）原则**：优先使用支持 dry-run 的方案预览内容，确认无误再正式执行。

> **为什么 dry-run 是最重要的安全防线？** 【要素4：Why-Explanation】写操作一旦执行就可能产生不可逆影响（对外可见、产生历史记录、影响他人）。dry-run 在完全不提交的情况下展示完整结果，是成本最低的防误操作手段。支持dry-run的方案应作为写操作首选；无内置dry-run的方案必须先向用户展示diff并获得明确确认。

## 5. 输入参数

| 参数 | 类型 | 必填 | 默认 | 说明 |
|------|------|------|------|------|
| <param1> | string | 是 | - | <说明> |
| <param2> | boolean | 否 | false | <说明，写操作建议开启> |
| dry_run | boolean | 否 | false | 试运行不提交（**写操作强烈建议先开**） |
| method | string | 否 | auto | `auto`/`<方案1>`/`<方案2>` |

## 6. 依赖与前置准备

- **必读知识库**：【如有，列出相关docs/knowledge/文档，选择器/参数可能更新，始终以此为准】
- **方案1依赖**：<列出运行环境、依赖包、初始化步骤>
- **方案2依赖**：<列出运行环境、MCP可用性、登录状态等>
- **操作限制**：<如频率限制、操作间隔、权限要求等>

> **为什么有这个限制？** 【要素4：Why-Explanation】解释每个限制背后的原因（如频率限制是因为服务端有429保护，登录持久化是因为避免重复认证）。

## 7. 方案一：<方案1名称>（推荐写操作使用）

【要素3：Progressive Disclosure】常用命令内联在此，完整参数表引用到知识库。

### 7.1 常用命令速查

```bash
cd d:\spaces\SpecWeave

# 初始化/登录
<初始化命令示例>

# 读取操作
<读取命令示例>

# 写操作（先dry-run预览！）
<写操作命令示例> --dry-run
<写操作命令示例>

# 幂等操作示例（如追加、更新）
<幂等操作命令示例>

# 调试模式
<调试命令示例>
```

### 7.2 内置安全机制

【要素5：Safety Checklist】列出脚本/方案内置的安全防护：
- **dry-run**：所有写操作支持 `--dry-run`，展示结果但不提交——这是防止误操作的最重要防线
- **幂等检查**：<描述幂等机制，如自动检测内容是否已存在>
- **自动重试**：<如点击失败时自动重试，含兜底逻辑>
- **内容校验**：<如填写后验证长度/内容匹配，避免丢失>
- **日志记录**：控制台输出 + 文件日志，便于排障

> 完整参数表和更多用法见知识库文档第X章。

## 8. 方案二：<方案2名称>（IDE内操作）

【要素3：Progressive Disclosure】常用操作步骤内联在此，复杂场景引用知识库。

> **为什么不能用<某些API/选择器>？** 【要素4：Why-Explanation】解释技术限制（如非标准API、框架兼容性问题），帮助Agent在遇到类似问题时举一反三。

### 8.1 通用前置步骤（所有操作必须执行）

```
步骤1: 读取相关知识库文档（如有）
步骤2: 导航到目标页面 → wait 2秒
步骤3: 执行状态检查（如登录状态、环境就绪）
步骤4: 未就绪则提示用户完成前置准备
步骤5: 准备操作内容，向用户展示预览并获得明确确认
```

### 8.2 操作1：<操作名称>

> **为什么要先读当前状态再操作？** 【要素4：Why-Explanation】直接写入/修改有"误操作"风险——Agent可能误解意图或内容获取不完整，导致丢失重要信息。先读取当前状态、向用户展示diff，获得明确确认后再提交，是防止意外的关键步骤。

```
navigate → 目标URL → wait 2s
evaluate 执行前置操作（如点击编辑）
wait 2s
evaluate 读取当前状态用于diff预览
向用户展示diff，获得明确确认
evaluate 执行核心操作
wait Xs
evaluate 验证结果
执行清理操作（如草稿清理）
```

### 8.3 操作2：<操作名称>

```
<类似结构，包含操作步骤、Why解释、安全注意事项>
```

## 9. 通用工具函数

【要素3补充：封装复用逻辑】在 browser_evaluate 或脚本中使用这些函数，减少重复代码和出错概率。

```javascript
// 示例：状态检测函数（多信号组合，不依赖单一选择器）
function checkStatus() {
  const signal1 = /* 检测方式1 */;
  const signal2 = /* 检测方式2 */;
  const signal3 = /* 检测方式3 */;
  // 多信号投票判断
  return {isReady: !!(signal1 || signal2 || signal3), /* 其他状态 */};
}

// 示例：幂等操作函数
function idempotentOperation(content) {
  // 先检查是否已存在
  if (/* 已存在条件 */) return {success: true, skipped: true};
  // 执行操作
  return {success: true, skipped: false};
}

// 示例：框架兼容的输入设置（必须触发事件让框架感知变更）
function setInputValue(selector, value) {
  const el = document.querySelector(selector);
  if (!el) return {success: false, error: 'element not found'};
  el.focus();
  el.value = value;
  el.dispatchEvent(new Event('input', {bubbles: true}));
  el.dispatchEvent(new Event('change', {bubbles: true}));
  return {success: true, length: value.length};
}
```

> **为什么需要多信号检测/工具函数封装？** 【要素4：Why-Explanation】页面结构/框架行为可能因版本/主题/插件而异，单一选择器/方式容易失效；重复代码容易出错。封装工具函数+多信号组合大幅提高鲁棒性。

## 10. 安全检查清单（逐项确认）

【要素5：Safety Checklist】写操作完成前必须逐项确认：

- [ ] 已读相关知识库文档（选择器/参数可能更新）
- [ ] 前置状态已确认（如登录状态、环境就绪）
- [ ] **写操作已 dry-run 预览**（有dry-run的用 `--dry-run`；无的先展示diff并获得确认）
- [ ] **幂等性检查已执行**（确认不会重复操作/意外覆盖）
- [ ] 操作内容已向用户展示并获得**明确确认**
- [ ] 操作间隔/频率限制已遵守
- [ ] 测试内容标记了"[自动化验证]"（如适用）
- [ ] 按钮/操作目标已正确区分（避免点错）
- [ ] 框架事件已正确触发（如input/change事件，否则框架不认）
- [ ] 操作完成后验证了结果（刷新/snapshot/读取确认生效）
- [ ] 操作完成后执行了清理（如草稿清理、临时文件删除）

## 11. 常见错误处理

| 错误码 | 场景 | 处理方式 |
|--------|------|---------|
| <SKILL>_001 | <场景1> | <处理方式> |
| <SKILL>_002 | <场景2> | <处理方式> |
| <SKILL>_003 | <场景3> | <处理方式> |

> 完整故障排查见知识库第X章；脚本方案加 `--debug` 获取详细日志。

## 12. Gotchas（陷阱与反直觉行为）

> **为什么需要Gotchas章节？** 【要素4：Why-Explanation】错误处理（第11节）记录"已知错误码及修复方式"，Gotchas记录"容易踩的坑、反直觉行为、容易被忽略的约束条件"——这些是不会产生明确错误码但会导致结果不符合预期的隐性陷阱。例如：Windows GBK编码导致中文乱码（不报错但显示异常）、某些API必须先等待2秒再操作（太快会失败但无明确报错）、dry-run模式下某些副作用仍会执行等。Gotchas是实战经验的沉淀，比错误码更能帮助Agent避开隐性陷阱。

### 12.1 编码/环境陷阱
- **Windows终端编码**：PowerShell默认GBK编码，直接输出中文/emoji可能乱码或崩溃，脚本需设置 `sys.stdout.reconfigure(encoding='utf-8')` 或环境变量 `PYTHONIOENCODING=utf-8`
- **路径分隔符**：Windows路径使用 `\`，但在Python字符串/JSON/URL中需转义为 `\\` 或使用 `/`；Git bash/WSL中统一用 `/`
- **绝对路径 vs 相对路径**：Markdown链接必须用相对路径（便于文件移动后链接仍有效），禁止 `file:///` 绝对路径；脚本执行时cwd可能不是预期目录，需用 `__file__` 定位

### 12.2 时序/等待陷阱
- **页面加载等待**：browser_navigate后不能立即snapshot/click，需wait 1-3秒让动态内容渲染完成；不同页面加载速度不同，优先短等待+snapshot检查循环
- **CI脚本执行顺序**：前置步骤失败时后续步骤不会自动终止，必须显式检查 `$LASTEXITCODE`（PowerShell）或 `$?`（Bash）并 `exit 1`
- **异步操作确认**：写操作（提交、发送、发布）后需验证结果（重新读取、snapshot确认），不能假设操作成功

### 12.3 工具使用陷阱
- **Edit工具前提**：必须先用Read获取文件最新内容，使用过期内容做old_string会导致编辑失败；old_string必须在文件中唯一
- **Write工具覆盖**：Write会完全覆盖文件，修改现有文件必须先Read；不要用Write创建已有文件
- **browser工具协议**：调用MCP工具前必须先LS工具目录→Read工具JSON描述符→再调用run_mcp；禁止凭记忆调用
- **Skill调用边界**：禁止用run_mcp调用Skill，Skill通过Skill工具直接加载；run_mcp仅用于MCP服务器（如integrated_browser）

### 12.4 特定领域陷阱
<!-- 根据Skill具体领域补充，例如：
- **飞书API限流**：批量操作需间隔≥200ms，否则返回429
- **Git提交编码**：Windows下commit message含中文时，避免直接在shell传递，用-F参数从UTF-8文件读取
- **Mermaid语法**：`{` `}` 在flowchart中需用引号包裹节点文本，否则解析错误
-->
- 【根据本Skill领域补充2-5个具体陷阱】

## 13. 关键参考速查表

| 目标 | 选择器/参数 | 注意事项 |
|------|------------|---------|
| <目标1> | <选择器/值> | <注意事项> |
| <目标2> | <选择器/值> | <注意事项> |

## 14. 长期方案与演进方向

【可选】说明已知限制和长期演进方向，如等待官方API支持、计划迁移到更优方案等。

## 15. Changelog

- **v1.1.0** (2026-07-01): 新增§12 Gotchas章节模板（陷阱与反直觉行为），包含编码/时序/工具/领域四类陷阱模板；模板检查清单新增Gotchas检查项；总章节数14→15。
- **v1.0.0** (YYYY-MM-DD): 初始版本。

---

## 模板使用检查清单

创建新Skill后，对照 [skill-development.md](../standards/rules/skill-development.md) 第8节验证：

- [ ] Description 包含完整触发词列表和强制措辞（"必须使用此技能"）？
- [ ] SKILL.md 控制在 500 行以内（参考forum-posting约310行）？
- [ ] 关键规则有 Why 解释（`> **为什么？**` 引用块格式）？
- [ ] 多方案时有决策树（文本树形结构或Mermaid）？
- [ ] 写操作有安全检查清单（dry-run/幂等/验证/确认）？
- [ ] **Gotchas章节已补充**（针对本Skill领域的2-5个具体陷阱/反直觉行为）？
- [ ] 已做资产盘点（脚本/知识库/vendor资产/现有Skill）？
- [ ] 未修改 vendor 内文件？
- [ ] 相关知识库文档（如需要）已创建或更新？
- [ ] 所有文件路径使用相对路径（禁止 `file:///` 绝对路径）？
- [ ] frontmatter 包含 name、description、必要字段？
