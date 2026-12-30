// Bytes of header lines, plain and after HPACK (the encoder nghttp2 inside Node.js). Started by overhead.py.
import http2 from 'node:http2'; import net from 'node:net';
const token = 'Bearer ' + Array.from({ length: 274 }, (_, i) => 'eyJhbGciOiJFUzI1NiIsImtpZCI6Ik9yY2hhcmQtMjAyNi0xMiJ9'[(i * 7 + (i >> 3)) % 52]).join('');
const hex = (seed, n) => Array.from({ length: n }, (_, i) => ((seed * 7919 + i * i * 31 + i * 7) % 16).toString(16)).join('');
const fields = i => [
  ['client', 'Host', 'api.orchard.example'], ['client', 'User-Agent', 'orchard-python/9.4.0'],
  ['client', 'Accept', 'application/json'], ['client', 'Accept-Encoding', 'gzip, br'],
  ['client', 'Authorization', token], ['client', 'Orchard-Version', '2026-09-15'],
  ['client', 'Orchard-Client', 'os=linux, runtime=python/3.14, tls=1.3'], ['client', 'If-None-Match', '"ord_7Q2M9KX4-7"'],
  ['CDN', 'X-Forwarded-For', '198.51.100.7, 203.0.113.20'], ['CDN', 'X-Forwarded-Proto', 'https'],
  ['CDN', 'Via', '2 cdn.orchard.example, 1.1 gw3.orchard.example'], ['gateway', 'X-Request-Id', `req_${hex(i, 24)}`],
  ['gateway', 'traceparent', `00-${hex(i + 3, 32)}-${hex(i + 5, 16)}-01`], ['gateway', 'Orchard-Account', 'acct_5H8T2LWC']];
const size = l => l.reduce((a, [n, v]) => a + n.length + 2 + v.length + 2, 0), pairs = l => l.map(f => f.slice(-2));

