// Step 2: one call. The status comes last, behind the answer. Run: python3 run.py step2
import http2 from 'node:http2';
import net from 'node:net';
import { once } from 'node:events';
import { form, Malformed, number, read, text } from './message.mjs';
import { frame, Reader, Status } from './step1.mjs';

const escape = s => [...Buffer.from(s)].map(b => b < 32 || b > 126 || b === 37 ? '%' + b.toString(16).toUpperCase().padStart(2, '0')
  : String.fromCharCode(b)).join('');
const unescape = s => { try { return decodeURIComponent(s); } catch { return s; } };

// ---- the server: methods = {'/newspaper.v1.Archive/GetPhoto': async function* (message, context) { yield answer; }}
export async function serve(methods, options = {}) {
  const server = http2.createServer(options);
  server.on('sessionError', () => {});
  server.on('stream', async (stream, headers) => {
    const gone = new AbortController();
    stream.on('error', () => {}).on('close', () => gone.abort());    // the caller has hung up, or everything is sent
    let code = 0, words = '';
    const start = extra => stream.respond({ ':status': 200, 'content-type': 'application/grpc', ...extra }, extra ? { endStream: true, sendDate: false } : { waitForTrailers: true, sendDate: false });
    try {
      if (headers[':method'] !== 'POST') return stream.respond({ ':status': 405 }, { endStream: true });
      if (!headers['content-type']?.startsWith('application/grpc')) return stream.respond({ ':status': 415 }, { endStream: true });
      const method = Object.hasOwn(methods, headers[':path']) && methods[headers[':path']], reader = new Reader(), asked = [];
      if (!method) throw new Status(12, `no method ${headers[':path']}`);
      if ((headers['grpc-encoding'] ?? 'identity') !== 'identity') throw new Status(12, 'this server reads no compressed messages');
      for await (const piece of stream.iterator({ destroyOnReturn: false })) {     // after an error we still want to answer
        asked.push(...reader.push(piece));
        if (asked.length > 1) break;                                 // nobody may fill the memory with messages
      }
      if (asked.length !== 1 || reader.inside) throw new Status(reader.inside ? 13 : 12, 'expected exactly one whole message');
      for await (const answer of method(asked[0], { headers, signal: gone.signal })) {
        if (stream.destroyed) return;
        if (!stream.headersSent) start();
        if (!stream.write(frame(answer))) await once(stream, 'drain', { signal: gone.signal });
      }
    } catch (error) {
      [code, words] = error instanceof Status ? [error.code, error.message]
        : error instanceof Malformed ? [13, error.message] : [2, 'the method failed'];   // no details for strangers
    }
    if (stream.destroyed) return;
    const last = { 'grpc-status': String(code), ...words && { 'grpc-message': escape(words) } };
    if (!stream.headersSent) {                                       // "trailers-only": headers and status in one
      start(last); stream.resume();
      return setTimeout(() => stream.close(), 1000).unref();          // whoever still sends gets a second, then we hang up
    }
    stream.on('wantTrailers', () => stream.sendTrailers(last));
    stream.end();
  });
  server.listen(0, '127.0.0.1'); await once(server, 'listening');
  return server;
}

// ---- the client
const FROM_HTTP = { 400: 13, 401: 16, 403: 7, 404: 12, 429: 14, 502: 14, 503: 14, 504: 14 };
const FROM_RESET = { 7: 14, 8: 1, 11: 8, 12: 7 };                    // all others: 13

export const connect = (port, name = 'archive.example') =>
  http2.connect(`http://${name}`, { createConnection: () => net.connect(port, '127.0.0.1') }).on('error', () => {});

const torn = (session, stream) => session.destroyed ? new Status(14, 'the connection broke')
  : new Status(FROM_RESET[stream.rstCode] ?? 13, `the stream was reset with code ${stream.rstCode}`);

export async function* call(session, path, message, { headers = {}, signal, limit } = {}) {
  let first, last, stream;
  try {
    stream = session.request({ ':method': 'POST', ':path': path, ...headers, te: 'trailers', 'content-type': 'application/grpc' }, { signal });
  } catch { throw new Status(14, 'no connection'); }
  stream.on('response', h => first = h).on('trailers', h => last = h).on('error', () => {});
  const reader = new Reader(limit); let read = false;
  try {
    stream.end(frame(message));
    for await (const piece of stream) {
      if (first?.['content-type']?.startsWith('application/grpc')) yield* reader.push(piece);
    }
    read = true;
  } catch (error) {
    if (error instanceof Status) throw error;                        // too large, or a flag that nobody announced
    throw signal?.aborted ? new Status(1, 'canceled here') : torn(session, stream);
  } finally { if (!read && !stream.closed) stream.close(http2.constants.NGHTTP2_CANCEL); }   // hang up: nobody reads on
  const end = last ?? first ?? {}, code = end['grpc-status'];        // trailers-only: the status is in the first block
  if (code === undefined) {
    if (!stream.closed) await once(stream, 'close');
    if (stream.rstCode || session.destroyed) throw torn(session, stream);
    if (first?.[':status'] === 200 && first['content-type']?.startsWith('application/grpc')) throw new Status(13, 'the stream ended without a status');
    throw new Status(FROM_HTTP[first?.[':status']] ?? 2, `HTTP ${first?.[':status']} without a status`);
  }
  if (!/^\d+$/.test(code)) throw new Status(2, `status "${code}" isn't a number`);
  if (code !== '0') throw new Status(Number(code), unescape(end['grpc-message'] ?? ''));
  if (reader.inside) throw new Status(13, 'status 0, but the last message was cut');
}

export async function one(answers) {                                 // for methods with exactly one answer
  const all = [];
  for await (const answer of answers) all.push(answer);
  if (all.length !== 1) throw new Status(13, `${all.length} answers in place of one`);
  return all[0];
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const photos = new Map([['stadium', 'The old stadium, 1962']]);
  const archive = await serve({
    '/newspaper.v1.Archive/GetPhoto': async function* (message) {
      const subject = String(read(message)[1] ?? '');
      if (!subject) throw new Status(3, 'line 1, the subject, is empty');
      if (!photos.has(subject)) throw new Status(5, `no photo of "${subject}"`);
      yield form(text(1, photos.get(subject)));
    },
  });
  const session = connect(archive.address().port);
  for (const [method, subject] of [['GetPhoto', 'stadium'], ['GetPhoto', 'café'], ['GetFilm', 'stadium']]) {
    try {
      const answer = await one(call(session, `/newspaper.v1.Archive/${method}`, form(text(1, subject), number(2, 1962))));
      console.log(`${method} ${subject}: status 0, "${read(answer)[1]}"`);
    } catch (error) { console.log(`${method} ${subject}: status ${error.code}, ${error.message}`); }
  }
  process.exit();
}
