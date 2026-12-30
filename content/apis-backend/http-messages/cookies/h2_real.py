# The same question to a real HTTP/2 sender: Node's library nghttp2. Run: python3 h2_real.py   (needs Node)
# 60 requests over one connection, 20 cookies of fixed letters that look random, bytes counted at the client's socket.
import os
import shutil
import subprocess

JS = r"""
const http2 = require('node:http2'), net = require('node:net'), crypto = require('node:crypto');
const make = (settings) => http2.createServer({ settings }, (q, r) => r.end());
const measure = (server, pair, options = {}) => new Promise((done) => {
  const socket = net.connect(server.address().port, '127.0.0.1');
  const c = http2.connect('http://dash.orchard.example', { ...options, createConnection: () => socket });
  const cookies = Array.from({ length: pair ? 20 : 0 }, (_, i) =>
    'c' + String(i).padStart(2, '0') + '=' + crypto.createHash('shake256', { outputLength: 400 }).update(pair + ' ' + i).digest('hex').slice(0, pair - 4));
  const fields = { 'user-agent': 'u'.repeat(117), accept: 'a'.repeat(70), 'accept-encoding': 'gzip, deflate, br, zstd',
    'accept-language': 'en-US,en;q=0.9', referer: 'https://dash.orchard.example/', 'sec-fetch-site': 'same-origin',
    'sec-fetch-mode': 'no-cors', 'sec-ch-ua': 'b'.repeat(65), 'sec-ch-ua-platform': '"macOS"' };
  const flat = Object.entries(fields).concat(cookies.map((k) => ['cookie', k])).flat();
  c.once('remoteSettings', async () => {
    const before = socket.bytesWritten;
    for (let i = 0; i < 60; i++) await new Promise((next) => {
      const s = c.request([':method', 'GET', ':path', '/' + (100 + i), ':scheme', 'http', ':authority', 'dash.orchard.example', ...flat]);
      s.resume(); s.on('close', next); s.end(); });
    const bytes = socket.bytesWritten - before; c.close(); done(bytes); });
});
const server = make({}), large = make({ headerTableSize: 65536 });
server.listen(0, '127.0.0.1', () => large.listen(0, '127.0.0.1', async () => {
  const none = await measure(server, 0);
  for (const pair of [60, 100, 120, 140, 200, 400])
    console.log(`${pair} B each: ${((await measure(server, pair)) - none).toLocaleString('en-US')} B more than without cookies`);
  console.log('140 B each, and the server allows a table of 65,536 B:');
  for (const [what, options] of [['the sender keeps its own limit', {}], ['the sender uses 65,536 B too', { maxDeflateDynamicTableSize: 65536 }]])
    console.log(`  ${what}: ${((await measure(large, 140, options)) - (await measure(large, 0, options))).toLocaleString('en-US')} B more`);
  console.log('Node ' + process.versions.node + ', nghttp2 ' + process.versions.nghttp2); server.close(); large.close(); }));
"""
NODE = shutil.which("node", path=os.environ["PATH"] + ":/opt/homebrew/bin:/usr/local/bin")
print(subprocess.run([NODE, "-e", JS], capture_output=True, text=True, timeout=30, check=True).stdout, end="")