// ---- a page of 60 calls: what a browser sends (set, in the form that Chromium uses), and what api.github.com answered
//      on 24 December 2026 (captured, 5 values change from call to call as they did there)
const paths = i => `/v1/orders/ord_${(0x2f4c1a + i * 7919).toString(36).toUpperCase().padStart(8, '7')}`;
const asks = i => [['Host', 'api.orchard.example'], ['User-Agent', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36'],
  ['Accept', 'application/json'], ['Accept-Language', 'en-US,en;q=0.9'], ['Accept-Encoding', 'gzip, deflate, br, zstd'],
  ['Authorization', token], ['Origin', 'https://shop.example'], ['Referer', 'https://shop.example/'],
  ['Sec-CH-UA', '"Chromium";v="159", "Google Chrome";v="159", "Not_A Brand";v="99"'], ['Sec-CH-UA-Mobile', '?0'], ['Sec-CH-UA-Platform', '"macOS"'],
  ['Sec-Fetch-Site', 'cross-site'], ['Sec-Fetch-Mode', 'cors'], ['Sec-Fetch-Dest', 'empty'], ['Priority', 'u=1, i']];
const answers = i => [['Date', 'Thu, 24 Dec 2026 02:14:48 GMT'], ['Content-Type', 'application/json; charset=utf-8'], ['Cache-Control', 'public, max-age=60, s-maxage=60'],
  ['Vary', 'Accept,Accept-Encoding, Accept, X-Requested-With'], ['ETag', `W/"${hex(i, 64)}"`], ['Last-Modified', `Thu, 24 Dec 2026 01:${10 + i % 50}:27 GMT`],
  ['X-GitHub-Media-Type', 'github.v3; format=json'], ['x-github-api-version-selected', '2022-11-28'],
  ['Access-Control-Expose-Headers', 'ETag, Link, Location, Retry-After, X-GitHub-OTP, X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Used, X-RateLimit-Resource, X-RateLimit-Reset, X-OAuth-Scopes, X-Accepted-OAuth-Scopes, X-Poll-Interval, X-GitHub-Media-Type, X-GitHub-SSO, X-GitHub-Request-Id, Deprecation, Sunset, Warning'],
  ['Access-Control-Allow-Origin', '*'], ['Strict-Transport-Security', 'max-age=31536000; includeSubdomains; preload'], ['X-Frame-Options', 'deny'],
  ['X-Content-Type-Options', 'nosniff'], ['X-XSS-Protection', '0'], ['Referrer-Policy', 'origin-when-cross-origin, strict-origin-when-cross-origin'],
  ['Content-Security-Policy', "default-src 'none'"], ['Server', 'github.com'], ['Accept-Ranges', 'bytes'], ['X-RateLimit-Limit', '60'],
  ['X-RateLimit-Remaining', `${60 - i}`], ['X-RateLimit-Used', `${i}`], ['X-RateLimit-Resource', 'core'], ['X-RateLimit-Reset', '1798081433'],
  ['Content-Length', '261'], ['X-GitHub-Request-Id', `D4BB:D7FE7:${hex(i, 7).toUpperCase()}:${hex(i + 2, 7).toUpperCase()}:${hex(i + 4, 8).toUpperCase()}`]];

const headerFrames = b => { const out = []; while (b.length >= 9) { const n = b.readUIntBE(0, 3); if (b.length < 9 + n) break; if (b[3] === 1) out.push(n); b = b.subarray(9 + n); } return out; };
const low = l => Object.fromEntries(l.map(([n, v]) => [n === 'Host' ? ':authority' : n.toLowerCase(), v]));

// One connection through a small relay that keeps every byte. Returns the sizes of the header blocks in both directions.
async function measure(calls, path, ask, answer) {
  const server = http2.createServer(); let at = 0;
  server.on('stream', s => { s.respond({ ':status': 200, ...low(answer(++at)) }, { sendDate: false }); s.end('x'.repeat(261)); });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const up = [], down = [];
  const relay = net.createServer(c => { const s = net.connect(server.address().port, '127.0.0.1');
    c.on('data', d => { up.push(d); s.write(d); }).on('error', () => 0); s.on('data', d => { down.push(d); c.write(d); }).on('error', () => 0); });
  await new Promise(r => relay.listen(0, '127.0.0.1', r));
  const client = http2.connect(`http://127.0.0.1:${relay.address().port}`);
  for (let i = 1; i <= calls; i++) await new Promise((r, no) => client.request({ ':path': path(i), ...low(ask(i)) }).on('end', r).on('error', no).resume());
  client.destroy();
  return [headerFrames(Buffer.concat(up).subarray(24)), headerFrames(Buffer.concat(down))];
}
const total = l => l.reduce((a, b) => a + b, 0);

if (process.argv[2] === 'order') {
  const own = i => pairs(fields(i)), plain = size(own(1)), day = x => `${(x * 4000 * 86400 / 1e9).toFixed(1)} GB a day`;
  for (const who of ['client', 'CDN', 'gateway']) console.log(who.padEnd(9), String(size(pairs(fields(1).filter(f => f[0] === who)))).padStart(4), 'B');
  console.log('14 fields', plain, 'B, of which Authorization', size([own(1)[4]]), 'B');
  const same = () => '/v1/orders/ord_7Q2M9KX4', [hp] = await measure(4, same, i => own(i).filter(f => i < 4 || f[0] !== 'Authorization'), () => []);
  console.log(`HPACK, request 1, 2, 3: ${hp.slice(0, 3).join(', ')} B, 4 without Authorization: ${hp[3]} B`);
  console.log(`plain ${day(plain)}, HPACK ${day(hp[2])}`);
} else {
  const n = 60, first = i => size(asks(i)) + `GET ${paths(i)} HTTP/1.1\r\n\r\n`.length, back = i => size(answers(i)) + 'HTTP/1.1 200 OK\r\n\r\n'.length;
  const all = f => total(Array.from({ length: n }, (_, i) => f(i + 1)));
  const [up, down] = await measure(n, paths, asks, answers), kb = x => String(x).padStart(7);
  console.log(`one call: ${asks(1).length} fields up, ${answers(1).length} fields down, content 261 B`);
  console.log('                 up B  down B   content B');
  console.log(`plain, 60 calls ${kb(all(first))} ${kb(all(back))} ${kb(n * 261)}`);
  console.log(`HPACK, 60 calls ${kb(total(up))} ${kb(total(down))} ${kb(n * 261)}`);
  for (const i of [1, 2, 3, 60]) console.log(`call ${String(i).padStart(2)}: plain ${first(i)} up, ${back(i)} down; HPACK ${up[i - 1]} up, ${down[i - 1]} down`);
  const part = (h, b) => `${(100 * h / (h + b)).toFixed(1)} %`;
  for (const b of [261, 5107, 100000]) console.log(`content ${String(b).padStart(6)} B: header lines are ${part(first(60) + back(60), b)} plain, ${part(up[59] + down[59], b)} with HPACK`);
}
process.exit();
