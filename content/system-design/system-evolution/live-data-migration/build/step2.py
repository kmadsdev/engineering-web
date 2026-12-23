# Step 2: the shop keeps working while a batch is in the copier's hand
import random, sys
from step1 import PUT, store, row, change, differ

GUARD = PUT + " WHERE orders.version < excluded.version"     # only a newer row may replace a row

def batch(db, last, size=100):
    return db.execute("SELECT * FROM orders WHERE id > ? ORDER BY id LIMIT ?", (last, size)).fetchall()

def move(put, seed=1):
    old, new, rng, last = store(1000), store(), random.Random(seed), 0
    while rows := batch(old, last):                          # 1. Milan reads 100 rows ...
        for _ in range(5):                                   # 2. ... 5 orders change meanwhile ...
            change(old, new, rng.randint(1, 1000), "delivered")
        if last == 400:
            change(old, new, 413, "delivered")               #    ... and one of them is Bruno's
        new.executemany(put, rows)                           # 3. ... and he files what he read
        last = rows[-1][0]                                   # the bookmark: go on after this id
    return old, new

if __name__ == "__main__":
    old, new = move({"blind": PUT, "version": GUARD}[sys.argv[1]])
    wrong = differ(old, new)
    print(len(wrong), "orders differ:", wrong)
    print("order 413   old", row(old, 413)[1:], "  new", row(new, 413)[1:])
