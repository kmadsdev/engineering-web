# Step 4: the grill. One cook owns the state, in memory, and hands it over at work.
# Run: python3 step4.py stop   or   python3 step4.py overlap
import json, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step1 import ask, go_home, hire

STEAKS, PART = 400_000, 2_000

class Cook:
    def __init__(self):
        self.steaks, self.changes, self.open = [0] * STEAKS, [], True
        self.lock = threading.Lock()
    def turn(self, steak, value):               # one change, numbered by its place in the list
        with self.lock:
            if not self.open: return "moved"
            self.steaks[steak] = value
            self.changes.append([steak, value])
            return len(self.changes)
    def close(self):                            # from here on this cook changes nothing any more
        with self.lock: self.open = False
        return len(self.changes)

def take_over(cook, old, mode):                 # the new cook learns what the old one knows
    if mode == "stop": ask(old, "GET", "/close")
    seen, closed = ask(old, "GET", "/count")[0], mode == "stop"
    for start in range(0, STEAKS, PART):        # the big copy, in parts, while the old cook works on
        cook.steaks[start:start + PART] = ask(old, "GET", f"/part/{start}")[0]
    while True:                                 # what has changed since, again and again
        news = ask(old, "GET", f"/since/{seen}")[0]
        for steak, value in news: cook.steaks[steak] = value
        seen += len(news)
        if closed: break                        # this was the rest: nothing can follow
        if len(news) < 20: closed = ask(old, "GET", "/close") is not None

def serve(cook):
    class Grill(BaseHTTPRequestHandler):
        def do_GET(self):
            what, *numbers = self.path[1:].split("/")
            n = [int(x) for x in numbers]
            answer = (cook.turn(*n) if what == "turn" else cook.close() if what == "close" else
                      cook.steaks[n[0]:n[0] + PART] if what == "part" else
                      cook.changes[n[0]:] if what == "since" else len(cook.changes))
            self.send_response(200); self.end_headers()
            self.wfile.write(json.dumps(answer).encode())
        def log_message(self, *args): pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Grill)
    print(server.server_port, flush=True)
    server.serve_forever()

class At:                                       # an address, like the one a balancer keeps
    def __init__(self, port): self.port = port

if __name__ == "__main__":
    if sys.argv[1:2] == ["serve"]:
        cook = Cook()
        if len(sys.argv) > 2: take_over(cook, At(int(sys.argv[3])), sys.argv[2])
        serve(cook)
    ivo = hire(__file__)
    grill, yes, longest, done = At(ivo.port), {}, 0, False
    def guests():                               # a change every 2 ms or so, and a note of each "yes"
        global longest
        n, last = 0, time.perf_counter()
        while not done:
            n += 1
            while ask(grill, "GET", f"/turn/{n * 7919 % STEAKS}/{n}")[0] == "moved": time.sleep(0.001)
            now = time.perf_counter()
            longest, last = max(longest, now - last), now
            yes[n * 7919 % STEAKS] = n
            time.sleep(0.001)
    work = threading.Thread(target=guests); work.start()
    time.sleep(0.3)
    before, start = len(yes), time.perf_counter()
    dora = hire(__file__, sys.argv[1], str(ivo.port))
    grill.port = dora.port                      # the switch
    took = time.perf_counter() - start
    during = len(yes) - before
    time.sleep(0.3); done = True; work.join()
    now = [x for start in range(0, STEAKS, PART) for x in ask(dora, "GET", f"/part/{start}")[0]]
    lost = sum(now[steak] != n for steak, n in yes.items())
    print(f"{sys.argv[1]:7}  handover {took * 1000:4.0f} ms  changes meanwhile {during:4}  "
          f"longest wait of a guest {longest * 1000:4.0f} ms  lost {lost}")
    go_home(ivo); go_home(dora)
