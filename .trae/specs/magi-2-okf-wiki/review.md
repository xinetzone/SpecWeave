# MAGI-2 OKF Wiki 教程 - 评审记录（review）

## 验收结论

- **产出**：`jishu/ai/models/magi-2/`（13 个 .md：bundle index + log + concepts 7 + references 4），无 `examples/`（两问均否）。
- **状态**：`status: stable`，`stale_after: 2027-01-31`。
- **计数**：models 13 / ai 316 / jishu 560 / total 758，三处（frontmatter、正文、toctree）一致。
- **结论**：AC-1~AC-5 全部满足；无阻断项。

## 逐条验收

| AC | 要求 | 结果 | 证据 |
|---|---|---|---|
| AC-1 | 结构/frontmatter/toctree 合规 | ✅ | 根 toctree 3 条、concepts 6 条、references 3 条，Test-Path 全通过；models 表格行 13 = toctree 13 = 实际目录 13 |
| AC-2 | 双份 F 编号相等且连续 | ✅ | spec facts.md 与 article-source.md 各 45 行，F-001~F-045，差分 0 |
| AC-3 | ≥10 项 P0 覆盖核心声明 | ✅ | 18 项 P0：✓7 / ◐4 / ○1 / △6，覆盖 480B、30s、20 素材、0.5 元/秒、LibTV、开源计划 |
| AC-4 | single-source 有对应措辞 | ✅ | 正文「单源待核」「作者判断」标记见 02/03/05；verification 单列待核项 |
| AC-5 | 计数同步 + 机械门禁 | ✅ | 四级计数已改；UTF-8/链接/敏感路径/toctree 手检通过 |

## 对抗审查（四视角）

| 视角 | 攻击点 | 处置 |
|---|---|---|
| 魔鬼代言人 | 「便宜 90%」是营销话术，未绑定口径 | 新增四种价格口径表 + 可用秒成本算法；正文改为刊例价对刊例价 |
| 新人 | 「20 个素材」易被读成 20 张图 | 新增 10 图 / 5 视频 / 5 音频配额表 |
| 老板 | 看完不知道要不要用 | 新增接入五问清单 + 成本估算示例 |
| 未来 | 「开源」写成既成事实 | 全篇区分已开源 / 计划开源；verification 与 05 双处标注 |

## 已知限制

1. `invoke gates.*` 未执行（缺 `invocations` 依赖），改用手动等效验证，未声称 gates 通过。
2. `platform.sand.ai`（405）、`vidmuse.ai`（403）、AA 榜单（CSR）未直接核验，正文与 verification 均已标注。
3. 作者 case 的观感结论不可复现，全部按 single-source 处理。
4. 「GAGA-1」命名待核，保留原文并标注。
5. 本次未提交 git（用户未要求），主仓存在预先存在的未提交改动（`docs/knowledge/**`），与本产出无关。

## 后续复核触发条件

- MAGI-2 权重仓库上线 → 更新 F-027 与 05 篇。
- `platform.sand.ai` 可访问 → 补官方 API 计费口径，并复核「1/10」。
- AA 榜单可抓取 → 复核「图生视频登顶」媒体报道。
- LibTV 首发期结束 → 复核促销价失效后的真实单价。
