"""Behind the door. Only shop.shipping may import this file or name these tables."""

def build(db):
    db.execute("CREATE TABLE IF NOT EXISTS shipping.parcels (order_no INT PRIMARY KEY, address TEXT NOT NULL)")

def pack(db, order, address):
    db.execute("INSERT INTO shipping.parcels VALUES (?, ?) ON CONFLICT (order_no) DO NOTHING", (order, address))

def count(db):
    return db.execute("SELECT count(*) FROM shipping.parcels").fetchone()[0]
