# Exercise 2: the check and the write as two steps, with somebody in between. Then the last look before the parcel.
from step5 import NEWER, table
db = table()
db.execute(NEWER, (7001, 1, "created"))
version = lambda: db.execute("SELECT version FROM orders WHERE id = 7001").fetchone()[0]
write = lambda number, status: db.execute("UPDATE orders SET version = ?, status = ? WHERE id = 7001", (number, status))
slow_ok = 2 > version()                                # the slow worker has "paid" (2) and looks: 1 is stored, go
fast_ok = 3 > version()                                # the fast worker has "canceled" (3) and looks: go
if fast_ok:
    write(3, "canceled")
if slow_ok:
    write(2, "paid")                                   # what it saw is no longer true
print("two steps:", db.execute("SELECT version, status FROM orders").fetchone())
write(3, "canceled")
db.execute(NEWER, (7001, 2, "paid"))
print("one step: ", db.execute("SELECT version, status FROM orders").fetchone())

db.execute("UPDATE orders SET version = 2, status = 'paid' WHERE id = 7001")       # a paid order again
claim = "UPDATE orders SET status = 'shipping', version = version + 1 WHERE id = 7001 AND status = 'paid'"
cancel = "UPDATE orders SET status = 'canceled', version = version + 1 WHERE id = 7001 AND status IN ('created', 'paid')"
print("the warehouse claims it:", db.execute(claim).rowcount, "row, then the customer cancels:", db.execute(cancel).rowcount)
db.execute("UPDATE orders SET version = 2, status = 'paid' WHERE id = 7001")
print("the customer cancels:", db.execute(cancel).rowcount, "row, then the warehouse claims it:", db.execute(claim).rowcount)
