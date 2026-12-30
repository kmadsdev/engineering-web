// Break it: endings that no good server sends, and a proxy that loses the trailers. Run: python3 run.py break_it | break_it proxy
import http2 from 'node:http2';
import { once } from 'node:events';
import { bytes, form, read, text } from './message.mjs';
import { frame, Status } from './step1.mjs';
import { call, connect, one, serve } from './step2.mjs';

const photo = frame(form(text(1, 'The old stadium, 1962'))), grpc = { ':status': 200, 'content-type': 'application/grpc' };
const send = (stream, body, last) => {             // headers, any bytes, and then trailers or none
  stream.respond(grpc, { waitForTrailers: true });
  stream.on('wantTrailers', () => last ? stream.sendTrailers(last) : stream.close());
  stream.end(body);
};
const five = (flag, length) => { const head = Buffer.from([flag, 0, 0, 0, 0]); head.writeUInt32BE(length, 1); return head; };
const big = frame(form(text(1, 'The whole team'), bytes(2, Buffer.alloc(5_000_000, 7))));
const ENDINGS = {
  'photo, then status 0': s => send(s, photo, { 'grpc-status': '0' }),
  'photo, no trailers': s => send(s, photo),
  'only headers, status 5': s => s.respond({ ...grpc, 'grpc-status': '5', 'grpc-message': 'no such photo' }, { endStream: true }),
  'half a photo, status 0': s => send(s, photo.subarray(0, 14), { 'grpc-status': '0' }),
  'half a photo, status 8': s => send(s, photo.subarray(0, 14), { 'grpc-status': '8', 'grpc-message': 'shelf full' }),
  'no photo, status 0': s => send(s, '', { 'grpc-status': '0' }),
  'two photos, status 0': s => send(s, Buffer.concat([photo, photo]), { 'grpc-status': '0' }),
  'photo, status "fine"': s => send(s, photo, { 'grpc-status': 'fine' }),
  'length 4,294,967,295': s => send(s, five(0, 0xffffffff), { 'grpc-status': '0' }),
  'flag 1, nothing announced': s => send(s, Buffer.concat([five(1, 3), Buffer.from('abc')]), { 'grpc-status': '0' }),
  'a photo of 5 MB': s => send(s, big, { 'grpc-status': '0' }),
  'photo, then a reset (2)': s => { s.respond(grpc); s.write(photo, () => setTimeout(() => s.destroy(new Error('crash')), 30)); },
  'reset before any work (7)': s => s.close(7),
  'photo, then a dead line': s => { s.respond(grpc); s.write(photo, () => setTimeout(() => s.session.destroy(), 30)); },
  'HTTP 503 from a proxy': s => { s.respond({ ':status': 503, 'content-type': 'text/html' }); s.end('<h1>Busy</h1>'); },
  'HTTP 200 with a login page': s => { s.respond({ ':status': 200, 'content-type': 'text/html' }); s.end('<h1>Log in</h1>'); },
};
const result = async (session, path, options) => {
  try { return `0   "${read(await one(call(session, path, form(text(1, 'stadium')), options)))[1]}"`; }
  catch (error) { if (!(error instanceof Status)) throw error; return `${String(error.code).padEnd(3)} ${error.message}`; }
};

if (process.argv[2] !== 'proxy') {
  const server = http2.createServer().on('sessionError', () => {});
  server.on('stream', (stream, headers) => {
    stream.on('error', () => {}).resume();
    ENDINGS[decodeURIComponent(headers[':path'].slice(1))](stream);
  });
  server.listen(0, '127.0.0.1'); await once(server, 'listening');
  console.log('the server sends            the caller gets');
  for (const name of Object.keys(ENDINGS)) {
    const session = connect(server.address().port);
    console.log(name.padEnd(27), await result(session, '/' + encodeURIComponent(name)));
    session.destroy();
  }
  const session = connect(server.address().port);
  console.log('5 MB, and a limit of 8 MiB ', await result(session, '/' + encodeURIComponent('a photo of 5 MB'), { limit: 8 * 1024 * 1024 }));
} else {
  const archive = await serve({ '/newspaper.v1.Archive/GetPhoto': async function* () { yield form(text(1, 'The old stadium, 1962')); } });
  const behind = connect(archive.address().port);
  const proxy = http2.createServer().on('stream', (stream, headers) => {     // copies headers and body, and forgets the trailers
    const copy = Object.fromEntries(Object.entries(headers).filter(([name]) => !name.startsWith(':') || name === ':path' || name === ':method'));
    const inner = behind.request(copy);
    stream.pipe(inner);
    inner.on('response', (head, flags) => {
      stream.respond(head, { endStream: !!(flags & 1) });
      if (!(flags & 1)) inner.pipe(stream);
    });
  });
  proxy.listen(0, '127.0.0.1'); await once(proxy, 'listening');
  for (const [name, port] of [['direct', archive.address().port], ['through the proxy', proxy.address().port]]) {
    const session = connect(port);
    for (const method of ['GetPhoto', 'GetFilm']) console.log(name.padEnd(18), method.padEnd(9), await result(session, `/newspaper.v1.Archive/${method}`));
  }
}
process.exit();
