// A shared proxy that knows HTTP and nothing about orders. Run: node blind_proxy.mjs
import http from 'node:http';
// ---------------------------------------------------------------- the origin: Orchard
const product = { sku: 'MUG-01', price: 2495 }, order = { id: 'ord_7Q2M9KX4', status: 'authorized' };
let seen = [], broken = false;
const origin = http.createServer((q, r) => {
  const act = `${q.method} ${q.url}`;
  seen.push(act);
  if (q.headers.authorization !== 'Bearer ines') return r.writeHead(401).end();
  if (act.endsWith('/capture')) order.status = 'paid';                       // the work is done here
  if (act.endsWith('/cancel')) order.status = 'canceled';
  if (act.startsWith('PATCH')) product.price = 2695;
  if (q.headers['x-break'] && !broken) { broken = true; return q.socket.destroy(); } // answer lost once
  const isOrder = q.url.startsWith('/v1/orders'), body = JSON.stringify(isOrder ? order : product);
  const tag = `"${isOrder ? order.status : product.price}"`;
  const cc = q.method !== 'GET' ? 'no-store' : isOrder ? 'public, no-cache' : 'public, max-age=60';
  const h = { 'cache-control': cc, etag: tag };
  if (q.headers['if-none-match'] === tag) return r.writeHead(304, h).end();
  r.writeHead(200, h).end(body);
});
// ---------------------------------------------------------------- the proxy: only HTTP
const IDEMPOTENT = ['GET', 'HEAD', 'OPTIONS', 'PUT', 'DELETE'], store = new Map();
const forward = (q, extra = {}) => new Promise((ok, fail) => {
  const u = http.request({ host: '127.0.0.1', port: 8001, method: q.method, path: q.url, agent: false,
    headers: { ...q.headers, ...extra } }, async r => {
    let b = ''; for await (const c of r) b += c; ok({ status: r.statusCode, h: r.headers, b }); });
  u.on('error', fail).end();
});
const proxy = http.createServer(async (q, r) => {
  const say = (did, a) => r.writeHead(a.status, { 'x-proxy': did }).end(a.b);
  const hit = q.method === 'GET' && store.get(q.url);
  if (hit && Date.now() < hit.until) return say('reused, origin not asked', hit);
  let a, did = 'passed on';
  const extra = hit ? { 'if-none-match': hit.h.etag } : {};
  try { a = await forward(q, extra); } catch {
    if (!IDEMPOTENT.includes(q.method)) return say('no answer, NOT repeated', { status: 502, b: '' });
    a = await forward(q, extra); did = 'no answer, repeated';
  }
  if (a.status === 304 && hit) return say('revalidated, body from store', hit);
  if (!['GET', 'HEAD'].includes(q.method) && a.status < 400) store.delete(q.url);  // RFC 9111, 4.4
  const cc = a.h['cache-control'] ?? '';
  if (q.method === 'GET' && a.status === 200 && cc.includes('public'))
    store.set(q.url, { ...a, until: Date.now() + 1000 * (/max-age=(\d+)/.exec(cc)?.[1] ?? 0) });
  say(did, a);
});
// ---------------------------------------------------------------- thirteen requests
await Promise.all([origin.listen(8001, '127.0.0.1'), proxy.listen(8002, '127.0.0.1')].map(s => new Promise(k => s.on('listening', k))));
const O = '/v1/orders/ord_7Q2M9KX4', P = '/v1/products/MUG-01', L = '/v1/products?q=mug';
for (const [m, u, key = 'ines', brk] of [['GET', P], ['GET', P], ['GET', L], ['PATCH', P], ['GET', P],
  ['GET', L], ['GET', O], ['GET', O], ['GET', O, 'eve'], ['GET', O, 'ines', 1], ['POST', '/v1/payments/pay_3K8D2WQ7/capture', 'ines', 1],
  ['GET', O], ['GET', O + '/cancel', 'ines', 1]]) {
  seen = []; broken = false;
  const r = await fetch('http://127.0.0.1:8002' + u, { method: m,
    headers: { authorization: 'Bearer ' + key, ...(brk && { 'x-break': '1' }) } });
  console.log(`${key.padEnd(4)} ${m.padEnd(5)} ${u.slice(3).padEnd(30)}${brk ? '*' : ' '} ${r.status}  origin: ${seen.length}  `
    + `${r.headers.get('x-proxy').padEnd(29)} ${(await r.text()).replace(/["{}]/g, '')}`);
}
process.exit();
