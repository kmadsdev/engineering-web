// The same order as JSON over HTTP/2 and as a gRPC call, every byte counted on the socket. Run: python3 run.py sizes
import http2 from 'node:http2'; import net from 'node:net'; import crypto from 'node:crypto';
import { once } from 'node:events';
import { bytes, form, number, text } from './message.mjs';
import { frame } from './step1.mjs';

const order = { id: 'ord_7Q2M9KX4', status: 'paid', currency: 'EUR', total: 12990, items: [{ sku: 'MUG-01', quantity: 2, unit_price: 2495 },
  { sku: 'TEAPOT-03', quantity: 1, unit_price: 6500 }, { sku: 'TEA-12', quantity: 1, unit_price: 1500 }], created_at: '2026-03-14T09:26:53Z' };
const packed = form(text(1, order.id), number(2, 2), text(3, 'EUR'), number(4, order.total),
  ...order.items.map(i => bytes(5, form(text(1, i.sku), number(2, i.quantity), number(3, i.unit_price)))), bytes(6, number(1, Date.parse(order.created_at) / 1000)));
const token = 'Bearer ' + crypto.createHash('shake256', { outputLength: 206 }).update('ana').digest('base64url').slice(0, 274);
const ways = {
  'JSON': { ask: { ':method': 'GET', ':path': `/v1/orders/${order.id}` }, body: Buffer.alloc(0),
    head: { 'content-type': 'application/json', etag: '"7"', 'cache-control': 'private, no-cache' }, answer: Buffer.from(JSON.stringify(order)) },
  'gRPC': { ask: { ':method': 'POST', ':path': '/orchard.v1.Orders/GetOrder', 'content-type': 'application/grpc', te: 'trailers' }, body: frame(text(1, order.id)),
    head: { 'content-type': 'application/grpc' }, answer: frame(packed), last: { 'grpc-status': '0' } } };
let way;
const server = http2.createServer().on('stream', stream => stream.resume().on('end', () => {
  stream.respond({ ':status': 200, ...way.head }, { waitForTrailers: !!way.last });
  stream.on('wantTrailers', () => stream.sendTrailers(way.last));
  stream.end(way.answer);
}));
server.listen(0, '127.0.0.1'); await once(server, 'listening');
console.log('        data up  data down | call 1: up  down | call 10: up  down  sum | around the data in call 10');
for (way of Object.values(ways)) {
  const socket = net.connect(server.address().port, '127.0.0.1'), session = http2.connect('http://api.orchard.example', { createConnection: () => socket });
  const quiet = () => new Promise(done => session.ping(() => done())), calls = [], PING = 17;    // a ping has 17 bytes each way
  await quiet(); await new Promise(done => setTimeout(done, 60));        // hello and settings have passed
  for (let i = 0; i < 10; i++) {
    const up = socket.bytesWritten, down = socket.bytesRead;
    const stream = session.request({ ...way.ask, authorization: token, accept: '*/*', 'user-agent': 'orchard-node/14.2' }, { endStream: !way.body.length });
    if (way.body.length) stream.end(way.body);
    stream.resume(); await once(stream, 'close'); await quiet();
    calls.push([socket.bytesWritten - up - PING, socket.bytesRead - down - PING]);
  }
  const pad = (x, n) => String(x).padStart(n), first = calls[0], tenth = calls[9], sum = tenth[0] + tenth[1];
  console.log(way.last ? 'gRPC' : 'JSON', pad(way.body.length, 10), pad(way.answer.length, 10), '|', pad(first[0], 10), pad(first[1], 5), '|',
    pad(tenth[0], 11), pad(tenth[1], 5), pad(sum, 4), '|', pad(sum - way.body.length - way.answer.length, 5));
  session.destroy();
}
process.exit();
