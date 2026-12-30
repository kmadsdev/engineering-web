# Step 4: one store for eight gateways, over a real socket. Run: python3 step4.py        (TAKE, one command)
#                                                            or: python3 step4.py split  (GET, then SET)
import socket, socketserver, sys, threading, time

class Store(socketserver.ThreadingTCPServer):
    daemon_threads, allow_reuse_address = True, True

    def __init__(self, rate, size, clock=time.monotonic):
        self.rate, self.size, self.clock = rate, size, clock
        self.notes, self.trips, self.one_at_a_time = {}, 0, threading.Lock()
        super().__init__(("127.0.0.1", 0), Handler)                    # port 0: any free one
        threading.Thread(target=self.serve_forever, daemon=True).start()

    def command(self, words):
        now = self.clock()                                             # the store's own clock
        tokens, last = self.notes.get(words[1], (self.size, now))
        tokens = min(self.size, tokens + (now - last) * self.rate)
        if words[0] == "GET":
            return f"{tokens}"
        if words[0] == "SET":
            self.notes[words[1]] = (float(words[2]), now)
            return "OK"
        n = int(words[2])                                              # TAKE key n
        ok = tokens >= n
        self.notes[words[1]] = (tokens - n if ok else tokens, now)
        return f"{int(ok)} {0 if ok else (n - tokens) / self.rate}"    # and how long to wait

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        for line in self.rfile:
            with self.server.one_at_a_time:                            # like Redis: one command, whole
                self.server.trips += 1
                answer = self.server.command(line.decode().split())
            self.wfile.write((answer + "\n").encode())

class Gateway:
    def __init__(self, store, pause=lambda: None):
        self.line = socket.create_connection(store.server_address, timeout=10).makefile("rw")
        self.pause = pause

    def ask(self, *words):
        print(*words, file=self.line, flush=True)
        return self.line.readline().split()

    def take(self, key, n=1):
        return self.ask("TAKE", key, n)[0] == "1"

    def take_split(self, key, n=1):
        tokens = float(self.ask("GET", key)[0])
        self.pause()                                                   # another gateway is as fast
        if tokens < n:
            return False
        self.ask("SET", key, tokens - n)
        return True

def at_once(jobs):
    """Runs all jobs at the same time and adds up what they return."""
    results = []
    threads = [threading.Thread(target=lambda j=j: results.append(j()), daemon=True) for j in jobs]
    for t in threads: t.start()
    for t in threads: t.join(30)
    return sum(results)

if __name__ == "__main__":
    store = Store(rate=100, size=200, clock=lambda: 0)                 # the clock stands still
    if sys.argv[1:] == ["split"]:
        store.notes["nell"] = (1, 0)
        meet = threading.Barrier(2, timeout=10).wait
        booths = [Gateway(store, meet) for _ in range(2)]
        passed = at_once([lambda g=g: g.take_split("nell") for g in booths])
        print(f"1 token, 2 gateways, GET then SET: {passed} requests pass")
    else:
        gateways = [Gateway(store) for _ in range(8)]
        shares = [44] * 6 + [43] * 2                                   # 350 requests, dealt out in turn
        passed = at_once([lambda g=g, k=k: sum(g.take("nell") for _ in range(k)) for g, k in zip(gateways, shares)])
        print(f"350 requests over 8 gateways: {passed} pass, {store.trips} trips to the store")
        assert passed == 200
