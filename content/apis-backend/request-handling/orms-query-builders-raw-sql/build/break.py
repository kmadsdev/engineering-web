# Break it: two people change order 17, and three ways to save.   python3 break.py
from step1 import Db, Order
from step4 import Session, Stale

class SaveAll(Session):                          # writes every column back, as it was when loaded
    def write(self, obj, changed):
        self.db.run("UPDATE orders SET customer_id = ?, address = ?, status = ? WHERE id = ?",
                    obj.customer_id, obj.address, obj.status, obj.id)

class SaveChanged(Session):                      # writes only what changed
    def write(self, obj, changed):
        sets = ", ".join(f"{name} = ?" for name in changed)
        self.db.run(f"UPDATE orders SET {sets} WHERE id = ?", *changed.values(), obj.id)

results = []
for other, what in (("address = 'Harbor 9'", "a new address"), ("status = 'cancelled'", "a cancellation")):
    print(f"the customer sends {what} while we pack:")
    for name, cls in (("all columns", SaveAll), ("changed columns", SaveChanged), ("with version", Session)):
        db = Db()
        session = cls(db)
        order = session.get(Order, 17)
        db.con.execute(f"UPDATE orders SET {other}, version = version + 1 WHERE id = 17")
        order.status = "packed"
        try:
            session.commit()
            told = "nobody is told"
        except Stale:
            told = "we are told"
        row = db.con.execute("SELECT address, status FROM orders WHERE id = 17").fetchone()
        kept = other.split("'")[1] in row
        print(f"  {name:16} {row[0]:12} {row[1]:10} {'kept' if kept else 'LOST'}, {told}")
        results.append(kept)
assert results == [False, True, True, False, False, True]
