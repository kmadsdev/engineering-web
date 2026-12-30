// What clients do with a POST after a redirect and after a lost connection. Run: node repeat_lab.mjs
import http from 'node:http';
const listen = s => new Promise(r => s.listen(0, '127.0.0.1', () => r(s.address().port)));
let seen = [], onSocket = new Map();
const port = await listen(http.createServer((q, s) => {
  let body = ''; q.on('data', d => body += d).on('end', () => {
    const [, kind, arg] = q.url.split('/');
    if (kind === 'warm') { onSocket.set(q.socket, 1); return s.end('ok'); }
    if (kind === 'moved') return s.writeHead(+arg, { Location: '/new' }).end();
    seen.push(`${q.method} with ${body.length} B, Content-Type ${q.headers['content-type'] ?? 'gone'}`);
    if (kind === 'die') return q.socket.destroy();          // the order is stored, the answer never leaves
    s.writeHead(201).end();
  });
}));
const url = p => `http://127.0.0.1:${port}/${p}`, json = { 'Content-Type': 'application/json' }, order = '{"film":58204,"size":"10x15","finish":"glossy","copies":1}';
for (const code of [301, 302, 303, 307, 308]) {
  seen = []; await fetch(url(`moved/${code}`), { method: 'POST', headers: json, body: order });
  console.log(code, '->', seen.join(' + '));
}
const agent = new http.Agent({ keepAlive: true, maxSockets: 1 });
const viaAgent = (method, path) => new Promise(done => {
  const q = http.request(url(path), { method, agent, headers: json }, a => a.resume().on('end', () => done('answer')));
  q.on('error', e => done(`${e.code}, reusedSocket=${q.reusedSocket}`)); q.end(method === 'POST' ? order : undefined);
});
const viaFetch = (method, path) => fetch(url(path), { method, headers: json, body: method === 'POST' ? order : undefined })
  .then(a => a.text()).catch(e => `${e.cause.code}`);
for (const [name, send] of [['http.Agent', viaAgent], ['fetch', viaFetch]])
  for (const method of ['GET', 'POST']) {
    await send('GET', 'warm'); seen = []; const r = await send(method, 'die');
    console.log(`${name} ${method} on a reused connection: client sees ${r}, server ran it ${seen.length} time(s)`);
  }
process.exit();
