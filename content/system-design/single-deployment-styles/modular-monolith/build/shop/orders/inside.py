"""Behind the door. Only shop.orders may import this file or name these tables."""

def build(db):
    db.execute("CREATE TABLE IF NOT EXISTS orders.orders (order_no INT PRIMARY KEY, item TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS orders.notes (order_no INT PRIMARY KEY, address TEXT, done INT DEFAULT 0)")

def write(db, order, item):
    db.execute("INSERT INTO orders.orders VALUES (?, ?)", (order, item))

def count(db):
    return db.execute("SELECT count(*) FROM orders.orders").fetchone()[0]

# Step 4: notes for shipping
def leave_note(db, order, address):
    db.execute("INSERT INTO orders.notes (order_no, address) VALUES (?, ?)", (order, address))

def open_notes(db):
    return db.execute("SELECT order_no, address FROM orders.notes WHERE done = 0 ORDER BY order_no").fetchall()

def note_done(db, order):
    db.execute("UPDATE orders.notes SET done = 1 WHERE order_no = ?", (order,))
