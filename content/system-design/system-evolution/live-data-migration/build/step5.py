# Step 5: the whole move while the shop is open: follow, copy, compare, switch, and back again
import random, tempfile
from step1 import differ
from step2 import GUARD, batch
from step3 import open_store, write, follow

def place(db):                                               # a new order gets the next free number
    id = db.execute("SELECT max(id) + 1 FROM orders").fetchone()[0]
    db.execute("BEGIN")
    db.execute("INSERT INTO orders VALUES (?, 'placed', 1)", (id,))
    db.execute("INSERT INTO log (id, status, version) VALUES (?, 'placed', 1)", (id,))
    db.execute("COMMIT")

class Shop:
    def __init__(self, db):
        self.db, self.open, self.waiting, self.done, self.rng = db, True, 0, 0, random.Random(7)
    def tick(self):                                          # one customer: every fifth places an order
        self.waiting += 1
        while self.open and self.waiting:
            n = self.db.execute("SELECT max(id) FROM orders").fetchone()[0]
            place(self.db) if self.rng.random() < 0.2 else write(self.db, self.rng.randint(1, n), "changed")
            self.waiting, self.done = self.waiting - 1, self.done + 1

def switch(shop, source, target):
    shop.open = False                                        # 1. nobody may write
    for _ in range(3):
        shop.tick()                                          #    three customers come and wait
    follow(source, target)                                   # 2. carry over what's left
    assert differ(source, target) == []                      # 3. compare
    held, shop.db, shop.open = shop.waiting, target, True    # 4. the other store, and go
    shop.tick()
    return held

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        old, new = (open_store(f"{folder}/{name}.db") for name in ("old", "new"))
        old.executemany("INSERT INTO orders VALUES (?, 'shipped', 3)", [(i,) for i in range(1, 1001)])
        shop, last = Shop(old), 0
        while rows := batch(old, last):                      # copy and follow at the same time
            for _ in range(5):
                shop.tick()
            new.executemany(GUARD, rows)
            follow(old, new, limit=4)                        # the follower is a little slower than the shop
            last = rows[-1][0]
        print(f"copied up to order {last}, {shop.done} changes meanwhile, {len(differ(old, new))} orders still differ")
        print("switch to the new store:", switch(shop, old, new), "customers waited")
        for _ in range(200):
            shop.tick()
        print(f"200 changes later {len(differ(old, new))} orders are missing or old in the old store")
        follow(new, old)
        print("the way back is carried over:", len(differ(old, new)), "orders differ")
        print("switch back to the old store:", switch(shop, new, old), "customers waited")
        for _ in range(50):
            shop.tick()
        rows = old.execute("SELECT count(*), max(id) FROM orders").fetchone()
        print(f"{shop.done} changes in all, {rows[0]} orders, highest number {rows[1]}")
