# Two ways to send a GET with a body from the same Node.js. Needs Node.js. Run: python3 clients.py
import shutil, subprocess
NODE = shutil.which("node") or "/opt/homebrew/bin/node"
SCRIPT = """
const http = require('http');
const house = http.createServer((q, a) => { let n = 0; q.on('data', d => n += d.length).on('end', () => a.end(`${q.method} ${q.url}, body of ${n} bytes`)); });
house.listen(0, '127.0.0.1', async () => {
  const url = `http://127.0.0.1:${house.address().port}/lots/212`;
  try { await fetch(url, { method: 'GET', body: 'large' }); } catch (e) { console.log('fetch refuses:', e.message); }
  http.request(url, { method: 'GET', headers: { 'Content-Length': 5 } }, a =>
    a.on('data', d => { console.log('http.request sends, and the server gets:', `${d}`); process.exit(); })).end('large');
});"""
print(subprocess.run([NODE, "-e", SCRIPT], capture_output=True, text=True, timeout=20).stdout, end="")
