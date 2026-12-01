# Seed Audio 1.5 OKF Wiki 教程 — 审查报告（review.md）

> V 阶段记录：四视角对抗审查 + 机械门禁 + 并发仓库归因。日期 2026-12-01。

## 1. 四视角对抗审查

| 视角 | 攻击点 | 采纳的修正 |
|---|---|---|
| **魔鬼代言人** | 初稿把「纯人声分轨可用率 >96%」当作能力结论，读者会以为可以直接进混音 | [03 篇](../../projects/awesome-okf-xs/doc/bundles/jishu/ai/models/seed-audio-1-5/concepts/03-instruction-level-stems.md) 新增「96% 与能进机房之间」小节，按播客/影视对白/广告旁白三档说明泄漏后果可接受性差异 |
| **新人** | TV2A/TAV2A 等缩写未解释，且容易横向比较不同任务的可用率 | 02 篇开头补「输入模态 → A，从左念到右」读法规则 + 「不同任务可用率不可横向比较」显式警示 |
| **老板** | 「能不能接」缺可执行判断 | 07 篇新增「接入决策五问」，并写死判断条件：第 1 或第 3 问答「是」就不要为 1.0 写生产代码 |
| **未来** | 「API 本周上线」会随时间失效，读者半年后看到会误判 | index 顶部与 07 篇双重标注时点性，给出**唯一可靠判断方法**（查 `model` 字段），设 `stale_after: 2027-01-31` |
| **自我审查** | 06 篇是推导，若混入正文口径会被当成官方契约 | 页首加粗声明「非官方文档」+ frontmatter `status: draft` + 每段标注推导依据的 F 编号 |

## 2. 机械门禁结果

| 门禁 | 命令 | 结果 |
|---|---|---|
| UTF-8 编码 | `python scripts/check-utf8.py` | ✅ 通过（13,736 文件） |
| 总索引五面对账 | `python scripts/check-bundles-index.py` | ⚠️ 本束口径正确，**因并发 WIP 变红**（见 §4） |
| toctree 完整性 | `python scripts/check-toctrees.py` | ⚠️ 同理变红，**错误项 0 条涉及本束**（`grep -c seed-audio-1-5` = 0） |
| 资产基线口径 | `python scripts/check-asset-baseline.py` | ⚠️ 提交前按设计报「行尾归一残差 +118,069」（= 本束 15 文件 ~114KB + 索引改动）；`total_bundles` 读数 760 正确；`.spec/` 泄漏守卫通过 |
| 行尾/BOM | 字节级 Python 校验 | ✅ 新增 15 文件全部 LF、无 BOM |
| 相对链接 | 自建脚本（正则 + `Path.resolve()`） | ✅ 断链 0、绝对路径 0、toctree 条目缺失 0（修复 4 处跨束路径少一层） |
| 双份 F 编号 | 正则比对 `facts.md` ↔ `article-source.md` | ✅ 各 66 条，集合相等、连续无跳号 |

### 2.1 已修复的问题

1. **跨束相对路径少一层**：`concepts/07` 中 `../audiox-turbo/index.md`、`../../products/libtv-shortdrama/index.md` 实际指向不存在的 `models/products/`；已改为 `../../audiox-turbo/index.md` 与 `../../../products/libtv-shortdrama/index.md`。
2. **`file:///` 字面量触发自查误报**：log.md 正文写了「`file:///` 与绝对路径零出现」，被自身正则命中；改为「file 协议绝对路径」，语义不变而消除假阳性。
3. **F 编号区间文案漂移**：补 F-066 后，`facts.md` / `index.md` / `references/index.md` / `log.md` / `tasks.md` 的「F-001~F-065」与「65 条/65 行」全部改为 066/66。
4. **F-066 插位错误**：初版把 F-066 插在 F-045 之后导致文件内编号乱序，已移到 F-065 之后，保持顺序递增。
5. **README 与站点首页规模数字过期（存量问题）**：HEAD 的 `total_bundles` 为 759、目录树亦为 759，但 README 与 `doc/index.md` 仍写 757（`magi-2` 与 `sag-wiki` 两束提交时未同步）→ 本次一并改为 760。

## 3. 计数口径与归因

| 面 | HEAD | 本次目标值 | 现值 |
|---|---|---|---|
| `bundles/index.md` total_bundles | 759 | 760 | 760 |
| `bundles/index.md` jishu 节标题 / 分组表 ai 行 | 561 / 317 | 562 / 318 | 562 / 318 |
| `jishu/index.md` ai 行描述 | 317 | 318 | 318 |
| `jishu/ai/index.md` 域总数 / models 行 | 317 / 13 | 318 / 14 | 318 / 14 |
| `jishu/ai/models/index.md` 束数 / 表格行 / toctree | 13 / 13 / 13 | 14 / 14 / 14 | 14 / 14 / 14 |
| `README.md`（3 处 + badge + 域表） | 757 / 559 | 760 / 562 | 760 / 562 |
| `doc/index.md`（2 处） | 757 | 760 | 760 |

