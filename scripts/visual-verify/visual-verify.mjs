#!/usr/bin/env node
/**
 * visual-verify —— 渲染产物取证工具（单文件，零依赖，Node 22+）
 *
 * 为什么存在：
 *   截图"生成成功"不等于"拍到了目标页面"。2026-11-02 的原始取证目录里，
 *   两个不同 URL 产出过完全相同的错误页字节；probe 也把 vercel.com 首页当成过目标站。
 *   本工具把「有效性自证」前置到拍摄动作里，并把结论写进 manifest，
 *   让文件名不再承载语义。
 *
 * 子命令：
 *   capture  拍摄并校验（默认新开标签页，不劫持已有页面）
 *   measure  测量窄屏横向溢出，输出最外层越界元素
 *   probe    只做 HTTP 连通性探测，不产生截图
 *
 * 示例：
 *   node scripts/visual-verify/visual-verify.mjs capture \
 *     --url http://127.0.0.1:8801/ --out .tmp-shot/evidence/chat-1440.png \
 *     --width 1440 --height 900 --assert-text "智能客服" --assert-title "智能客服"
 *   node scripts/visual-verify/visual-verify.mjs measure \
 *     --url http://127.0.0.1:8801/ --width 390 --height 844
 *   node scripts/visual-verify/visual-verify.mjs probe --url https://example.com/
 *
 * 约定：
 *   evidence/ 只放"断言通过"的图与 manifest；校验失败写成 *.invalid.png 供排查。
 *   profile/  是浏览器状态，可随时重建，不进证据目录。
 */
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { spawn } from 'node:child_process';
import { dirname, resolve, join } from 'node:path';

const DEFAULT_PORT = 9333;
const DEFAULT_PROFILE = '.tmp-shot/profile';
const DEFAULT_EVIDENCE_HINT = '.tmp-shot/evidence';
const ERROR_PATTERNS = [
  'ERR_CONNECTION_REFUSED',
  'ERR_CONNECTION_TIMED_OUT',
  'ERR_NAME_NOT_RESOLVED',
  '无法访问此页面',
  "This site can't be reached",
  '拒绝连接',
  '响应时间太长',
];

function parseArgs(argv) {
  const [command, ...rest] = argv;
  const args = { _: [] };
  for (let i = 0; i < rest.length; i++) {
    const token = rest[i];
    if (!token.startsWith('--')) { args._.push(token); continue; }
    const key = token.slice(2);
    const next = rest[i + 1];
    if (next === undefined || next.startsWith('--')) { args[key] = true; continue; }
    args[key] = next;
    i++;
  }
  return { command, args };
}

function num(value, fallback) {
  const n = Number(value);
  return Number.isFinite(n) ? n : fallback;
}

function sleep(ms) { return new Promise((r) => setTimeout(r, ms)); }

function findEdge() {
  const candidates = [
    process.env.EDGE_PATH,
    'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  ].filter(Boolean);
  return candidates.find((p) => existsSync(p));
}

async function fetchJson(url, init) {
  const res = await fetch(url, init);
  return res.json();
}

async function waitForCdp(port, timeoutMs = 15000) {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    try {
      const info = await fetchJson(`http://127.0.0.1:${port}/json/version`);
      if (info?.webSocketDebuggerUrl) return info;
    } catch { /* 还没起来 */ }
    await sleep(250);
  }
  throw new Error(`CDP 未就绪：127.0.0.1:${port}`);
}

async function openTarget(port) {
  try {
    return await fetchJson(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' });
  } catch {
    const list = await fetchJson(`http://127.0.0.1:${port}/json/list`);
    return list.find((t) => t.type === 'page');
  }
}

class Cdp {
  constructor(ws) {
    this.ws = ws;
    this.id = 0;
    this.pending = new Map();
    this.events = new Map();
    ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        this.pending.get(msg.id)(msg);
        this.pending.delete(msg.id);
      } else if (msg.method) {
        const handlers = this.events.get(msg.method) || [];
        handlers.forEach((h) => h(msg.params));
      }
    });
  }

  static async connect(wsUrl) {
    const ws = new WebSocket(wsUrl);
    await new Promise((res, rej) => {
      ws.addEventListener('open', res, { once: true });
      ws.addEventListener('error', rej, { once: true });
    });
    return new Cdp(ws);
  }

  on(method, handler) {
    const handlers = this.events.get(method) || [];
    handlers.push(handler);
    this.events.set(method, handlers);
  }

  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolvePromise) => {
      this.pending.set(id, resolvePromise);
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }

  close() { try { this.ws.close(); } catch { /* noop */ } }
}

