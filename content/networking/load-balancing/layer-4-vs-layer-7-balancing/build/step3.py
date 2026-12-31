# Step 3: Lucinda. She ends the connection, reads every request, chooses a guide, and asks another one if he has gone.
# Run: python3 step3.py one (or: gone, storm)
import sys, threading
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOURS = {"/dungeon": ("Tarik", "Milena"), "/kitchen": ("Fabrice", "Jorun")}     # path -> guides
GONE = OSError, HTTPException                           # refused, too slow, or broken off in the middle of an answer
START, MOST, PRICE = 15, 50, 5                          # the purse for retries: each request puts in 1, a retry takes 5

class Quiet(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"                       # keeps a connection open for the next request
    def log_message(self, *_): pass
    def answer(self, code, text):
        body = text.encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

def serve(handler):
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

def guide(name):
    class Guide(Quiet):
        def do_GET(self):
            self.answer(200, f"{name} shows {self.path} to {self.headers.get('X-Forwarded-For', 'nobody')}")
    return serve(Guide)

class Desk:                                             # layer 7
    def __init__(self, guides):
        self.port = {name: server.server_address[1] for name, server in guides.items()}
        self.busy, self.asked = dict.fromkeys(guides, 0), dict.fromkeys(guides, 0)
        self.idle = {name: [] for name in guides}       # open connections that wait for the next request
        self.requests = self.retries = self.opened = 0; self.purse = START
        self.lock = threading.Lock()

    def ask(self, name, path, child):
        with self.lock:
            line = self.idle[name].pop() if self.idle[name] else None
            self.busy[name] += 1; self.asked[name] += 1
        new = line is None
        line = line or HTTPConnection("127.0.0.1", self.port[name], timeout=5)
        try:
            line.request("GET", path, headers={"X-Forwarded-For": child})       # a new request, on the desk's own line
            reply = line.getresponse(); answer = reply.status, reply.read().decode()
            with self.lock: self.idle[name].append(line); self.opened += new
            return answer
        except GONE:
            line.close()
            raise
        finally:
            with self.lock: self.busy[name] -= 1

    def handle(self, path, child):
        names = TOURS.get(path)
        if names is None:
            return 404, "no such tour"
        with self.lock: self.requests += 1; self.purse = min(MOST, self.purse + 1)
        left = list(names)
        while left:
            with self.lock:                             # who has the fewest children? If equal: who was asked least often?
                name = min(left, key=lambda n: (self.busy[n], self.asked[n]))
            try:
                return self.ask(name, path, child)
            except GONE:
                left.remove(name)
                with self.lock:
                    if not left or self.purse < PRICE:
                        break
                    self.retries += 1; self.purse -= PRICE   # GET may be repeated. A purchase may not
        return 502, "no guide"

def front(desk):
    class Front(Quiet):
        timeout = 30                                    # whoever connects and says nothing is let go
        def do_GET(self):
            body = "Content-Length" in self.headers or "Transfer-Encoding" in self.headers
            if body or len(self.headers.get_all("Host", [])) != 1:
                self.close_connection = True            # a body that nobody reads would pass for the next request
                return self.answer(400, "one Host and no body, please")
            self.answer(*desk.handle(self.path, self.client_address[0]))
    return serve(Front)

def main(way, children=20):
    guides = {name: guide(name) for pair in TOURS.values() for name in pair}
    gone = {"one": (), "gone": ("Tarik",), "storm": ("Tarik", "Milena")}[way]
    for name in gone:
        guides[name].shutdown(); guides[name].server_close()
    desk = Desk(guides)
    bus = HTTPConnection("127.0.0.1", front(desk).server_address[1], timeout=5)  # one connection for all children
    codes = []
    for i in range(children):
        bus.request("GET", "/dungeon" if way != "one" or i % 2 else "/kitchen", headers={"X-Forwarded-For": "the king"})
        answer = bus.getresponse(); text = answer.read().decode(); codes.append(answer.status)
        if i < 4: print(answer.status, text)
    print(f"1 connection from outside, {desk.requests} requests, {sum(desk.asked.values())} tries, {desk.retries} retries, "
          f"{desk.opened} connections to guides, {codes.count(200)} good answers")
    return desk, codes

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("one", "gone", "storm"):
        sys.exit("Say what happens: one, gone, storm")
    desk, codes = main(sys.argv[1])
    assert codes.count(200) == {"one": 20, "gone": 13, "storm": 0}[sys.argv[1]] and PRICE * desk.retries <= START + 20
