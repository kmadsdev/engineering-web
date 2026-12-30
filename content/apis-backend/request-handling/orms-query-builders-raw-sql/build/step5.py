# Step 5: a page has a budget of statements.   python3 step5.py
from contextlib import contextmanager
from step1 import Db, Order
from step4 import Session

@contextmanager
def at_most(limit, db):                          # the test counts the trips, not the milliseconds
    before = len(db.log)
    yield
    used = len(db.log) - before
    if used > limit:
        raise AssertionError(f"{used} statements, allowed are {limit}. The last one: {db.log[-1]}")

def packing_page(session, fixed):
    orders = session.select(Order, "WHERE status = 'open'")
    if fixed:
        session.load(orders, "customer")
    return [f"{order.id} {order.customer.name}" for order in orders]

if __name__ == "__main__":
    for fixed in (True, False):
        db = Db()
        try:
            with at_most(2, db):
                packing_page(Session(db), fixed)
            print("fixed =", fixed, "-> ok")
        except AssertionError as error:
            print("fixed =", fixed, "->", error)
