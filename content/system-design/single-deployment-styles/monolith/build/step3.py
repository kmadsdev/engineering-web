"""Step 3: one file, three jobs. python3 step3.py web FILE, worker FILE or timer FILE. Without words: a demonstration."""
import os, subprocess, sys, tempfile, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import step1 as shop

def ask_for_receipt(db, order):                 # in the same transaction as the order
    db.execute("INSERT INTO jobs VALUES (?, NULL)", (f"receipt for order {order}",))

class Shop(BaseHTTPRequestHandler):
    def do_POST(self):
        db = shop.connect(self.server.file)
        self.answer(f"order {shop.place_order(db, 'stove', 4900, also=ask_for_receipt)}")
        db.close()
    def answer(self, text):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(text.encode())
    def log_message(self, *args):
        pass

def web(file, pages=Shop):
    server = ThreadingHTTPServer(("127.0.0.1", 0), pages)    # port 0: any free one
    server.file = file
    print(server.server_port, flush=True)
    server.serve_forever()

def worker(file):                               # does what no customer has to wait for
    db = shop.connect(file)
    while True:
        db.execute("BEGIN IMMEDIATE")
        db.execute("UPDATE jobs SET done_by = 'worker' WHERE rowid = "
                   "(SELECT min(rowid) FROM jobs WHERE done_by IS NULL)")
        db.execute("COMMIT")
        time.sleep(0.05)

def timer(file):                                # asks for what has to happen once a day
    db = shop.connect(file)
    while True:
        db.execute("INSERT OR IGNORE INTO jobs VALUES ('report for Monday', NULL)")
        time.sleep(0.05)

def start(program, role, file):
    child = subprocess.Popen([sys.executable, program, role, file], stdout=subprocess.PIPE, text=True)
    return child, (int(child.stdout.readline()) if role == "web" else None)

def post(port, page, text=""):
    return urllib.request.urlopen(f"http://127.0.0.1:{port}/{page}", text.encode(), timeout=30).read().decode()

if __name__ == "__main__" and len(sys.argv) == 3:
    role = {"web": web, "worker": worker, "timer": timer}[sys.argv[1]]
    role(sys.argv[2])
elif __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        file = os.path.join(folder, "shop.db")
        db = shop.connect(file)
        db.execute("PRAGMA journal_mode = WAL")
        db.execute("INSERT INTO stock VALUES ('stove', 5)")
        first, port = start(__file__, "web", file)
        print("web answers:", post(port, "order"), "|", post(port, "order"))
        others = [start(__file__, role, file)[0] for role in ("worker", "timer")]
        while db.execute("SELECT count(done_by) FROM jobs").fetchone()[0] < 3:
            time.sleep(0.05)
        for name, by in db.execute("SELECT * FROM jobs ORDER BY rowid"):
            print(f"{by} did: {name}")
        for child in (first, *others):
            child.kill()
            child.wait()
        print("stoves, orders, payments:", shop.count(db))
