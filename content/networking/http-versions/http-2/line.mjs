// What Node's own HTTP/2 (nghttp2) does. Run: node line.mjs bytes, node line.mjs window, node line.mjs flood, node line.mjs small
import http from 'node:http';
import http2 from 'node:http2';
import net from 'node:net';

const listen = (server) => new Promise((ok) => server.listen(0, '127.0.0.1', () => ok(server.address().port)));
const wait = (ms) => new Promise((ok) => setTimeout(ok, ms));
const NAMES = ['DATA', 'HEADERS', 'PRIORITY', 'RST_STREAM', 'SETTINGS', 'PUSH_PROMISE', 'PING', 'GOAWAY', 'WINDOW_UPDATE', 'CONTINUATION'];
const FILE = Buffer.alloc(29250, 'x'), FILES = 40, LARGE = Buffer.alloc(8_000_000, 'c');

function frame(type, flags, stream, payload = Buffer.alloc(0)) {
  const head = Buffer.alloc(9);
  head.writeUIntBE(payload.length, 0, 3);
  head[3] = type; head[4] = flags; head.writeUInt32BE(stream, 5);
  return Buffer.concat([head, payload]);
}

// A line that keeps every byte for 100 ms in each direction. It has no loss and no slow start.
function tube(port, ms, room = []) {
  return net.createServer((a) => {
    const b = net.connect(port, '127.0.0.1');
    let up = Buffer.alloc(0), at = 24;                   // reads along: how much room for the whole line does the client announce?
    a.on('data', (d) => {
      up = Buffer.concat([up, d]);
      for (; up.length >= at + 9 && up.length >= at + 9 + up.readUIntBE(at, 3); at += 9 + up.readUIntBE(at, 3)) {
        if (up[at + 3] === 8 && up.readUInt32BE(at + 5) === 0) room.push(up.readUInt32BE(at + 9));
      }
    });
    for (const [from, to] of [[a, b], [b, a]]) {
      from.on('data', (d) => setTimeout(() => to.destroyed || to.write(d), ms)).on('close', () => setTimeout(() => to.destroy(), ms)).on('error', () => {});
    }
  });
}

const get = (session, path, headers = {}) => new Promise((ok, no) => {
  const r = session.request({ ':path': path, ...headers });
  let size = 0;
  r.on('data', (d) => { size += d.length; }).on('end', () => ok(size)).on('error', no).end();
});

