# The longest address that two servers accept, found by halving. Needs Node.js. Run: python3 limits.py
import atexit, http.client, http.server, platform, shutil, subprocess, threading
NODE = shutil.which("node") or "/opt/homebrew/bin/node"
class Look(http.server.BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.send_header("Content-Length", "0"); self.end_headers()
    def log_message(self, *a): pass
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Look); threading.Thread(target=server.serve_forever, daemon=True).start()
node = subprocess.Popen([NODE, "-e", "const s=require('http').createServer((q,a)=>a.end());"
    "s.listen(0,'127.0.0.1',()=>console.log(s.address().port));process.stdin.on('end',()=>process.exit()).resume()"],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); atexit.register(node.kill)
def status(port, size):                               # size = bytes of the target, "/lots?q=aaa..."
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        line.request("GET", "/lots?q=" + "a" * (size - 8)); return line.getresponse().status
    except (ConnectionError, http.client.HTTPException) as e: return type(e).__name__
    finally: line.close()
version = subprocess.run([NODE, "--version"], capture_output=True, text=True).stdout.strip()
for name, port in ((f"Python {platform.python_version()} http.server", server.server_port), ("Node.js " + version, int(node.stdout.readline()))):
    good, bad = 100, 200_000
    while bad - good > 1:
        half = (good + bad) // 2
        if status(port, half) == 200: good = half
        else: bad = half
    print(f"{name:<26} accepts {good:>6,} bytes, one more gives {status(port, bad)}")
