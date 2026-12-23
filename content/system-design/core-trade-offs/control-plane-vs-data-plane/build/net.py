"""The plumbing for steps 2 to 5: programs that call each other. Nothing in here knows about tables."""
import atexit, http.client, json, os, signal, subprocess, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def call(port, method, path, body=None, wait=2.0):
    """One HTTP request to a program on this computer. Status 0 means: no answer."""
    try:
        c = http.client.HTTPConnection("127.0.0.1", port, timeout=wait)
        c.request(method, path, json.dumps(body) if method == "PUT" else None)
        r = c.getresponse()
        return r.status, r.read().decode()
    except (OSError, http.client.HTTPException):         # refused, too slow, or broken off in the middle
        return 0, "no answer"


def serve(answer):
    """Answer requests on a free port, and print the port so that the parent can read it."""
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            size = int(self.headers.get("Content-Length") or 0)
            try:
                status, text = answer(self.command, self.path, self.rfile.read(size))
            except Exception as e:                       # a bug in the program, not in the request
                status, text = 500, type(e).__name__
            self.send_response(status)
            self.send_header("Content-Length", str(len(text.encode())))
            self.end_headers()
            self.wfile.write(text.encode())
        do_PUT = do_GET
        def log_message(self, *args): pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    print(server.server_port, flush=True)
    threading.Thread(target=end_with_parent, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:                            # Ctrl+C reaches the children too
        os._exit(0)


def end_with_parent():
    """The parent holds the other end of this line. When it's gone, however it ended, the line closes."""
    os.read(0, 1)
    os._exit(0)


def start(*args):
    """Start this file again as another program and read its port."""
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))    # so that atexit runs then as well
    p = subprocess.Popen([sys.executable, sys.argv[0], *map(str, args)],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    atexit.register(p.kill)                              # also after an error or Ctrl+C
    p.port = int(p.stdout.readline())
    return p


def until(port, version):
    """Wait for a state, not for a time."""
    end = time.time() + 20
    while call(port, "GET", "/version")[1] != str(version):
        assert time.time() < end, "the proxy never got there"
        time.sleep(0.01)


def show(what, result):
    print(f"{what:<34}{result[0] or '---'}  {result[1]}")
