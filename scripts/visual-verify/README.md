# visual-verify

渲染产物取证工具：把「截图」从随手一按，变成可自证、可追溯的测量动作。

## 为什么需要它

2026-11-02 智能客服 Agent 视觉重构的原始取证目录（`.tmp-shot/`）暴露过三个问题：

1. 两个不同 URL 产出完全相同的错误页字节（`ERR_CONNECTION_REFUSED`），错误页以合法图片身份进入证据链。
2. `probe` 把 vercel.com 首页当成目标站（两张图哈希相同）。
3. 4 个脚本从未入库，证据留下了，能力丢了。

本工具把「有效性自证」前置到拍摄动作，并将结论写入 `manifest.json`。

## 用法

```bash
# 拍摄 + 校验（默认新开标签页，不劫持已有页面；无 CDP 时自动启动 headless Edge）
node scripts/visual-verify/visual-verify.mjs capture \
  --url http://127.0.0.1:8801/ \
  --out .tmp-shot/evidence/chat-1440.png \
  --width 1440 --height 900 \
  --assert-title "智能客服" --assert-text "小织"

# 窄屏 + 溢出定位
node scripts/visual-verify/visual-verify.mjs measure \
  --url http://127.0.0.1:8801/ --width 390 --height 844

# 部署连通性探测（只发 HTTP，不截图）
node scripts/visual-verify/visual-verify.mjs probe \
  --url https://support-agent-eta-swart.vercel.app/
```

## 目录约定

- `.tmp-shot/evidence/`：只放 `verdict=valid` 的图与 `manifest.json`；校验失败写成 `*.invalid.png` 供排查，退出码 2。
- `.tmp-shot/profile/`：浏览器状态，可随时删除重建，不属于证据。
- manifest 由脚本自动写入，字段：`file / requestedUrl / finalUrl / viewport / capturedAt / httpStatus / title / titleAssert / textAssert / sha256 / verdict / reasons`。

## 失败模式（先读再排障）

| 现象 | 原因 | 处置 |
|---|---|---|
| 窄屏截图右侧被裁、被误判溢出 | 用 `--window-size`，Windows 有最小窗口宽度 | 本工具用 `Emulation.setDeviceMetricsOverride`，不要改回窗口尺寸 |
| 后台只能拍到登录卡 | 无登录态 | 用测试夹具写入 `localStorage`（参考历史 `shoot-auth.mjs`），不要用生产凭据 |
| 仪表盘有图但数据是假的 | 调用了页面 `render*` 注入样例数据 | 该图只证明渲染层；鉴权/取数/持久化需另测 |
| 线上与本地像素一致但仍不可用 | 运行态降级（无云端/无模型凭据） | 产物门之外另跑运行态门：`/api/health` 的 `cloud_ready`、`llm_ready` |
