# What one question costs: as a function, as JSON, over a socket, and as a whole HTTP call. Run: python3 call_cost.py
# Needs a C compiler (cc). Client and server are two processes on one computer, so there's no cable in these numbers.
import glob, http.client, json, os, platform, socket, statistics, subprocess, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ask, reply = {"item": 31007, "quantity": 1}, {"reserved": True}

class Door(BaseHTTPRequestHandler):
    protocol_version, disable_nagle_algorithm, wbufsize = "HTTP/1.1", True, -1
    def do_POST(self):
        json.loads(self.rfile.read(int(self.headers["Content-Length"]))); data = json.dumps(reply).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def log_message(self, *_): pass

def echo(listener):
    door, _ = listener.accept(); door.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    while door.recv(4096): door.sendall(b"x" * 90)

if sys.argv[1:] == ["serve"]:
    web, listener = ThreadingHTTPServer(("127.0.0.1", 0), Door), socket.create_server(("127.0.0.1", 0))
    threading.Thread(target=echo, args=(listener,), daemon=True).start()
    print(web.server_port, listener.getsockname()[1], flush=True); web.serve_forever()

def middle(work, n):
    times = []
    for _ in range(n): a = time.perf_counter_ns(); work(); times.append(time.perf_counter_ns() - a)
    times.sort(); return times[n // 2] / 1000, times[n * 99 // 100] / 1000

here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as folder:
    build = lambda *more: subprocess.run(["cc", "-O2", *more, os.path.join(here, "call.c"), "-o", folder + "/call"], capture_output=True).returncode == 0
    older = sorted(glob.glob("/Library/Developer/CommandLineTools/SDKs/MacOSX2[0-9]*.sdk"))      # if the newest system files don't fit the compiler
    assert build() or any(build("-isysroot", sdk) for sdk in older), "no C compiler that works"
    call_ns = float(subprocess.run([folder + "/call"], capture_output=True, text=True).stdout)
server = subprocess.Popen([sys.executable, __file__, "serve"], stdout=subprocess.PIPE, text=True)
web, raw = map(int, server.stdout.readline().split())
line = http.client.HTTPConnection("127.0.0.1", web); plain = socket.create_connection(("127.0.0.1", raw)); plain.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

def kept(connection=line):
    connection.request("POST", "/reserve", json.dumps(ask)); json.loads(connection.getresponse().read())
def fresh(): one = http.client.HTTPConnection("127.0.0.1", web); kept(one); one.close()
def loop(): plain.sendall(b"x" * 220); plain.recv(4096)
def four(): json.loads(json.dumps(ask)); json.loads(json.dumps(reply))

print(f"{platform.machine()}, {platform.system()}, CPython {platform.python_version()}")
print(f"function call in C                      {call_ns:8.2f} ns")
for name, work, n in (("JSON, written and read, both ways", four, 20000), ("bytes to another process and back", loop, 8000),
                      ("HTTP call on a line that stays open", kept, 5000), ("HTTP call with a new line each time", fresh, 1500)):
    work(); p50, p99 = middle(work, n); print(f"{name:38}  {p50:8.1f} us   p99 {p99:7.1f} us   {p50 * 1000 / call_ns:9,.0f} function calls")
server.kill(); server.wait()
