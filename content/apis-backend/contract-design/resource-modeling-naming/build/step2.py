"""Step 2: a status that only takes allowed steps. Run: python3 step2.py"""
import random
from step1 import get, open_shop, place_order

STEPS = {"open":           {"partially_paid", "paid", "canceled"},
         "partially_paid": {"paid", "canceled"},
         "paid":           set(),
         "canceled":       set()}

def move(db, public_id, to):
    """(HTTP status, order status). The WHERE makes sure that nobody moved the order in between."""
    now = get(db, public_id)["status"]
    if to not in STEPS[now]:
        return 409, now
    moved = db.execute("UPDATE orders SET status = ? WHERE public_id = ? AND status = ?", (to, public_id, now)).rowcount
    return (200, to) if moved else (409, get(db, public_id)["status"])

if __name__ == "__main__":
    db = open_shop()
    order = place_order(db, 12990, random.Random(31).choice)
    for wish in ("paid", "canceled", "open"):
        code, status = move(db, order, wish)
        print(f"to {wish:<11} -> {code}, the order is {status}")
