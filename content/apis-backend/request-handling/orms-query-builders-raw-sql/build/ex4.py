# Exercise 4: all 100 orders are packed. One by one, or in one statement?   python3 ex4.py
from step1 import Db, Order
from step4 import Session

db = Db()
session = Session(db)
orders = session.select(Order, "WHERE status = 'open'")
for order in orders:
    order.status = "packed"
session.commit()
print("one by one:", len(db.log), "statements")

db = Db()
session = Session(db)
order = session.get(Order, 17)
before = len(db.log)
db.run("UPDATE orders SET status = 'packed', version = version + 1 WHERE status = 'open'")
print("in one:", len(db.log) - before, "statement")
print("the object on the desk still says:", order.status)
