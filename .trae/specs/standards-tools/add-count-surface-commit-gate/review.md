# 提交前门禁：目录与计数面同批入库校验 - Independent Review

- [ ] CP-R1: 计数面单独变更时门禁阻断，且指出未入库目录
  - **Type**: `rule`
  - **Covers**: AC-1, AC-2, TR-1.1, TR-3.1, TR-4.1
  - **Evidence**: Pending

- [ ] CP-R2: 目录单独变更时门禁阻断，缺失清单覆盖四个基线文件且期望值正确
  - **Type**: `rule`
  - **Covers**: AC-2, AC-3, TR-3.2, TR-4.2
  - **Evidence**: Pending

- [ ] CP-R3: 同批且数值正确时放行；真实子仓干净状态无假红
  - **Type**: `rule`
  - **Covers**: AC-3, TR-2.1, TR-6.3
  - **Evidence**: Pending

- [ ] CP-R4: 数值不符时给出文件、行号与机械期望值，且门禁全程只读
  - **Type**: `rule`
  - **Covers**: AC-4, TR-4.3, TR-4.4, TR-6.2
  - **Evidence**: Pending

- [ ] CP-R5: 豁免必须留痕；无原因仍阻断；`--json` 契约完整
  - **Type**: `rule`
  - **Covers**: AC-5, TR-5.1, TR-5.2, TR-5.3
  - **Evidence**: Pending

- [ ] CP-R6: 门禁接入钩子后真实提交路径可阻断，登记面无漏项，复盘 A-1 行已回填
  - **Type**: `rule`
  - **Covers**: AC-3, AC-5, TR-7.1, TR-7.2, TR-7.3
  - **Evidence**: Pending

- [ ] CP-U1: 失败输出可诊断且性能达标
  - **Type**: `rubric`
  - **Covers**: AC-6, TR-6.1
  - **Scale**: 1-5
  - **Anchors**: 1 = 只说「不一致」；3 = 给出文件与期望值；5 = 给出文件、行号、期望值、差值来源与可复制修法命令，且实测 < 2s
  - **Pass Threshold**: >= 4
  - **Evidence**: Pending

## Review History

（尚未执行 Review；按 TRAE-spec-mode，实施队列清空后创建首个检查轮次）
