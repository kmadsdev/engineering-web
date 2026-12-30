// One order in five API styles, counted on the socket, and the sums of the page. Run: node styles.mjs
import http2 from 'node:http2'; import net from 'node:net'; import crypto from 'node:crypto';
const order = '{"id":"ord_7Q2M9KX4","status":"paid","currency":"EUR","total":12990,"items":[{"sku":"MUG-01","quantity":2,'
  + '"unit_price":2495},{"sku":"TEAPOT-03","quantity":1,"unit_price":6500},{"sku":"TEA-12","quantity":1,"unit_price":1500}],'
  + '"created_at":"2026-03-14T09:26:53Z"}', o = JSON.parse(order), id = o.id;
const vint = n => n < 128 ? [n] : [n & 127 | 128, ...vint(Math.floor(n / 128))];
const str = (f, s) => [f << 3 | 2, s.length, ...Buffer.from(s)], num = (f, n) => [f << 3, ...vint(n)];
const msg = (f, b) => [f << 3 | 2, b.length, ...b], frame = b => Buffer.from([0, 0, 0, 0, b.length, ...b]);
const pb = [...str(1, id), ...num(2, 2), ...str(3, 'EUR'), ...num(4, o.total), ...o.items.flatMap(i => msg(5,
  [...str(1, i.sku), ...num(2, i.quantity), ...num(3, i.unit_price)])), ...msg(6, num(1, Date.parse(o.created_at) / 1000))];
const soap = b => '<?xml version="1.0" encoding="utf-8"?><soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">'
  + `<soap:Body>${b}</soap:Body></soap:Envelope>`, ns = 'xmlns="urn:orchard:orders:v1"';
const xml = (k, v) => Array.isArray(v) ? `<${k}>${v.map(i => xml('item', i)).join('')}</${k}>`
  : typeof v === 'object' ? `<${k}>${Object.entries(v).map(e => xml(...e)).join('')}</${k}>` : `<${k}>${v}</${k}>`;
const js = 'application/json', styles = {
  'REST': ['GET', `/v1/orders/${id}`, {}, '', { 'content-type': js, etag: '"7"', 'cache-control': 'private, no-cache' }, order],
  'JSON-RPC': ['POST', '/rpc', { 'content-type': js }, `{"jsonrpc":"2.0","id":7,"method":"order.get","params":{"id":"${id}"}}`,
    { 'content-type': js }, `{"jsonrpc":"2.0","id":7,"result":${order}}`],
  'GraphQL': ['POST', '/graphql', { 'content-type': js }, JSON.stringify({ query: 'query($id:ID!){order(id:$id){id status '
    + 'currency total items{sku quantity unit_price} created_at}}', variables: { id } }), { 'content-type': js }, `{"data":{"order":${order}}}`],
  'gRPC': ['POST', '/orchard.v1.Orders/GetOrder', { 'content-type': 'application/grpc', te: 'trailers' }, frame(str(1, id)),
    { 'content-type': 'application/grpc' }, frame(pb), { 'grpc-status': '0' }],
  'SOAP 1.1': ['POST', '/soap', { 'content-type': 'text/xml; charset=utf-8', soapaction: '"urn:orchard:orders:v1/GetOrder"' },
    soap(`<GetOrder ${ns}><id>${id}</id></GetOrder>`), { 'content-type': 'text/xml; charset=utf-8' },
    soap(xml('GetOrderResponse', o).replace('>', ` ${ns}>`))] };
const token = 'Bearer ' + crypto.createHash('shake256', { outputLength: 206 }).update('ana').digest('base64url').slice(0, 274);
let cur;                                             // the style that is measured now
const server = http2.createServer().on('stream', s => { s.resume(); s.on('end', () => {
  s.respond({ ':status': 200, ...cur[4] }, { waitForTrailers: !!cur[6] });
  if (cur[6]) s.on('wantTrailers', () => s.sendTrailers(cur[6]));
  s.end(cur[5]); }); });
await new Promise(k => server.listen(8003, '127.0.0.1', k));
console.log('style      body up  body down | call 1: up  down | call 10: up  down  sum | headers in call 10');
for (const [name, s] of Object.entries(styles)) {
  cur = s; const sock = net.connect(8003, '127.0.0.1'), c = http2.connect('http://api.orchard.example', { createConnection: () => sock });
  await new Promise(k => c.ping(() => k())); await new Promise(k => setTimeout(k, 30));
  const got = [];
  for (let i = 0; i < 10; i++) {
    const w = sock.bytesWritten, r = sock.bytesRead;
    const q = c.request({ ':method': s[0], ':path': s[1], authorization: token, accept: '*/*', 'user-agent': 'orchard-node/14.2', ...s[2] },
      { endStream: !s[3].length });
    if (s[3].length) q.end(s[3]);
    q.resume(); await new Promise(k => q.on('close', k)); await new Promise(k => setTimeout(k, 20));
    got.push([sock.bytesWritten - w, sock.bytesRead - r]);
  }
  const [a, z] = [got[0], got[9]], n = x => Buffer.byteLength(x), p = (x, w) => String(x).padStart(w), t = z[0] + z[1];
  console.log(name.padEnd(9), p(n(s[3]), 8), p(n(s[5]), 9), ' |', p(a[0], 10), p(a[1], 5), ' |', p(z[0], 11), p(z[1], 5), p(t, 5),
    ' |', p(t - n(s[3]) - n(s[5]), 6));
  c.destroy();
}
// a rolling deploy of 6 instances that keep sessions in memory: a lost session starts again on one of the other 5
const L = []; for (let k = 5; k >= 0; k--) L[k] = 1 + L.slice(k + 1).reduce((x, y) => x + y, 0) / 5;
const mean = L.reduce((x, y) => x + y) / 6; let lost = 0; const N = 1e6;
for (let n = 0; n < N; n++) for (let at = Math.random() * 6 | 0, k = 0; k < 6; k++)
  if (at === k) { lost++; at = (k + 1 + (Math.random() * 5 | 0)) % 6; }
console.log(`\nlogins per client in one deploy: ${mean.toFixed(4)} (closed form ${((1.2 ** 6 - 1) / 0.2 / 6).toFixed(4)}, simulated `
  + `${(lost / N).toFixed(3)}), first instance ${L[0].toFixed(3)}, 12,000 clients: ${(12000 * mean).toFixed(0)}`);
console.log(`token: 223 B x 345.6 M a day = ${(223 * 345.6e6 / 1e9).toFixed(1)} GB = ${(223 * 4000 * 8 / 1e6).toFixed(1)} Mbit/s`);
console.log(`round trips of 80 ms: 7 in a row ${7 * 80} ms, 3 levels ${3 * 80} ms, 1 call 80 ms, new connection + ${2 * 80} ms`);
process.exit();
