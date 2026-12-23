"""Step 2: the board. A projector reads the new lines, and notes how far it has come."""
import json
from step1 import open_book, place, ship

BOARD = """
CREATE TABLE my_orders  (order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_cents INTEGER, names TEXT, tracking TEXT);
CREATE INDEX by_customer ON my_orders (customer_id, order_id);
CREATE TABLE checkpoint (board TEXT PRIMARY KEY, seq INTEGER);
INSERT INTO checkpoint VALUES ('my_orders', 0);"""

def apply(db, order_id, kind, facts, table="my_orders"):        # what one line of the book means for this board
    if kind == "OrderPlaced":
        db.execute(f"INSERT INTO {table} VALUES (?, ?, 'placed', ?, ?, NULL) ON CONFLICT DO NOTHING",
                   (order_id, facts["customer_id"], facts["total_cents"], ", ".join(facts["names"])))
    if kind == "OrderShipped":
        db.execute(f"UPDATE {table} SET status = 'shipped', tracking = ? WHERE order_id = ?", (facts["tracking"], order_id))

def reached(db, board="my_orders"):
    return db.execute("SELECT seq FROM checkpoint WHERE board = ?", (board,)).fetchone()[0]

def project(db, board="my_orders", limit=100):                  # Livia: read on from the checkpoint
    news = db.execute("SELECT * FROM events WHERE seq > ? ORDER BY seq LIMIT ?", (reached(db, board), limit)).fetchall()
    for seq, order_id, kind, facts in news:
        db.execute("BEGIN")
        apply(db, order_id, kind, json.loads(facts), board)
        db.execute("UPDATE checkpoint SET seq = ? WHERE board = ?", (seq, board))
        db.execute("COMMIT")                                    # the row and the checkpoint, together or not at all
    return len(news)

def list_from_board(db, customer_id):                           # one table, one index, no join
    return db.execute("SELECT * FROM my_orders WHERE customer_id = ? ORDER BY order_id DESC LIMIT 20", (customer_id,)).fetchall()

if __name__ == "__main__":
    db = open_book()
    db.executescript(BOARD)
    place(db, 7431882, 88213, 5881, [4711, 120034, 88])
    print("before the projector ran:", list_from_board(db, 88213), "checkpoint", reached(db))
    print("lines read:", project(db))
    print("after it ran:", list_from_board(db, 88213), "checkpoint", reached(db))
    ship(db, 7431882, "MA-204-118")
    project(db)
    print("after the next line:", list_from_board(db, 88213), "checkpoint", reached(db))
