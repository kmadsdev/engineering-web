"""Behind the door. Only shop.stock may import this file or name these tables."""

def build(db):
    db.execute("CREATE TABLE IF NOT EXISTS stock.items (item TEXT PRIMARY KEY, pieces INT CHECK (pieces >= 0))")
    db.execute("INSERT OR IGNORE INTO stock.items VALUES ('key rack', 5)")

def lower(db, item, pieces):
    done = db.execute("UPDATE stock.items SET pieces = pieces - ? WHERE item = ? AND pieces >= ?", (pieces, item, pieces))
    return done.rowcount == 1

def count(db, item):
    return db.execute("SELECT pieces FROM stock.items WHERE item = ?", (item,)).fetchone()[0]
