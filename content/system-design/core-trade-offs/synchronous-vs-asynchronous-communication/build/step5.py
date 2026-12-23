# Step 5: errands that fail. Three tries with growing pauses, then somebody has to be told.
from step3 import *

def post_office(order):                                            # 7001 works at the third try, 7002 never
    time.sleep(0.04)
    tries = book().execute("SELECT tries FROM errands WHERE order_id = ?", (order,)).fetchone()[0]
    if order == 7001 and tries < 2: raise TimeoutError("mail server doesn't answer")
    if order == 7002: raise ValueError("no such address")

def run_errands(send):
    db = book()
    while True:
        row = db.execute("SELECT order_id, tries FROM errands WHERE not_before <= ? ORDER BY rowid LIMIT 1", (time.time(),)).fetchone()
        if row is None: time.sleep(0.005); continue
        order, tries = row[0], row[1] + 1
        try: send(order); receipt = "sent"
        except Exception as error:
            receipt = "failed" if tries == 3 else "pending"
            log(f"order {order}, try {tries}: {error}")
        db.execute("BEGIN IMMEDIATE")
        db.execute("UPDATE orders SET receipt = ? WHERE id = ?", (receipt, order))
        if receipt == "pending":
            db.execute("UPDATE errands SET tries = ?, not_before = ? WHERE order_id = ?", (tries, time.time() + 0.1 * 2 ** tries, order))
        else: db.execute("DELETE FROM errands WHERE order_id = ?", (order,))
        db.execute("COMMIT")
        if receipt != "pending": log(f"order {order}, try {tries}: receipt {receipt}")

if __name__ == "__main__":
    threading.Thread(target=run_errands, args=(post_office,), name="Bruno", daemon=True).start()
    open_shop(sell)
    wait_until_done()
    for order, name, state, receipt in book().execute("SELECT * FROM orders"):
        note = "  <- the page of this order shows the receipt, and support gets a note" if receipt == "failed" else ""
        print(f"{order} {name:5} {state}, receipt {receipt}{note}")