const modes = {
  async bytes() {                                        // what Node itself writes for Ana's two requests
    let done;
    const over = new Promise((ok) => { done = ok; });
    const server = net.createServer((s) => {
      let all = Buffer.alloc(0);
      s.on('error', () => {});
      s.on('data', (d) => {
        all = Buffer.concat([all, d]);
        let at = 24;
        while (all.length >= at + 9 && all.length >= at + 9 + all.readUIntBE(at, 3)) at += 9 + all.readUIntBE(at, 3);
        if (at !== all.length || at < 60 || s.done) return;
        s.done = true;
        for (at = 24; at < all.length;) {
          const size = all.readUIntBE(at, 3);
          console.log(`${NAMES[all[at + 3]]}, flags ${all[at + 4]}, stream ${all.readUInt32BE(at + 5)}, ${size} bytes: ${all.subarray(at + 9, at + 9 + size).toString('hex').replace(/../g, '$& ')}`);
          at += 9 + size;
        }
        s.destroy(); server.close(); done();
      });
    });
    const session = http2.connect(`http://127.0.0.1:${await listen(server)}`);
    session.on('error', () => {});
    for (const n of [42, 43]) {
      const r = session.request({ ':method': 'GET', ':scheme': 'https', ':authority': 'www.photos.example', ':path': `/photos/${n}`, 'user-agent': 'archive/2', cookie: 'user=ana' });
      r.on('error', () => {}); r.end();
    }
    await over;
  },

  async window() {                                       // 40 files over 200 ms there and back, with other windows for the whole line
    const server = http2.createServer({ settings: { initialWindowSize: 65535 } }, (q, r) => r.end(FILE));
    const room = [], line = tube(await listen(server), 100, room), port = await listen(line);
    console.log('window of the line    40 files in    bytes a second    by the formula');
    for (const size of [65535, 131072, 262144, 524288, 1048576, 15 << 20]) {
      const session = http2.connect(`http://127.0.0.1:${port}`);
      await new Promise((ok) => session.on('remoteSettings', ok));
      if (size > 65535) session.setLocalWindowSize(size);
      await get(session, '/warm');
      await wait(250);
      const t0 = performance.now();
      const sizes = await Promise.all(Array.from({ length: FILES }, (_, i) => get(session, `/${i}`)));
      const s = (performance.now() - t0) / 1000, total = sizes.reduce((a, b) => a + b);
      console.log(`${size.toLocaleString('en').padStart(18)} ${s.toFixed(2).padStart(12)} s ${Math.round(total / s).toLocaleString('en').padStart(17)} ${Math.round(size / 0.2).toLocaleString('en').padStart(17)}`);
      session.close();
      if (size === 65535) console.log(`   room announced, trip by trip: ${room.slice(1, 9).join(' ')} ...`);
    }
    line.close(); server.close();
  },

  async flood() {                                        // 5,000 orders, each taken back at once, over a bare socket
    const block = Buffer.from('828641096c6f63616c686f737484', 'hex');   // GET, http, :authority localhost, path /
    for (const [name, options] of [['limit of resets switched off', { streamResetBurst: 1e9, streamResetRate: 1e9 }], ['as delivered', {}]]) {
      let started = 0, now = 0, most = 0, bye = 'none';
      const server = http2.createServer({ settings: { maxConcurrentStreams: 100 }, ...options }, (q, r) => {
        started++; now++; most = Math.max(most, now);
        setTimeout(() => { now--; if (!r.stream.destroyed) r.end('a wolf'); }, 1000);           // looks on, even if nobody wants it
      });
      server.on('sessionError', () => {});
      const s = net.connect(await listen(server), '127.0.0.1');
      s.on('error', () => {});
      const parts = [Buffer.from('PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n'), frame(4, 0, 0)];
      for (let n = 1; n < 10000; n += 2) parts.push(frame(1, 5, n, block), frame(3, 0, n, Buffer.from([0, 0, 0, 8])));
      s.on('data', (d) => { for (let at = 0; at + 9 <= d.length; at += 9 + d.readUIntBE(at, 3)) if (d[at + 3] === 7) bye = `GOAWAY with code ${d.readUInt32BE(at + 13)}`; });
      s.write(Buffer.concat(parts));
      await wait(800);
      console.log(`${name}: ${started} orders reached the program, ${most} at work at once, end: ${bye}`);
      s.destroy(); server.close(); await wait(400);
    }
  },

  async small() {                                        // one large answer, and 40 small ones asked for behind it on the same connection
    const handler = (q, r) => r.end(q.url === '/catalog' ? LARGE : 'a cat');
    const one = http.createServer(handler), two = http2.createServer(handler);
    const p1 = await listen(one), p2 = await listen(two);
    const rows = { 'HTTP/1.1, one connection': [], 'HTTP/2, one connection': [] };
    for (let run = 0; run < 7; run++) {
      const agent = new http.Agent({ keepAlive: true, maxSockets: 1 });
      const old = (path) => new Promise((ok) => http.get({ port: p1, host: '127.0.0.1', path, agent }, (r) => r.on('data', () => {}).on('end', ok)));
      const session = http2.connect(`http://127.0.0.1:${p2}`, { settings: { initialWindowSize: 1 << 20 } });
      await new Promise((ok) => session.on('remoteSettings', ok));
      session.setLocalWindowSize(2 << 20);
      for (const [name, ask] of [['HTTP/1.1, one connection', old], ['HTTP/2, one connection', (p) => get(session, p)]]) {
        await ask('/warm');
        const t0 = performance.now(), took = [];
        const large = ask('/catalog').then(() => performance.now() - t0);
        await Promise.all(Array.from({ length: 40 }, () => ask('/photos/42').then(() => took.push(performance.now() - t0))));
        rows[name].push([took.sort((a, b) => a - b)[20], await large]);
      }
      agent.destroy(); session.close();
    }
    for (const [name, runs] of Object.entries(rows)) {
      const middle = (i) => runs.map((r) => r[i]).sort((a, b) => a - b), a = middle(0), b = middle(1);
      console.log(`${name}: small answer after ${a[3].toFixed(1)} ms (${a[0].toFixed(1)} to ${a[6].toFixed(1)}), catalog after ${b[3].toFixed(1)} ms (${b[0].toFixed(1)} to ${b[6].toFixed(1)})`);
    }
    one.close(); two.close();
  },
};
await modes[process.argv[2] ?? 'bytes']();
process.exit(0);
