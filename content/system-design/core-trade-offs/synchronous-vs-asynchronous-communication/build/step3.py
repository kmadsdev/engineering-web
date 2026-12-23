# Step 3: Bruno. A worker takes the oldest errand from the book, does it, and only then crosses it out.
from step2 import *

def run_errands(send=send_mail):
    db = book()
    while True:
        row = db.execute("SELECT rowid, order_id FROM errands ORDER BY rowid LIMIT 1").fetchone()
        if row is None: time.sleep(0.005); continue                # nothing to do: look again in 5 ms
        errand, order = row
        log(f"order {order}: off to the post office")
        send(order)
        db.execute("BEGIN IMMEDIATE")
        db.execute("UPDATE orders SET receipt = 'sent' WHERE id = ?", (order,))
        db.execute("DELETE FROM errands WHERE rowid = ?", (errand,))
        db.execute("COMMIT")
        log(f"order {order}: receipt sent, crossed out")

def wait_until_done():
    time.sleep(0.05)
    while book().execute("SELECT count(*) FROM errands").fetchone()[0]: time.sleep(0.01)
    time.sleep(0.02)

if __name__ == "__main__":
    threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
    open_shop(sell)
    wait_until_done()
