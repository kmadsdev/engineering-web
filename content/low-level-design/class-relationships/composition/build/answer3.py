# Exercise 3: the same rule in a database. SQLite knows ON DELETE CASCADE, and by default it doesn't obey it.
import sqlite3

for switch in ("OFF", "ON"):
    db = sqlite3.connect(":memory:")
    db.execute(f"PRAGMA foreign_keys = {switch}")
    db.executescript("""
        CREATE TABLE orders (id INTEGER PRIMARY KEY);
        CREATE TABLE order_lines (order_id INTEGER NOT NULL REFERENCES orders ON DELETE CASCADE,
                                  place INTEGER, product TEXT, PRIMARY KEY (order_id, place));
        INSERT INTO orders VALUES (1007), (1008);
        INSERT INTO order_lines VALUES (1007, 1, 'kettle'), (1007, 2, 'blanket'), (1008, 1, 'kettle');
        DELETE FROM orders WHERE id = 1007;""")
    left = db.execute("SELECT count(*) FROM order_lines WHERE order_id NOT IN (SELECT id FROM orders)").fetchone()[0]
    print(f"foreign_keys {switch:3} lines without an order: {left}")
    db.close()
