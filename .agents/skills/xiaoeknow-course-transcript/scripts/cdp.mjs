// 最小 CDP 客户端 —— 零依赖，仅用 Node 22 内置模块
//
// 用法：
//   node cdp.mjs list                                  枚举页面目标
//   node cdp.mjs goto "<url>" [targetIndex]            导航并等待 load
//   node cdp.mjs text [targetIndex]                    输出 document.body.innerText
//   node cdp.mjs eval "<jsExpr>" [targetIndex]         求值（支持 Promise）
//   node cdp.mjs shot "<out.png>" [targetIndex]        截图
//   node cdp.mjs net [ms] [targetIndex]               刷新并枚举网络请求 URL
//   node cdp.mjs api [ms] [targetIndex] "<out.json>"  抓取视频详情接口的响应体
//
// 端口：环境变量 CDP_PORT，默认 9222。
//
// 为什么不用 fetch：Node 的 fetch 会继承系统代理，回环请求会被代理吞掉。

import http from 'node:http';
import fs from 'node:fs';

const PORT = Number(process.env.CDP_PORT || 9222);
const USAGE =
  'USAGE: list | goto <url> [i] | text [i] | eval <js> [i] | shot <out.png> [i] | net [ms] [i] | api [ms] [i] <out.json>';

function getJson(path) {
  return new Promise((res, rej) => {
    const req = http.get(
      { host: '127.0.0.1', port: PORT, path, timeout: 8000 },
      (r) => {
        let b = '';
        r.setEncoding('utf8');
        r.on('data', (c) => (b += c));
        r.on('end', () => {
          try { res(JSON.parse(b)); } catch { rej(new Error('bad json: ' + b.slice(0, 120))); }
        });
      }
    );
    req.on('timeout', () => req.destroy(new Error('http timeout')));
    req.on('error', (e) => rej(e));
  });
}

async function pages() {
  const all = await getJson('/json/list');
  return all.filter((t) => t.type === 'page');
}

function connect(wsUrl) {
  return new Promise((res, rej) => {
    const ws = new WebSocket(wsUrl);
    const timer = setTimeout(() => rej(new Error('ws connect timeout')), 10000);
    ws.addEventListener('open', () => { clearTimeout(timer); res(ws); });
    ws.addEventListener('error', () => { clearTimeout(timer); rej(new Error('ws error')); });
  });
}

function makeSend(ws) {
  let id = 0;
  const pending = new Map();
  const listeners = [];
  ws.addEventListener('message', (ev) => {
    let m;
    try { m = JSON.parse(ev.data); } catch { return; }
    if (m.id && pending.has(m.id)) {
      const { res, rej } = pending.get(m.id);
      pending.delete(m.id);
      if (m.error) rej(new Error(JSON.stringify(m.error)));
      else res(m.result);
    } else if (m.method) {
      listeners.forEach((fn) => fn(m));
    }
  });
  const send = (method, params = {}) =>
    new Promise((res, rej) => {
      const i = ++id;
      pending.set(i, { res, rej });
      ws.send(JSON.stringify({ id: i, method, params }));
      setTimeout(() => {
        if (pending.has(i)) { pending.delete(i); rej(new Error('cdp timeout: ' + method)); }
      }, 45000);
    });
  send.onEvent = (fn) => listeners.push(fn);
  return send;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function evaluate(send, expression, userGesture = false) {
  const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true, userGesture });
  if (r.exceptionDetails) console.log('EXCEPTION', JSON.stringify(r.exceptionDetails).slice(0, 300));
  const v = r.result && r.result.value;
  return typeof v === 'string' ? v : JSON.stringify(v, null, 1);
}