**验证方法（排除他方 WIP）**：`git archive HEAD doc/bundles` 导出干净树 → 拷入本束 → 调 `check-bundles-index.py` 的 `scan_tree()` 实测 = **760 束**，与当时的声明值一致。即本束增量口径为「HEAD 759 + 本束 1 = 760」，未计入他方未提交内容。

**会话结束时的最终状态**：他方两束（molt / skillpay）在会话内被其作者补全并**一并并账**，共享计数文件（`bundles/index.md`、`README.md`、`doc/index.md`、`jishu/index.md`、`sheke/index.md` 等）最终收敛为 **762 束 / 563 jishu 束**，`check-bundles-index.py` 与 `check-toctrees.py` 均已转绿。本束在其中贡献 +1，条目不冲突（`concepts/07` 与 `index.md` 的跨束链接全部指向既有束）。

## 4. 并发仓库归因（重要）

审查期间检测到同仓出现两个他人未跟踪 WIP：

| 路径 | 时点 | 状态 |
|---|---|---|
| `doc/bundles/jishu/ai/practice/molt-mixture-of-loops-transformer/` | 11:19–11:26 | 有 index.md/log.md/concepts/examples/references，但**未被 `practice/index.md` 的 toctree 收录** |
| `doc/bundles/sheke/industry/skillpay-skill-monetization/` | 11:24–11:25 | **缺 bundle 根 index.md**，仅 concepts/references |

后果与处置：

- 目录树因此从 760 变为 761（jishu 562 → 563），**`check-bundles-index` 与 `check-toctrees` 由绿转红**。
- 归因证据：`check-toctrees` 报错条目中涉及本束的数量为 **0**（`grep -c "seed-audio-1-5"` = 0）；`scan_tree` 在「HEAD + 本束」干净树上返回 760，与声明值一致。
- **处置决定：不代改他方 WIP，也不把他方 WIP 计入本束计数**。理由：① 两者的计数同步属于各自作者的提交责任；② `skillpay` 尚无 bundle 根 `index.md`，本就不构成合规束；③ 若代改，其作者提交时二次自增会造成计数漂移。
- **这不是「已通过」**：如实记录为「本束自身口径正确；全库门禁在他方 WIP 落地前保持红灯」。

## 5. 渲染验证

| 手段 | 命令 | 结果 |
|---|---|---|
| 真实配置全库 `-b dummy`（读阶段） | `./.venv/Scripts/python.exe -m sphinx -b dummy -E doc _build/dummy_seed <本束 index.md>` | ✅ 本束 15 个文件全部完成解析，**全库 344 条 WARNING 中涉及本束的为 0 条**；随后进入 `inventory` 扩展的全库二次索引，耗时 27 分钟未结束，已主动终止（写入阶段未完成） |
| 迷你 Sphinx 工程（myst_parser + 同款配置） | 复制本束 → 独立 `conf.py` → `sphinx -b dummy -E` | ✅ EXIT=0；仅 2 类预期告警：① `mermaid` 指令未注册（迷你工程没装 `sphinxcontrib.mermaid`；真实工程已装，且仓内 1,107 个文件在用该指令，属既有约定）；② 跨束相对链接目标不在迷你工程内（真实工程中已由 `Path.resolve()` 验证存在） |

**顺带发现的存量问题（非本束引入）**：全库构建报 2 条 `docutils` ERROR，均在 `doc/bundles/jishu/dev/skylinevpn-proxylist/references/facts.md:62`（自动编号脚注引用超出可用脚注数 / 未知目标名）。另有 344 条全库 WARNING 分布在 `docutils`(114)、`myst.header`(78)、`myst.topmatter`(52) 等类别，均与本束无关，未处理。

## 6. 结论

- 内容侧：五类信息分层清晰，14 项 P0 无 ❌ 项，`status: stable` 成立。
- 结构侧：OKF v0.2 合规，三层 toctree 完整，链接全可达。
- 计数侧：本束增量口径经干净树实测证实为 760/562/318/14。
- 待办：① 等 `molt` / `skillpay` 作者提交并同步计数，全库门禁转绿；② 提交后复跑 `check-asset-baseline`；③ 方舟 `model` 字段出现 1.5 后更新 07 篇与 F-047。