async function connectOrLaunch(args) {
  const port = num(args.port, DEFAULT_PORT);
  let browser = null;
  let version;
  try {
    version = await fetchJson(`http://127.0.0.1:${port}/json/version`);
  } catch {
    if (args['no-launch']) throw new Error(`无法连接 CDP，且指定了 --no-launch（端口 ${port}）`);
    const edge = findEdge();
    if (!edge) throw new Error('找不到 Edge/Chrome 可执行文件，请用 --browser 指定或设置 EDGE_PATH');
    const profile = resolve(args.profile || DEFAULT_PROFILE);
    mkdirSync(profile, { recursive: true });
    const headless = args.headful ? [] : ['--headless=new'];
    browser = spawn(edge, [
      ...headless,
      `--remote-debugging-port=${port}`,
      `--user-data-dir=${profile}`,
      '--no-first-run',
      '--no-default-browser-check',
      '--disable-gpu',
      '--hide-scrollbars',
      'about:blank',
    ], { stdio: 'ignore', detached: false });
    browser.on('error', () => {});
    version = await waitForCdp(port);
  }
  const target = await openTarget(port);
  if (!target?.webSocketDebuggerUrl) throw new Error('无法创建新的浏览器标签页');
  const cdp = await Cdp.connect(target.webSocketDebuggerUrl);
  return { cdp, browser, port, targetId: target.id, browserVersion: version?.Browser };
}

async function setupPage(cdp, width, height, mobile) {
  await cdp.send('Page.enable');
  await cdp.send('Runtime.enable');
  await cdp.send('Network.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', {
    width, height, deviceScaleFactor: 1, mobile,
  });
}

async function navigateAndInspect(cdp, url, settleMs) {
  const statuses = [];
  cdp.on('Network.responseReceived', (p) => {
    if (p?.type === 'Document' && p.response?.url) statuses.push({ url: p.response.url, status: p.response.status });
  });
  cdp.on('Page.loadEventFired', () => statuses.push({ load: Date.now() }));
  const nav = await cdp.send('Page.navigate', { url });
  if (nav?.errorText) throw new Error(`导航失败：${nav.errorText}`);
  await sleep(settleMs);
  const { result } = await cdp.send('Runtime.evaluate', {
    expression: `(() => JSON.stringify({
      title: document.title || '',
      readyState: document.readyState,
      text: (document.body ? document.body.innerText : '').slice(0, 4000),
      clientWidth: document.documentElement.clientWidth,
      scrollWidth: document.documentElement.scrollWidth,
      bodyScrollWidth: document.body ? document.body.scrollWidth : null
    }))()`,
    returnByValue: true,
  });
  const info = JSON.parse(result?.result?.value || '{}');
  const doc = [...statuses].reverse().find((s) => s.url && s.status);
  return { ...info, httpStatus: doc?.status ?? null, finalUrl: nav?.frameId ? url : url };
}

function verdictOf(info, args) {
  const reasons = [];
  if (info.httpStatus !== null && info.httpStatus >= 400) reasons.push(`HTTP ${info.httpStatus}`);
  for (const pattern of ERROR_PATTERNS) {
    if ((info.title + '\n' + info.text).includes(pattern)) reasons.push(`错误页特征：${pattern}`);
  }
  const expectStatus = args['expect-status'];
  if (expectStatus && String(info.httpStatus) !== String(expectStatus)) {
    reasons.push(`HTTP 状态期望 ${expectStatus}，实际 ${info.httpStatus}`);
  }
  const assertTitle = args['assert-title'];
  if (assertTitle && !info.title.includes(assertTitle)) {
    reasons.push(`标题缺少「${assertTitle}」（实际：${info.title}）`);
  }
  const assertText = args['assert-text'];
  if (assertText && !info.text.includes(assertText)) {
    reasons.push(`页面缺少标记文本「${assertText}」`);
  }
  return { verdict: reasons.length ? 'invalid' : 'valid', reasons };
}

function appendManifest(manifestPath, entry) {
  mkdirSync(dirname(manifestPath), { recursive: true });
  let data = { version: 1, entries: [] };
  if (existsSync(manifestPath)) {
    try { data = JSON.parse(readFileSync(manifestPath, 'utf8')); } catch { /* 覆盖坏文件 */ }
    if (!Array.isArray(data.entries)) data.entries = [];
  }
  data.entries.push(entry);
  writeFileSync(manifestPath, JSON.stringify(data, null, 2) + '\n', 'utf8');
}

async function capture(args) {
  const url = args.url;
  const out = args.out;
  if (!url || !out) throw new Error('capture 需要 --url 与 --out');
  const width = num(args.width, 1440);
  const height = num(args.height, 900);
  const mobile = width < 700;
  const settle = num(args.settle, 1500);
  const full = Boolean(args.full);
  const manifestPath = resolve(args.manifest || join(dirname(resolve(out)), 'manifest.json'));

  const { cdp, browser, browserVersion } = await connectOrLaunch(args);
  try {
    await setupPage(cdp, width, height, mobile);
    const info = await navigateAndInspect(cdp, url, settle);
    const { verdict, reasons } = verdictOf(info, args);

    const shot = await cdp.send('Page.captureScreenshot', {
      format: 'png',
      captureBeyondViewport: full,
    });
    const buffer = Buffer.from(shot.result.data, 'base64');
    const sha256 = createHash('sha256').update(buffer).digest('hex');

    const finalOut = verdict === 'valid' || args['keep-invalid']
      ? resolve(out)
      : resolve(out.replace(/\.png$/i, '') + '.invalid.png');
    mkdirSync(dirname(finalOut), { recursive: true });
    writeFileSync(finalOut, buffer);

    const entry = {
      kind: 'capture',
      file: finalOut,
      requestedUrl: url,
      finalUrl: info.finalUrl,
      viewport: { width, height, mobile, fullPage: full },
      capturedAt: new Date().toISOString(),
      httpStatus: info.httpStatus,
      title: info.title,
      titleAssert: args['assert-title'] || null,
      textAssert: args['assert-text'] || null,
      docClientWidth: info.clientWidth,
      docScrollWidth: info.scrollWidth,
      sha256,
      verdict,
      reasons,
      browser: browserVersion || null,
    };
    appendManifest(manifestPath, entry);

    const summary = `[${verdict}] ${finalOut} ${width}x${height} http=${info.httpStatus} sha256=${sha256.slice(0, 12)}`;
    console.log(summary);
    if (reasons.length) console.error('  原因：\n  - ' + reasons.join('\n  - '));
    if (verdict !== 'valid' && !args['keep-invalid']) process.exitCode = 2;
    return entry;
  } finally {
    cdp.close();
    if (browser) { try { browser.kill(); } catch { /* noop */ } }
  }
}

