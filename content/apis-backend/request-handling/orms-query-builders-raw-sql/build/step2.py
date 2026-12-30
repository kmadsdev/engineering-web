# Step 2: the session remembers what it has loaded.   python3 step2.py
import step1
from step1 import Customer, Db, Order

class Session(step1.Session):
    def __init__(self, db):
        super().__init__(db)
        self.seen = {}                           # the identity map: (class, id) -> the one object
    def make(self, cls, row):
        key = (cls, row[0])
        if key not in self.seen:                 # known already: the object stays, the new row is dropped
            self.seen[key] = super().make(cls, row)
        return self.seen[key]
    def get(self, cls, id):
        return self.seen.get((cls, id)) or super().get(cls, id)

if __name__ == "__main__":
    db = Db()
    session = Session(db)
    a, b = session.get(Order, 17), session.get(Order, 17)
    print("same object:", a is b, "with", len(db.log), "statement")
    for customers in (100, 40, 1):
        db = Db(customers)
        for order in Session(db).select(Order, "WHERE status = 'open'"):
            order.customer.name
        print(f"100 orders of {customers:3} customers: {len(db.log):3} statements")
        assert len(db.log) == 1 + customers
