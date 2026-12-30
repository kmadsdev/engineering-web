# Step 1: rows become objects, and a dot becomes a statement.   python3 step1.py
import sqlite3

class Db:                                        # the stairs: every statement passes here and is counted
    def __init__(self, customers=100):
        self.con, self.log = sqlite3.connect(":memory:", isolation_level=None), []
        self.con.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, version INTEGER)")
        self.con.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, address TEXT, "
                         "status TEXT CHECK (status IN ('open', 'packed', 'cancelled')), version INTEGER)")
        for i in range(1, 101):                  # 100 orders that wait to be packed
            self.con.execute("INSERT INTO customers VALUES (?, ?, 1)", (i, f"Customer {i}"))
            self.con.execute("INSERT INTO orders VALUES (?, ?, 'Mill Lane 4', 'open', 3)", (i, (i - 1) % customers + 1))

    def run(self, sql, *values):
        self.log.append(sql)
        return self.con.execute(sql, values)

class Ref:                                       # the dot: reading order.customer calls __get__
    def __init__(self, key, target):
        self.key, self.target = key, target
    def __get__(self, obj, owner=None):
        return obj.session.get(self.target(), getattr(obj, self.key))

class Customer:
    table, columns = "customers", ("id", "name", "version")

class Order:
    table, columns = "orders", ("id", "customer_id", "address", "status", "version")
    customer = Ref("customer_id", lambda: Customer)

class Session:
    def __init__(self, db):
        self.db = db
    def make(self, cls, row):                    # one row in, one object out
        obj = cls()
        obj.session = self
        for name, value in zip(cls.columns, row):
            setattr(obj, name, value)
        return obj
    def select(self, cls, rest="", *values):
        sql = f"SELECT {', '.join(cls.columns)} FROM {cls.table} {rest}"
        return [self.make(cls, row) for row in self.db.run(sql, *values)]
    def get(self, cls, id):
        found = self.select(cls, "WHERE id = ?", id)
        return found[0] if found else None       # nobody there, or deleted meanwhile

if __name__ == "__main__":
    db = Db()
    orders = Session(db).select(Order, "WHERE status = 'open' ORDER BY id")
    print(len(db.log), "statement for", len(orders), "orders")
    page = [f"{order.id} {order.customer.name}" for order in orders]
    print(len(db.log), "statements for the page:", page[0], "...", page[-1])
    for sql in db.log[:3]:
        print("  ", sql)
    assert len(db.log) == 1 + 100