async function measure(args) {
  const url = args.url;
  if (!url) throw new Error('measure 需要 --url');
  const width = num(args.width, 390);
  const height = num(args.height, 844);
  const settle = num(args.settle, 1200);
  const { cdp, browser } = await connectOrLaunch(args);
  try {
    await setupPage(cdp, width, height, width < 700);
    const info = await navigateAndInspect(cdp, url, settle);
    const evalRes = await cdp.send('Runtime.evaluate', {
      expression: `(() => {
        const vw = document.documentElement.clientWidth;
        const offenders = [];
        for (const el of document.querySelectorAll('*')) {
          const r = el.getBoundingClientRect();
          if (r.width === 0 && r.height === 0) continue;
          if (r.right > vw + 1) offenders.push({
            tag: el.tagName.toLowerCase(),
            cls: typeof el.className === 'string' ? el.className : '',
            id: el.id || '',
            left: Math.round(r.left), right: Math.round(r.right), width: Math.round(r.width),
            scrollW: el.scrollWidth, clientW: el.clientWidth
          });
        }
        const tops = offenders.filter((o) => !offenders.some((p) =>
          p !== o && p.left <= o.left && p.right >= o.right && (p.right - p.left) > (o.right - o.left)));
        return JSON.stringify({
          url: location.href, title: document.title, vw, docW: document.documentElement.scrollWidth,
          overflow: document.documentElement.scrollWidth > vw + 1,
          offenders: tops.slice(0, 25)
        }, null, 2);
      })()`,
      returnByValue: true,
    });
    if (evalRes.result?.exceptionDetails) {
      throw new Error(`测量脚本执行失败：${evalRes.result.exceptionDetails.text}`);
    }
    const value = evalRes.result?.result?.value;
    if (typeof value !== 'string') throw new Error('测量脚本未返回 JSON 字符串');
    console.log(value);
    return JSON.parse(value);
  } finally {
    cdp.close();
    if (browser) { try { browser.kill(); } catch { /* noop */ } }
  }
}

async function probe(args) {
  const url = args.url;
  if (!url) throw new Error('probe 需要 --url');
  const timeout = num(args.timeout, 10000);
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeout);
  try {
    const res = await fetch(url, { redirect: 'follow', signal: controller.signal });
    const text = await res.text();
    let title = '';
    const m = text.match(/<title[^>]*>([^<]*)<\/title>/i);
    if (m) title = m[1].trim();
    const out = { requestedUrl: url, finalUrl: res.url, status: res.status, ok: res.ok, title };
    console.log(JSON.stringify(out, null, 2));
    return out;
  } catch (err) {
    const out = { requestedUrl: url, ok: false, error: err.name === 'AbortError' ? `timeout ${timeout}ms` : String(err) };
    console.log(JSON.stringify(out, null, 2));
    if (!args['allow-fail']) process.exitCode = 2;
    return out;
  } finally {
    clearTimeout(timer);
  }
}

async function main() {
  const { command, args } = parseArgs(process.argv.slice(2));
  if (args.browser) process.env.EDGE_PATH = args.browser;
  try {
    if (command === 'capture') await capture(args);
    else if (command === 'measure') await measure(args);
    else if (command === 'probe') await probe(args);
    else {
      console.log(`visual-verify 用法：
  capture --url <url> --out <png> [--width 1440] [--height 900] [--full]
          [--assert-title <text>] [--assert-text <text>] [--expect-status 200]
          [--manifest <json>] [--port 9333] [--profile ${DEFAULT_PROFILE}] [--settle 1500]
  measure --url <url> [--width 390] [--height 844]
  probe   --url <url> [--timeout 10000] [--allow-fail]
通用：--no-launch 连接已有 CDP；--headful 显示浏览器窗口；--browser <exe>
默认证据目录建议：${DEFAULT_EVIDENCE_HINT}（profile 默认可随时删除）`);
      if (!command) process.exitCode = 1;
    }
  } catch (err) {
    console.error(`[error] ${err.message}`);
    process.exitCode = 1;
  }
}

main();
