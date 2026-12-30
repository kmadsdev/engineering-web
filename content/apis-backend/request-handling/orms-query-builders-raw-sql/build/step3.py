# Step 3: say beforehand what you will need.   python3 step3.py
import step2
from step1 import Customer, Db, Order

class Session(step2.Session):
    def load(self, objects, name):               # one trip for all: SELECT ... WHERE id IN (...)
        if not objects:
            return objects
        ref = type(objects[0]).__dict__[name]
        ids = sorted({getattr(obj, ref.key) for obj in objects})
        self.select(ref.target(), f"WHERE id IN ({', '.join('?' * len(ids))})", *ids)
        return objects
    def orders_joined(self):                     # one trip in all: each row holds an order and its customer
        rows = self.db.run("SELECT o.id, o.customer_id, o.address, o.status, o.version, c.id, c.name, c.version "
                           "FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.status = 'open'")
        return [(self.make(Customer, row[5:]), self.make(Order, row[:5]))[1] for row in rows]

if __name__ == "__main__":
    def names(way, load):
        db = Db()
        page = [order.customer.name for order in load(Session(db))]
        print(f"{way:22} {len(db.log):3} statements, {len(page)} names")
        return page
    waiting = "WHERE status = 'open'"
    a = names("lazy", lambda s: s.select(Order, waiting))
    b = names("second statement, IN", lambda s: s.load(s.select(Order, waiting), "customer"))
    c = names("join", lambda s: s.orders_joined())
    assert a == b == c
