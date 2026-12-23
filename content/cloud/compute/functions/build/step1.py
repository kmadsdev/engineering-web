import http.server, itertools, json, pathlib, queue, subprocess, sys, threading, time

class Sandbox:
    def __init__(self):
        self.todo, self.done = queue.Queue(), queue.Queue()
    def start(self, port, number):
        url = f"http://127.0.0.1:{port}/{number}"
        self.process = subprocess.Popen([sys.executable, pathlib.Path(__file__).with_name("sandbox.py"), url])

class Service:
    def __init__(self):
        self.all, self.idle, self.lock, self.ids = [], [], threading.Lock(), itertools.count(1)
        service = self
        class Door(http.server.BaseHTTPRequestHandler):         # the two addresses a sandbox knows
            def do_GET(self):                                   # /3/next
                box = service.all[int(self.path.split("/")[1])]
                request_id, event = box.todo.get()              # blocks until a call arrives
                self.send_response(200)
                self.send_header("Request-Id", request_id)
                self.end_headers()
                self.wfile.write(json.dumps(event).encode())
            def do_POST(self):                                  # /3/req-1/response
                box = service.all[int(self.path.split("/")[1])]
                box.done.put(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(202)
                self.end_headers()
            def log_message(self, *args): pass
        class Server(http.server.ThreadingHTTPServer):
            daemon_threads, request_queue_size = True, 128
            def handle_error(self, *args): pass                 # a sandbox that was ended hangs up
        self.server = Server(("127.0.0.1", 0), Door)
        self.port = self.server.server_port
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
    def take(self):                                             # Petra: a warm taxi, or a new one
        with self.lock:
            if self.idle:
                return self.idle.pop(), "warm"
            box, number = Sandbox(), len(self.all)
            self.all.append(box)
        box.start(self.port, number)                            # outside the lock: nobody waits for a build
        return box, "cold"
    def give_back(self, box):
        with self.lock:
            self.idle.append(box)
    def call(self, event):
        start = time.perf_counter()
        box, how = self.take()
        box.todo.put((f"req-{next(self.ids)}", event))
        result = box.done.get()
        self.give_back(box)
        return dict(result, how=how, ms=round((time.perf_counter() - start) * 1000))
    def stop(self):
        for box in self.all:
            box.process.kill()
            box.process.wait()

if __name__ == "__main__":
    service = Service()
    for order in (7731, 7732, 7733):
        r = service.call({"order": order})
        print(f"{r['pdf']}  {r['how']}  {r['ms']:4} ms  ride {r['rides']} of this sandbox")
    print("sandboxes built:", len(service.all))
    service.stop()