async function main() {
  const cmd = process.argv[2];
  if (!cmd || cmd === '-h' || cmd === '--help') { console.log(USAGE); return; }

  const list = await pages();
  if (cmd === 'list') {
    if (!list.length) return console.log('NO_PAGE_TARGET');
    list.forEach((p, i) => console.log(i, '|', (p.title || '').slice(0, 50), '|', (p.url || '').slice(0, 110)));
    return;
  }
  if (!list.length) { console.log('NO_PAGE_TARGET'); return; }

  const takesIdx = ['goto', 'eval', 'shot'].includes(cmd) ? 4 : 3;
  const idx = Number(process.argv[takesIdx] || 0);
  const target = list[idx] || list[0];
  const ws = await connect(target.webSocketDebuggerUrl);
  const send = makeSend(ws);

  try {
    if (cmd === 'goto') {
      await send('Page.enable');
      let loaded = false;
      send.onEvent((m) => { if (m.method === 'Page.loadEventFired') loaded = true; });
      await send('Page.navigate', { url: process.argv[3] });
      for (let i = 0; i < 50 && !loaded; i++) await sleep(500);
      await sleep(4000);
      console.log(await evaluate(send, 'JSON.stringify({url:location.href,title:document.title,len:document.body.innerText.length})'));
    } else if (cmd === 'text') {
      console.log(await evaluate(send, 'document.body.innerText'));
    } else if (cmd === 'eval') {
      console.log(await evaluate(send, process.argv[3]));
    } else if (cmd === 'shot') {
      const r = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(process.argv[3] || 'shot.png', Buffer.from(r.data, 'base64'));
      console.log('SHOT ' + (process.argv[3] || 'shot.png') + ' ' + r.data.length);
    } else if (cmd === 'net') {
      const ms = Number(process.argv[3] || 18000);
      const hits = [];
      send.onEvent((m) => {
        if (m.method === 'Network.requestWillBeSent') {
          const u = m.params.request.url;
          if (!/aegis\.qq\.com|learnreport|check-auth|\.png|\.jpg|\.woff|\.css/i.test(u)) hits.push((m.params.type || '?') + ' ' + u);
        }
      });
      await send('Network.enable');
      await send('Page.enable');
      await send('Page.reload', { ignoreCache: true });
      await sleep(Math.min(ms, 6000));
      await evaluate(send, '(()=>{const v=document.querySelector("video");if(v){v.muted=true;v.play&&v.play().catch(()=>0)}return 1})()', true);
      await sleep(ms);
      const uniq = [...new Set(hits)];
      console.log(JSON.stringify(uniq.slice(0, 90), null, 1));
      console.log('TOTAL ' + uniq.length);
    } else if (cmd === 'api') {
      const ms = Number(process.argv[3] || 20000);
      const want = /get_play_info|ai\.captions|detail_info|video\.detail/i;
      const reqs = new Map();
      const out = {};
      send.onEvent((m) => {
        if (m.method === 'Network.requestWillBeSent' && want.test(m.params.request.url)) {
          reqs.set(m.params.requestId, { url: m.params.request.url, post: (m.params.request.postData || '').slice(0, 1200) });
        }
        if (m.method === 'Network.loadingFinished' && reqs.has(m.params.requestId)) {
          const info = reqs.get(m.params.requestId);
          reqs.delete(m.params.requestId);
          send('Network.getResponseBody', { requestId: m.params.requestId })
            .then((r) => { out[info.url] = { post: info.post, body: (r.body || '').slice(0, 60000) }; })
            .catch((e) => { out[info.url] = { post: info.post, err: e.message }; });
        }
      });
      await send('Network.enable');
      await send('Page.enable');
      await send('Page.reload', { ignoreCache: false });
      await sleep(ms);
      const path = process.argv[5] || 'api-dump.json';
      fs.writeFileSync(path, JSON.stringify(out, null, 1), 'utf8');
      for (const [u, v] of Object.entries(out)) {
        console.log('=== ' + u.replace(/^https?:\/\/[^/]+/, ''));
        console.log('  post: ' + (v.post || '').slice(0, 300));
        console.log('  body: ' + (v.body || v.err || '').slice(0, 400));
      }
      console.log('SAVED ' + path + ' (' + Object.keys(out).length + ' responses)');
    } else {
      console.log(USAGE);
    }
  } finally {
    try { ws.close(); } catch {}
  }
}

main().catch((e) => { console.error('ERR', e.message); process.exit(1); });
