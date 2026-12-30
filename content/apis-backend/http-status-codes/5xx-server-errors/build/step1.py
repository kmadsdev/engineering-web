# Step 1: a client, a gateway, a service and a store, on six different days. Run: python3 step1.py
import json, socket, threading, time
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SECOND = 0.02                                              # one second at the depot takes 20 ms here
IDS = ["ord_7Q2M9KX4", "ord_8R3N4LY5", "ord_9S4P5MZ6", "ord_2T5Q6NA7"]

class Store:                                               # Ole: finds the thing, then writes the order into his book
    def __init__(self, takes=0): self.takes, self.book = takes, []
    def write(self, slip):
        time.sleep(self.takes * SECOND)
        self.book.append((IDS[len(self.book)], slip))
        return self.book[-1][0]

class Service(BaseHTTPRequestHandler):                     # Sunniva: takes the call and asks Ole
    server_version, sys_version, protocol_version = "service", "", "HTTP/1.1"
    def read(self):                                        # the body, or nothing if its length is missing or wrong
        n = self.headers.get("Content-Length", ""); n = int(n) if n.isdecimal() and len(n) < 5 else -1
        body = self.rfile.read(n) if n >= 0 else b""
        if len(body) == n: return body
        self.close_connection = True                       # what follows on this line can't be trusted
    def do_POST(self):
        try: slip, day = json.loads(self.read())["reference"], self.server.day
        except (TypeError, ValueError, KeyError, RecursionError): slip = None
        if not slip or not isinstance(slip, str): return self.say(400, {"why": "no slip number"})   # the caller's mistake
        try:
            if day == "full": return self.say(503, {"why": "no free place"}, {"Retry-After": "7200"})
            if day == "coffee": {}["list of today"]        # a bug: KeyError
            order = self.server.store.write(slip)
            if day == "hangs up": self.close_connection = True; return self.wfile.write(b"HTTP/1.1 20")
            self.say(201, {"id": order})
        except KeyError: self.say(500, {"why": "a mistake of ours"})
    def say(self, status, body, headers={}):
        text = json.dumps(body).encode(); self.send_response(status)
        for name, value in {"Content-Length": len(text), **headers}.items(): self.send_header(name, str(value))
        self.end_headers()
        try: self.wfile.write(text)
        except OSError: pass                               # the caller has gone
    def log_message(self, *a): pass

class Gateway(Service):                                    # Mr. Pham: passes on what he hears, or says what he noticed
    server_version, patience = "gateway", 30
    def do_POST(self):
        body = self.read()
        self.say(400, {"why": "no proper question"}) if body is None else self.forward("POST", body)
    def forward(self, method, body=None):
        line = HTTPConnection("127.0.0.1", self.server.back, timeout=self.patience * SECOND)
        try:
            line.request(method, self.path, body); r = line.getresponse(); text = r.read()
            self.send_response_only(r.status)
            for name, value in r.getheaders():             # the length is counted again, the line is our own
                if name.lower() not in ("content-length", "transfer-encoding", "connection"): self.send_header(name, value)
            self.send_header("Content-Length", str(len(text))); self.end_headers(); self.wfile.write(text)
        except socket.timeout: self.say(504, {"why": "no answer in time"})
        except (OSError, HTTPException): self.say(502, {"why": "no proper answer"})
        finally: line.close()

class Server(ThreadingHTTPServer):
    daemon_threads, request_queue_size = True, 128
    def handle_error(self, *a): pass                       # a cut connection is no news here

def start(kind, **about):                                  # port 0: the system picks a free one
    server = Server(("127.0.0.1", 0), kind); server.__dict__.update(about)
    threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    return server, server.server_address[1]

def ask(port, method="POST", path="/v1/orders", slip="slip-12", patience=60):   # Lotte
    line = HTTPConnection("127.0.0.1", port, timeout=patience * SECOND)
    try:
        line.request(method, path, json.dumps({"reference": slip}) if method == "POST" else None)
        r = line.getresponse(); return r.status, r.getheader("Server").strip(), json.loads(r.read())
    except socket.timeout: return None, "nobody", {}
    finally: line.close()

def depot(day="fine", takes=0, service=Service, gateway=Gateway, store=Store):
    s = store(takes); server, back = start(service, store=s, day=day)
    if day == "away": server.shutdown(); server.server_close()                  # nobody listens on this port any more
    return s, start(gateway, back=back)[1]

if __name__ == "__main__":
    print("day at the depot   Lotte gets   written by   orders in Ole's book: now, later")
    seen = {}
    for day, takes in (("fine", 0), ("coffee", 0), ("full", 0), ("away", 0), ("hangs up", 0), ("slow", 42)):
        store, port = depot(day, takes)
        status, author, body = ask(port); now = len(store.book)
        if takes: time.sleep((takes - 20) * SECOND)         # Ole goes on working
        seen[day] = status, author, now, len(store.book)
        print(f"{day:18} {status}          {author:12} {now}, {len(store.book)}")
    assert seen["away"][:2] == seen["hangs up"][:2] and seen["away"][3] != seen["hangs up"][3]   # one number, two truths
