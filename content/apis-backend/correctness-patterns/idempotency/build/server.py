# A payment server in four versions, each one idea better. play.py starts it: python3 play.py
import hashlib, json, os, signal, sqlite3, sys, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION, PORT, FOLDER = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
BANK_TIME = float(os.environ.get("BANK_TIME", 0.2))        # seconds the bank needs
BANK_REMEMBERS = os.environ.get("BANK_REMEMBERS", "yes") == "yes"
LEASE = 0.6                                                # seconds until another may take over


def db(name):                                              # every statement commits by itself
    return sqlite3.connect(f"{FOLDER}/{name}.db", timeout=5, isolation_level=None)


def bank_pay(ref, amount):                                 # another company, with its own database
    time.sleep(BANK_TIME)
    with_memory = "INSERT OR IGNORE INTO transfer VALUES (?, ?)"   # ref is UNIQUE: a repeat does nothing
    db("bank").execute(with_memory, (ref if BANK_REMEMBERS else ref + uuid.uuid4().hex, amount))


def new_id():
    return "pay_" + uuid.uuid4().hex[:8]


def pay_1(key, body, crash):                               # version 1: no memory at all
    pid = new_id()
    bank_pay(pid, body["amount"])
    return 201, f"{pid} paid"


def pay_2(key, body, crash):                               # version 2: look, pay, then write it down
    book = db("shop")
    row = book.execute("SELECT answer FROM record WHERE key = ?", (key,)).fetchone()
    if row:
        return 201, row[0] + " (replayed)"
    code, answer = pay_1(key, body, crash)
    book.execute("INSERT OR IGNORE INTO record (key, state, answer) VALUES (?, 'done', ?)", (key, answer))
    return code, answer


def pay_3(key, body, crash):                               # version 3: write first, and the index decides
    book, pid = db("shop"), new_id()
    mine = book.execute("INSERT OR IGNORE INTO record (key, state, pid) VALUES (?, 'started', ?)", (key, pid)).rowcount
    if not mine:                                           # somebody was here before
        state, answer = book.execute("SELECT state, answer FROM record WHERE key = ?", (key,)).fetchone()
        return (201, answer + " (replayed)") if state == "done" else (409, "still running, ask again")
    bank_pay(pid, body["amount"])
    if crash == "after bank": os.kill(os.getpid(), signal.SIGKILL)         # for step 4
    answer = f"{pid} paid"
    book.execute("UPDATE record SET state = 'done', answer = ? WHERE key = ?", (answer, key))
    return 201, answer


def pay_4(key, body, crash):                               # version 4: version 3 with a lease and a takeover
    book, pid, attempt, now = db("shop"), new_id(), 1, time.time()
    mine = book.execute("""INSERT OR IGNORE INTO record (key, state, pid, attempt, lease_end)
        VALUES (?, 'started', ?, 1, ?)""", (key, pid, now + LEASE)).rowcount                  # new: number and lease
    if not mine:
        state, answer, pid, attempt = book.execute(                                          # new: whose pid, which attempt
            "SELECT state, answer, pid, attempt FROM record WHERE key = ?", (key,)).fetchone()
        if state == "done":
            return 201, answer + " (replayed)"
        won = book.execute("""UPDATE record SET attempt = attempt + 1, lease_end = ?
            WHERE key = ? AND state = 'started' AND attempt = ? AND lease_end < ?""",
            (now + LEASE, key, attempt, now)).rowcount                                       # new: take over an ended lease
        if not won:
            return 409, "still running, ask again"
        attempt += 1                                                                         # new: go on with the SAME pid
    if crash == "before bank": os.kill(os.getpid(), signal.SIGKILL)
    bank_pay(pid, body["amount"])
    if crash == "after bank": os.kill(os.getpid(), signal.SIGKILL)
    answer = f"{pid} paid"
    saved = book.execute("UPDATE record SET state = 'done', answer = ? WHERE key = ? AND attempt = ?",
                         (answer, key, attempt)).rowcount                                    # new: only with my number
    return (201, answer) if saved else (409, "another attempt took over, ask again")


def pay_5(key, body, crash):                               # exercise 1: version 4 that also compares the request
    book, mark = db("shop"), hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    book.execute("CREATE TABLE IF NOT EXISTS mark (key TEXT PRIMARY KEY, sha TEXT)")
    book.execute("INSERT OR IGNORE INTO mark VALUES (?, ?)", (key, mark))
    if book.execute("SELECT sha FROM mark WHERE key = ?", (key,)).fetchone()[0] != mark:
        return 422, "this key belongs to another request"
    return pay_4(key, body, crash)


class Door(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        pay = globals()[f"pay_{VERSION}"]
        code, text = pay(self.headers["Idempotency-Key"], body, self.headers.get("X-Crash"))
        try:
            self.send_response(code)
            self.end_headers()
            self.wfile.write(text.encode())
        except OSError:
            pass                                           # nobody is listening anymore

    def log_message(self, *args): pass


db("bank").execute("CREATE TABLE IF NOT EXISTS transfer (ref TEXT UNIQUE, amount INTEGER)")
db("shop").execute("""CREATE TABLE IF NOT EXISTS record (key TEXT PRIMARY KEY, state TEXT,
    answer TEXT, pid TEXT, attempt INTEGER, lease_end REAL)""")
ThreadingHTTPServer(("127.0.0.1", PORT), Door).serve_forever()
