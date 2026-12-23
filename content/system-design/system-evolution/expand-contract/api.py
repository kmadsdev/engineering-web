"""One answer that holds both forms and says until when, and a list of who still asks for the old one: python3 api.py"""
import collections, json, threading, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
last_use = collections.Counter()

class Api(BaseHTTPRequestHandler):
    def do_GET(self):
        body = {"id": 88213, "first_name": "Ana", "last_name": "Maria Silva"}
        old = self.path.startswith("/v1/")
        if old:
            body["name"] = "Ana Maria Silva"                    # the old form, made from the new columns
            last_use[self.headers["X-Caller"]] += 1
        data = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        if old:
            self.send_header("Deprecation", "@1782864000")
            self.send_header("Sunset", "Thu, 31 Dec 2026 23:59:59 GMT")
            self.send_header("Link", '</docs/names>; rel="deprecation"; type="text/html"')
        self.end_headers()
        self.wfile.write(data)
    def log_message(self, *_): pass

server = HTTPServer(("127.0.0.1", 0), Api)
threading.Thread(target=server.serve_forever, daemon=True).start()
def ask(path, caller, show=False):
    r = urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{server.server_port}{path}", headers={"X-Caller": caller}))
    if show:
        print(f"GET {path} HTTP/1.1\nX-Caller: {caller}\n\nHTTP/1.1 {r.status} {r.reason}")
        print("\n".join(f"{k}: {v}" for k, v in r.headers.items() if k not in ("Server", "Date")) + "\n\n" + r.read().decode())
ask("/v1/customers/88213", "monthly-letters", show=True)
for _ in range(3): ask("/v2/customers/88213", "web")
print("\ncallers of the old form:", dict(last_use))
server.shutdown()
