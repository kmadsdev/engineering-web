"""Step 1: a shop in one program. An order is three function calls in one transaction."""
import os, sqlite3, sys, tempfile, traceback

TABLES = """
CREATE TABLE IF NOT EXISTS stock    (product TEXT PRIMARY KEY, pieces INTEGER CHECK (pieces >= 0));
CREATE TABLE IF NOT EXISTS orders   (id INTEGER PRIMARY KEY, product TEXT);
CREATE TABLE IF NOT EXISTS payments (order_id INTEGER, cents INTEGER);
CREATE TABLE IF NOT EXISTS jobs     (name TEXT UNIQUE, done_by TEXT);
"""

def connect(path):
    db = sqlite3.connect(path, isolation_level=None, timeout=10)
    db.executescript(TABLES)
    return db

def take_stock(db, product):
    db.execute("UPDATE stock SET pieces = pieces - 1 WHERE product = ?", (product,))

def write_order(db, product):
    return db.execute("INSERT INTO orders (product) VALUES (?)", (product,)).lastrowid

def take_payment(db, order, cents):
    db.execute("INSERT INTO payments VALUES (?, ?)", (order, cents))

def place_order(db, product, cents, also=None):
    db.execute("BEGIN IMMEDIATE")               # from here on: all of it, or nothing
    try:
        take_stock(db, product)
        order = write_order(db, product)
        take_payment(db, order, cents)
        if also:
            also(db, order)
        db.execute("COMMIT")                    # the key turns
        return order
    except BaseException:
        db.execute("ROLLBACK")
        raise

def count(db):
    return tuple(db.execute(q).fetchone()[0] for q in (
        "SELECT pieces FROM stock", "SELECT count(*) FROM orders", "SELECT count(*) FROM payments"))

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        db = connect(os.path.join(folder, "shop.db"))
        db.execute("INSERT INTO stock VALUES ('stove', 1)")
        print("order", place_order(db, "stove", 4900), "| stoves, orders, payments:", count(db))
        try:
            place_order(db, "stove", 4900)
        except sqlite3.IntegrityError:
            print(traceback.format_exc().replace(os.path.dirname(os.path.abspath(__file__)) + os.sep, ""), end="")
        print("after the second order:", count(db))
