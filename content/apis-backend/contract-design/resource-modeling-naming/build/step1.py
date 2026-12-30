"""Step 1: an order inside (a row) and outside (a resource). Run: python3 step1.py"""
import json, random, secrets, sqlite3

ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"        # 32 characters: no I, L, O, U

def new_id(prefix, draw=secrets.choice, length=16):  # secrets: nobody can predict the next one
    return prefix + "_" + "".join(draw(ALPHABET) for _ in range(length))

def open_shop():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.row_factory = sqlite3.Row
    db.executescript("""
      CREATE TABLE orders (row_id INTEGER PRIMARY KEY, public_id TEXT NOT NULL UNIQUE, status TEXT NOT NULL,
        total_cents INTEGER NOT NULL, currency TEXT NOT NULL, created_at TEXT NOT NULL, fraud_score REAL, shelf TEXT);""")
    return db

def place_order(db, total_cents, draw=secrets.choice, now="2026-03-14T09:26:53Z"):
    while True:                                      # taken already? The UNIQUE column says so, draw again
        try:
            public_id = new_id("ord", draw)
            db.execute("INSERT INTO orders (public_id, status, total_cents, currency, created_at, fraud_score, shelf)"
                       " VALUES (?, 'open', ?, 'EUR', ?, 0.03, 'B-17')", (public_id, total_cents, now))
            return public_id
        except sqlite3.IntegrityError:
            continue

def resource(row):                                   # each public field is named here, none leaks by itself
    return {"id": row["public_id"], "status": row["status"], "currency": row["currency"],
            "total": row["total_cents"], "created_at": row["created_at"]}

def get(db, public_id):
    return db.execute("SELECT * FROM orders WHERE public_id = ?", (public_id,)).fetchone()

if __name__ == "__main__":
    db, dice = open_shop(), random.Random(31)        # dice only so that this page shows the same id every time
    order = place_order(db, 12990, dice.choice)
    print("row:     ", dict(get(db, order)))
    print("resource:", json.dumps(resource(get(db, order))))
    db.execute("ALTER TABLE orders RENAME COLUMN total_cents TO gross_cents")
    db.execute("ALTER TABLE orders ADD COLUMN margin_cents INTEGER DEFAULT 4100")
    public = {"public_id", "status", "currency", "created_at"}
    print("table changed. A program that sends rows as they are now also publishes:", sorted(set(get(db, order).keys()) - public))
    try:
        resource(get(db, order))
    except IndexError as problem:
        print("ours stops in the test, before anybody outside notices:", problem)
