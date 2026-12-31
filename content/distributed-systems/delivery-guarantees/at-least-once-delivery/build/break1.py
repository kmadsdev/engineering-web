# Break it: the flag gets a transaction of its own, once before the work and once after it.
from step5 import *

class FlagBefore(Flagged):
    def work(self, offset, order):
        if self.db.execute("INSERT INTO done VALUES (?) ON CONFLICT DO NOTHING", (f"order {order} placed",)).rowcount:
            self.here(order, "inside")
            self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")

class FlagAfter(Flagged):
    def work(self, offset, order):
        if not self.db.execute("SELECT 1 FROM done WHERE event = ?", (f"order {order} placed",)).fetchone():
            self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")
            self.here(order, "inside")
            self.db.execute("INSERT INTO done VALUES (?)", (f"order {order} placed",))

if __name__ == "__main__":
    main(globals(), lambda: test(FlagBefore, FlagAfter))
