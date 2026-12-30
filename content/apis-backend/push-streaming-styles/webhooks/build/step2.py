"""Step 2: the tray with slips. Order, event and delivery are written together, and a worker tries until somebody says 2xx."""
import sqlite3, tempfile, time, json, os
from step1 import open_shop, post

TABLES = """
CREATE TABLE orders     (id TEXT PRIMARY KEY, status TEXT, version INTEGER);
CREATE TABLE endpoints  (id INTEGER PRIMARY KEY, name TEXT, url TEXT);
CREATE TABLE events     (id TEXT PRIMARY KEY, body TEXT);
CREATE TABLE deliveries (id INTEGER PRIMARY KEY, event TEXT, endpoint INTEGER, state TEXT DEFAULT 'waiting',
                         attempts INTEGER DEFAULT 0, next_at REAL DEFAULT 0, lease_until REAL DEFAULT 0, heard TEXT,
                         UNIQUE (event, endpoint));
CREATE INDEX due ON deliveries (next_at) WHERE state = 'waiting';"""
PAUSES = [0.05, 0.3, 0.6, 1.2]                               # Orchard's 5 s, 5 min, 30 min, 2 h, much shortened

def connect(path):
    db = sqlite3.connect(path, timeout=10, isolation_level=None)       # we say BEGIN and COMMIT ourselves
    db.execute("PRAGMA journal_mode = WAL")
    return db

def new_db():
    folder = tempfile.TemporaryDirectory()
    path = os.path.join(folder.name, "orchard.db")
    connect(path).executescript(TABLES)
    return folder, path

def order_paid(db, order, event, version=7):
    """One transaction: the order, the event, and one slip for each shop that wants to know."""
    body = json.dumps({"id": event, "type": "order.paid", "data": {"order": order, "version": version}})
    db.execute("BEGIN IMMEDIATE")
    db.execute("INSERT INTO orders VALUES (?, 'paid', ?)", (order, version))
    db.execute("INSERT INTO events VALUES (?, ?)", (event, body))
    db.execute("INSERT INTO deliveries (event, endpoint) SELECT ?, id FROM endpoints", (event,))
    db.execute("COMMIT")

def claim(db):
    """Takes the slip that is due, or returns None."""
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("""SELECT d.id, d.attempts + 1, p.url, e.body FROM deliveries d JOIN endpoints p ON p.id = d.endpoint
                        JOIN events e ON e.id = d.event WHERE d.state = 'waiting' AND d.next_at <= ? ORDER BY d.next_at LIMIT 1""", (time.time(),)).fetchone()
    if row: db.execute("UPDATE deliveries SET state = 'sending', attempts = ? WHERE id = ?", (row[1], row[0]))
    db.execute("COMMIT")
    return row

def note(db, slip, attempt, heard):
    """Writes down what came back, and when to try again."""
    good = isinstance(heard, int) and 200 <= heard < 300
    state = "delivered" if good else "waiting" if attempt <= len(PAUSES) else "failed"
    pause = 0 if good or state == "failed" else PAUSES[attempt - 1]
    db.execute("UPDATE deliveries SET state = ?, next_at = ?, heard = ? WHERE id = ? AND attempts = ? AND state = 'sending'",
               (state, time.time() + pause, str(heard), slip, attempt))
    return state

def work(db, say=print):
    """Works until no slip is waiting."""
    while db.execute("SELECT 1 FROM deliveries WHERE state = 'waiting'").fetchone():
        job = claim(db)
        if not job: time.sleep(0.01); continue
        slip, attempt, url, body = job
        heard = post(url, json.loads(body))
        say(f"  attempt {attempt}: {heard!s:9} -> {note(db, slip, attempt, heard)}")

if __name__ == "__main__":
    folder, path = new_db(); db = connect(path)
    parcels, calls = [], []
    def bo(event):
        calls.append(event["id"])
        parcels.append(event["data"]["order"])               # he sends the parcel ...
        return None if len(calls) == 1 else 200              # ... and the first time the line breaks
    shop = open_shop(bo); port = shop.server_port; shop.shutdown(); shop.server_close()
    db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{port}/orchard",))
    order_paid(db, "ord_7Q2M9KX4", "evt_5C8W2NTR")
    print("Bo's shop is closed when the order is paid.")
    def say(line):
        print(line)
        if "attempt 2" in line: print("Bo opens his shop."); open_shop(bo, port)
    work(db, say)
    print("Parcels that Bo sent for one order:", len(parcels))
