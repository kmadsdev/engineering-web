# Step 2: board and store are servers, the workers are processes, and worker A is put to sleep.
# Run: python3 step2.py
import atexit, json, os, signal, socket, socketserver, subprocess, sys, threading, time
from step1 import Locks

FILE = "file-42"


class Store:
    """Keeps files, and takes every write."""
    def __init__(self):
        self.files = {}

    def read(self, name):
        return self.files.get(name)

    def write(self, name, body, number):
        self.files[name] = body
        return "stored"


def serve(thing, *calls):
    """Answers lines such as ["read", "file-42"] on a free port, one call at a time."""
    one_at_a_time = threading.Lock()

    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            while line := self.rfile.readline(65536):
                try:
                    call, *args = json.loads(line)
                    if call not in calls:
                        raise ValueError(call)
                    with one_at_a_time:
                        answer = getattr(thing, call)(*args)
                except Exception:                   # a stranger's line never stops the server
                    answer = "bad request"
                self.wfile.write(json.dumps(answer).encode() + b"\n")

    server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_address[1]


def client(port):
    line = socket.create_connection(("127.0.0.1", port)).makefile("rw")

    def call(*words):
        line.write(json.dumps(words) + "\n")
        line.flush()
        return json.loads(line.readline())
    return call


def say(began, words):                              # time.time(), because two processes share only this clock
    print(f"{time.time() - began:.1f} s  {words}", flush=True)


def worker(me, board, store, began, sleepy):
    time.sleep(max(0, began - time.time()))         # Python needs a moment to start, so 0.0 s is agreed on
    while (number := board("acquire", FILE, me)) is None:
        time.sleep(0.01)
    say(began, f"{me} has the lock, number {number}")
    orders = store("read", "orders")                # the job: one invoice for each order
    if sleepy:
        say(began, f"{me} has read {orders} orders and falls asleep")
        os.kill(os.getpid(), signal.SIGSTOP)        # nothing of this process runs from here ...
    answer = store("write", FILE, f"{orders} invoices", number)        # ... to here
    say(began, f"{me} writes {orders} invoices with number {number}: {answer}")
    board("release", FILE, number)


def start(program, me, *words):
    child = subprocess.Popen([sys.executable, program, me, *map(str, words)])
    atexit.register(lambda: child.poll() is None and child.kill())     # leave nobody behind
    return child


def play(program, store):
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    store.files["orders"] = 118
    ports = serve(Locks(), "acquire", "release"), serve(store, "read", "write")
    began = time.time() + 0.5
    a = start(program, "A", *ports, began, "sleepy")
    os.waitpid(a.pid, os.WUNTRACED)                 # returns when A has stopped
    store.files["orders"] = 119
    say(began, "a customer sends order 119")
    start(program, "B", *ports, began).wait()       # B waits for the end of A's time, and works
    os.kill(a.pid, signal.SIGCONT)
    a.wait()
    print("file 42:", store.files[FILE])


def main(program, store):
    if len(sys.argv) > 1:
        me, board, port, began, *sleepy = sys.argv[1:]
        worker(me, client(int(board)), client(int(port)), float(began), sleepy)
    else:
        play(program, store)


if __name__ == "__main__":
    main(__file__, Store())
