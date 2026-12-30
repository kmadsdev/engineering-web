"""Step 3: a list of payments, and the old field beside it. Run: python3 step3.py"""
import contextlib, json, random, secrets
import step1, step2
from step1 import get, new_id

def open_shop():
    db = step1.open_shop()
    db.execute("CREATE TABLE payments (row_id INTEGER PRIMARY KEY, public_id TEXT NOT NULL UNIQUE,"
               " order_row INTEGER NOT NULL REFERENCES orders, amount_cents INTEGER NOT NULL CHECK (amount_cents > 0))")
    return db

def payments(db, row):
    found = db.execute("SELECT * FROM payments WHERE order_row = ? ORDER BY row_id", (row["row_id"],))
    return [{"id": p["public_id"], "amount": p["amount_cents"]} for p in found]

@contextlib.contextmanager
def one_piece(db):                                   # all of it or nothing, and nobody else in between
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
    except BaseException:
        db.execute("ROLLBACK")
        raise
    db.execute("COMMIT")

def pay(db, order, cents, draw=secrets.choice):      # called once the bank has said yes: refused cards never get here
    with one_piece(db):
        row = get(db, order)
        open_cents = row["total_cents"] - sum(p["amount"] for p in payments(db, row))
        if not 0 < cents <= open_cents or row["status"] == "canceled":
            return 422, f"open are {open_cents / 100:.2f}"
        payment = new_id("pay", draw)
        db.execute("INSERT INTO payments (public_id, order_row, amount_cents) VALUES (?, ?, ?)", (payment, row["row_id"], cents))
        to = "paid" if cents == open_cents else "partially_paid"
        if to != row["status"]:
            code, _ = step2.move(db, order, to)
            assert code == 200
        return 201, payment

def resource(db, order):
    row = get(db, order)
    paid = payments(db, row)
    return {**step1.resource(row), "payment_id": paid[0]["id"] if paid else None,   # 2016: the first one, forever
            "payments": paid}                                                       # 2026: all of them

if __name__ == "__main__":
    db, dice = open_shop(), random.Random(31)
    order = step1.place_order(db, 12990, dice.choice)
    for cents in (5000, 9000, 7990):
        code, answer = pay(db, order, cents, dice.choice)
        print(f"pay {cents / 100:.2f} -> {code} {answer}")
        seen = resource(db, order)
        print("   ", json.dumps({k: seen[k] for k in ("status", "payment_id", "payments")}))
