# The table `orders` gives its delivery columns away while customers go on writing.  Run: python3 split.py
import sqlite3

def shop():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE orders(id INTEGER PRIMARY KEY, total INT, address TEXT, status TEXT)")
    db.executemany("INSERT INTO orders VALUES (?, ?, ?, 'placed')", [(6198, 40, "Rua A 1"), (6199, 15, "Rua B 2"), (6200, 49, "Rua C 3")])
    return db

def one_status():
    """Shipping and Returns both read the row, then both write the column `status`."""
    db = shop()
    db.execute("UPDATE orders SET status = 'shipped' WHERE id = 6200")
    db.execute("UPDATE orders SET status = 'return asked' WHERE id = 6200")
    return db.execute("SELECT status FROM orders WHERE id = 6200").fetchone()[0]

NEW = "CREATE TABLE shipments(order_id INTEGER PRIMARY KEY, address TEXT, state TEXT)"
COPY = "INSERT INTO shipments SELECT id, address, status FROM orders WHERE true ON CONFLICT(order_id) DO NOTHING"

def customer_moves(db, both):
    """A customer corrects an address. `both`: the program already writes old and new in one transaction."""
    db.execute("BEGIN")
    db.execute("UPDATE orders SET address = 'Rua D 4' WHERE id = 6199")
    if both:
        db.execute("""INSERT INTO shipments SELECT id, address, status FROM orders WHERE id = 6199
                      ON CONFLICT(order_id) DO UPDATE SET address = excluded.address""")
    db.execute("COMMIT")

def compare(db):
    return db.execute("""SELECT o.id, o.address, s.address FROM orders o LEFT JOIN shipments s ON s.order_id = o.id
                         WHERE s.address IS NOT o.address""").fetchall()

print("one column, two writers: status =", one_status(), "(and 'shipped' is gone)")
db = shop()
db.execute(NEW); db.execute(COPY); customer_moves(db, both=False)
print("copy, then switch:       ", compare(db) or "no difference")
for when in ("before the copy", "after the copy"):
    db = shop()
    db.execute(NEW)
    if when == "before the copy":
        customer_moves(db, both=True)
    db.execute(COPY)
    if when == "after the copy":
        customer_moves(db, both=True)
    print(f"write both first ({when}):", compare(db) or "no difference")
    assert compare(db) == []
