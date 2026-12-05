---
id: "release-visual-acceptance-dual-gate"
title: "发布验收双门检查清单（产物门 + 运行态门）"
source: "2026-11-02 智能客服 Agent 视觉重构复盘；2026-11-27 .tmp-shot 取证目录洞察"
x-toml-ref: "../../../.meta/toml/.agents/standards/checklists/release-visual-acceptance-dual-gate.toml"
maturity: "L1"
---

# 发布验收双门检查清单（产物门 + 运行态门）

> 用途：任何「视觉改动 + 发布」任务在宣布完成前，逐项勾选。
> 核心约束：**产物一致 ≠ 运行态完整**。2026-11-02 的线上截图与本地逐字节一致，但徽标仍是「本地降级存储·未接入大模型」——产物门绿了，功能门没开。

---

## 一、取证前：仪器校准

- [ ] 使用 CDP `Emulation.setDeviceMetricsOverride` 设视口，未使用 `--window-size`（Windows 最小窗口宽度会裁切并制造假溢出）。
- [ ] 记录 `document.documentElement.clientWidth / scrollWidth`，作为「是否溢出」的唯一判据。
- [ ] 浏览器使用独立 profile（`.tmp-shot/profile/`），不污染日常浏览器，也不与证据混居。
- [ ] 明确本次取证的「目标页面标记」：标题子串、正文标记文本、期望 HTTP 状态。

## 二、产物门（静态一致）

- [ ] 每张图都有 `verdict=valid`，且 `manifest.json` 记录了 `requestedUrl / finalUrl / viewport / capturedAt / httpStatus / sha256`。
- [ ] 证据目录中不存在 `*.invalid.png` 被当作正式证据引用。
- [ ] 桌面 1440 与窄屏 390 两个视口各至少一张；窄屏 `measure` 的 `overflow=false`，或越界元素已被解释。
- [ ] 线上产物与本地产物做同视口截图，比较哈希或逐字节 diff；不一致必须能说出差在哪。
- [ ] 旧主题残留检查通过（如旧品牌色 `3b6ef6` 在线上 CSS 中 0 处）。
- [ ] 后台等需登录页面使用测试夹具；该图只计为「渲染层证据」，不冒充鉴权/取数证据。

## 三、运行态门（功能完整）

- [ ] `GET /api/health` 返回 200，且关键字段符合预期：`ok=true`、`faq_count` 与知识库条数一致。
- [ ] 若依赖云端存储：`cloud_ready=true`；若依赖大模型：`llm_ready=true`。
- [ ] 任一 `false` 时，发布结论必须显式写「降级态 + 豁免理由 + 影响范围」，不得只贴截图。
- [ ] 关键用户路径实测一次：发消息 → 命中 FAQ / 转人工关键词 → 后台出现会话记录。
- [ ] 负面路径实测一次：非法会话 ID、超长输入、跨站脚本样式输入被拒绝或转义（不产生存储型 XSS）。

## 四、结论与留痕

- [ ] 结论分两行写：`产物门：通过/不通过（证据：manifest 路径）`；`运行态门：通过/降级（证据：health 输出）`。
- [ ] 失败项写明「发现方式 / 根因 / 修复提交 / 复验证据」，不只写「已修复」。
- [ ] 证据目录只保留最终有效图与 manifest；浏览器状态目录可随时删除。
- [ ] 若使用注入渲染函数验证样式，报告中标注「仅渲染层」，并在运行态门另行验证数据链路。

---

## 五、反模式速查

| 反模式 | 后果 | 替代做法 |
|---|---|---|
| 截图生成即入库 | 错误页成为「证据」（两个不同 URL 可能产出同一哈希） | 断言标题/标记/状态后才入 evidence |
| 用文件名表达版本与结论 | 同名不同义；v2 里既有失败也有成功 | 语义进 manifest，文件名只留对象+视口 |
| 只看「线上与本地一致」 | 静态一致掩盖运行态降级 | 双门分别记录 |
| 注入样例数据后宣称功能可用 | 只证明了 CSS/DOM | 标注渲染层，另测鉴权/取数/持久化 |
| 为修空白而删空白 | 界面贴顶、压抑 | 改锚点（如 `.stream > .msg:first-child { margin-top: auto }`） |

---

## 关联资源

- 工具：[scripts/visual-verify/visual-verify.mjs](../../../scripts/visual-verify/visual-verify.mjs)
- 复盘：[2026-11-02 智能客服 Agent 视觉重构](../../../docs/retrospective/reports/milestones/task-reports/2026-11-02-support-agent-ui-redesign-retro.md)
- 洞察：[.tmp-shot 取证目录全面学习与洞察](../../../docs/retrospective/reports/research/insight-extraction/standalone/insight-tmp-shot-visual-evidence-20261127.md)
