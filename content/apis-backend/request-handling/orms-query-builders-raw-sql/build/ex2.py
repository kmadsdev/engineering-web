# Exercise 2: the first dot fetches for all.   python3 ex2.py
import step4
from step1 import Customer, Db, Order

class Session(step4.Session):
    def select(self, cls, rest="", *values):
        found = super().select(cls, rest, *values)
        for obj in found:
            obj.__dict__.setdefault("peers", found)      # who came with me?
        return found

class PeerRef:
    def __init__(self, key, target):
        self.key, self.target = key, target
    def __get__(self, obj, owner=None):
        if (self.target(), getattr(obj, self.key)) not in obj.session.seen:
            obj.session.load(obj.peers, "customer")      # one trip for the whole group
        return obj.session.get(self.target(), getattr(obj, self.key))

Order.customer = PeerRef("customer_id", lambda: Customer)

if __name__ == "__main__":
    db = Db()
    names = [order.customer.name for order in Session(db).select(Order, "WHERE status = 'open'")]
    print(len(db.log), "statements,", len(names), "names")
    db = Db()
    session = Session(db)
    for id in range(1, 101):                             # loaded one by one: nobody has peers
        session.get(Order, id).customer.name
    print(len(db.log), "statements when each order was loaded alone")
    assert len(db.log) == 200
