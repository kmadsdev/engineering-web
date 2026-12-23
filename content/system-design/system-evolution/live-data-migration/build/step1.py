# Step 1: every change goes into both stores, and a copy brings the old rows over
import sqlite3

PUT = """INSERT INTO orders VALUES (?, ?, ?) ON CONFLICT (id) DO UPDATE
         SET status = excluded.status, version = excluded.version"""

def store(rows=0):
    db = sqlite3.connect(":memory:", isolation_level=None)   # each statement is its own commit
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, status TEXT, version INTEGER)")
    db.executemany("INSERT INTO orders VALUES (?, 'shipped', 3)", [(i,) for i in range(1, rows + 1)])
    return db

def row(db, id):
    return db.execute("SELECT * FROM orders WHERE id = ?", (id,)).fetchone()

def change(old, new, id, status):                            # the shop: both cards
    old.execute("UPDATE orders SET status = ?, version = version + 1 WHERE id = ?", (status, id))
    new.execute(PUT, row(old, id))

def differ(old, new):
    a, b = (set(db.execute("SELECT * FROM orders")) for db in (old, new))
    return sorted({r[0] for r in a ^ b})                     # ids whose rows aren't the same

if __name__ == "__main__":
    old, new = store(1000), store()
    change(old, new, 413, "delivered")
    print("before the copy:", len(differ(old, new)), "orders differ")
    new.executemany(PUT, old.execute("SELECT * FROM orders").fetchall())
    print("after the copy: ", len(differ(old, new)), "orders differ")
