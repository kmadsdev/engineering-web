# Step 2: the flag. The event's name is saved in the same transaction as the work.
from step1 import *

class Flagged(Service):
    def __init__(self, *args):
        super().__init__(*args)
        self.db.execute("CREATE TABLE IF NOT EXISTS done (event TEXT PRIMARY KEY)")

    def work(self, offset, order):
        self.db.execute("BEGIN IMMEDIATE")
        new = self.db.execute("INSERT INTO done VALUES (?) ON CONFLICT DO NOTHING", (f"order {order} placed",)).rowcount
        if new:                                      # 0 = the flag is already in the pot
            self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")
        self.here(order, "inside")
        self.db.execute("COMMIT")

def story():
    print("Flagged, killed between the two lines")
    print("  42 kettles, 2 orders, so 40 is right. The stock says", play(Flagged, "7001:between"))
    print("\nkilled at 7001 ...   Service   Flagged")
    for moment in ("before", "inside", "between", "after"):
        print(f"  {moment:17}{play(Service, '7001:' + moment, show=False):8}{play(Flagged, '7001:' + moment, show=False):10}")

if __name__ == "__main__":
    main(globals(), story)
