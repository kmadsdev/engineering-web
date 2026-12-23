# Step 2: a stand. One program with its own door (a port) and its own fridge (a database file).
# It's started by hall.py:  python3 service.py stock FOLDER   or   python3 service.py payments FOLDER [late|refuse]
import json, os, sqlite3, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

name, folder, *mood = sys.argv[1:]
db = sqlite3.connect(os.path.join(folder, name + ".db"), isolation_level=None, check_same_thread=False)
db.executescript({"stock": """CREATE TABLE IF NOT EXISTS stock(item TEXT PRIMARY KEY, left INT CHECK (left >= 0));
                              CREATE TABLE IF NOT EXISTS done(key TEXT PRIMARY KEY);
                              INSERT OR IGNORE INTO stock VALUES ('kettle', 10);""",
                  "payments": "CREATE TABLE IF NOT EXISTS payments(key TEXT PRIMARY KEY, cents INT);"}[name])

lock = threading.Lock()                                            # one visitor at a time at the fridge

def seen(key): return db.execute("SELECT 1 FROM done WHERE key = ?", (key,)).fetchone()
def stock(path, key, body):
    taken, freed = seen("/reserve" + key), seen("/release" + key)
    if not seen(path + key):
        db.execute("INSERT INTO done VALUES (?)", (path + key,))    # the slip number is remembered ...
        change = -body["quantity"] if path == "/reserve" else body["quantity"]
        if (path == "/reserve" and not freed) or (path == "/release" and taken):
            db.execute("UPDATE stock SET left = left + ? WHERE item = ?", (change, body["item"]))
    return {"reserved": path == "/reserve" and not freed}

def payments(path, key, body):
    if "refuse" in mood: raise PermissionError("card refused")      # the bank's clear no
    new = db.execute("INSERT OR IGNORE INTO payments VALUES (?, ?)", (key, body["cents"])).rowcount
    return {"paid": True, "first_time": bool(new)}

def handle(path, key, body):
    with lock:
        db.execute("BEGIN IMMEDIATE")
        try: answer = {"stock": stock, "payments": payments}[name](path, key, body); db.execute("COMMIT")
        except Exception: db.execute("ROLLBACK"); raise             # ... together with the work, or not at all
    if "late" in mood and answer.get("first_time"): time.sleep(1)   # paid, but the answer comes too late
    return answer

class Door(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        try: status, answer = 200, handle(self.path, self.headers["Idempotency-Key"], body)
        except KeyError as field: status, answer = 400, {"error": f"field {field} is missing"}
        except PermissionError as no: status, answer = 402, {"error": str(no)}
        except sqlite3.IntegrityError: status, answer = 409, {"error": "sold out"}
        data = json.dumps(answer).encode()
        try:
            self.send_response(status); self.send_header("Content-Length", str(len(data))); self.end_headers()
            self.wfile.write(data)
        except OSError: pass                                       # nobody is waiting any more
    def log_message(self, *_): pass

ThreadingHTTPServer.request_queue_size = 128                        # how many may stand at the door, 5 if you say nothing
server = ThreadingHTTPServer(("127.0.0.1", 0), Door)               # port 0: the system picks a free one
print(server.server_port, flush=True)
server.serve_forever()
