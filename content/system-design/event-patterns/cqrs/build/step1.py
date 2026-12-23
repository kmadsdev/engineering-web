"""Step 1: the book. Every fact is stored once, and the list is put together at each look."""
import json, sqlite3

BOOK = """
CREATE TABLE products  (product_id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE orders    (order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_cents INTEGER);
CREATE TABLE lines     (order_id INTEGER, product_id INTEGER);
CREATE TABLE shipments (order_id INTEGER PRIMARY KEY, tracking TEXT);
CREATE TABLE events    (seq INTEGER PRIMARY KEY AUTOINCREMENT, order_id INTEGER, kind TEXT, facts TEXT);
INSERT INTO products VALUES (4711, 'kettle'), (120034, 'garden hose'), (88, 'tea tin');"""

def open_book(path=":memory:"):
    db = sqlite3.connect(path, isolation_level=None)            # we write BEGIN and COMMIT ourselves
    db.executescript(BOOK)
    return db

def record(db, order_id, kind, **facts):                        # one more line in ink, returns its number
    return db.execute("INSERT INTO events (order_id, kind, facts) VALUES (?, ?, ?)", (order_id, kind, json.dumps(facts))).lastrowid

def place(db, order_id, customer_id, total_cents, products):    # a command: it changes the book
    db.execute("BEGIN")
    db.execute("INSERT INTO orders VALUES (?, ?, 'placed', ?)", (order_id, customer_id, total_cents))
    db.executemany("INSERT INTO lines VALUES (?, ?)", [(order_id, p) for p in products])
    names = [db.execute("SELECT name FROM products WHERE product_id = ?", (p,)).fetchone()[0] for p in products]
    seq = record(db, order_id, "OrderPlaced", customer_id=customer_id, total_cents=total_cents, names=names)
    db.execute("COMMIT")
    return seq

def ship(db, order_id, tracking):
    db.execute("BEGIN")
    db.execute("UPDATE orders SET status = 'shipped' WHERE order_id = ?", (order_id,))
    db.execute("INSERT INTO shipments VALUES (?, ?)", (order_id, tracking))
    seq = record(db, order_id, "OrderShipped", tracking=tracking)
    db.execute("COMMIT")
    return seq

def list_from_book(db, customer_id):                            # a query: it changes nothing
    return db.execute("""SELECT o.order_id, o.status, o.total_cents, group_concat(p.name, ', '), s.tracking
        FROM orders o JOIN lines l USING (order_id) JOIN products p USING (product_id) LEFT JOIN shipments s USING (order_id)
        WHERE o.customer_id = ? GROUP BY o.order_id ORDER BY o.order_id DESC""", (customer_id,)).fetchall()

if __name__ == "__main__":
    db = open_book()
    print("line", place(db, 7431882, 88213, 5881, [4711, 120034, 88]), "written")
    print("line", ship(db, 7431882, "MA-204-118"), "written")
    print(list_from_book(db, 88213))
