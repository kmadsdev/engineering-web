# Exercise 1: a list behind the dot, order.items.   python3 ex1.py
import step4
from step1 import Customer, Db, Order

class Item:
    table, columns = "items", ("id", "order_id", "sku")

class Many:                                      # like Ref, but the key lies in the other table
    def __init__(self, name, key, target):
        self.name, self.key, self.target = "_" + name, key, target
    def __get__(self, obj, owner=None):
        if self.name not in obj.__dict__:
            obj.__dict__[self.name] = obj.session.select(self.target(), f"WHERE {self.key} = ?", obj.id)
        return obj.__dict__[self.name]

Order.items = Many("items", "order_id", lambda: Item)

class Session(step4.Session):
    def load_items(self, orders):
        if not orders:                           # IN () is an error in PostgreSQL
            return
        marks = ", ".join("?" * len(orders))
        for order in orders:
            order._items = []                    # also for an order without items
        for item in self.select(Item, f"WHERE order_id IN ({marks}) ORDER BY id", *[order.id for order in orders]):
            self.seen[Order, item.order_id]._items.append(item)

if __name__ == "__main__":
    for eager in (False, True):
        db = Db()
        db.con.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, order_id INTEGER, sku TEXT)")
        db.con.executemany("INSERT INTO items (order_id, sku) VALUES (?, ?)", [(i // 3 + 1, f"SKU-{i}") for i in range(300)])
        session = Session(db)
        orders = session.select(Order, "WHERE status = 'open'")
        if eager:
            session.load(orders, "customer")
            session.load_items(orders)
        count = sum(len(order.items) for order in orders if order.customer.name)
        print("eager:" if eager else "lazy: ", len(db.log), "statements,", count, "items")
        assert (len(db.log), count) == ((3, 300) if eager else (201, 300))
