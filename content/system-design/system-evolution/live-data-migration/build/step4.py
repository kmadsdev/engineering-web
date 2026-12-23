# Step 4: compare range by range, look closer only where two sums differ, and repair
import hashlib
from step1 import PUT, row, differ
from step2 import GUARD, move

def number(r):                                               # one number for one row, made from every letter in it
    return int.from_bytes(hashlib.sha256(repr(r).encode()).digest()[:8], "big")

def total(db, lo, hi):                                       # one drawer: how many rows, and all their numbers added up
    rows = db.execute("SELECT * FROM orders WHERE id BETWEEN ? AND ?", (lo, hi)).fetchall()
    return len(rows), f"{sum(map(number, rows)) % 2**64:016x}"

def compare(old, new, lo, hi, seen, parts=10):
    a, b = total(old, lo, hi), total(new, lo, hi)
    seen.append((lo, hi, a, b))
    if a == b:
        return []
    if hi - lo < parts:                                      # small enough: row by row
        return [id for id in range(lo, hi + 1) if row(old, id) != row(new, id)]
    step = (hi - lo + 1) // parts
    return [id for x in range(lo, hi, step) for id in compare(old, new, x, x + step - 1, seen, parts)]

if __name__ == "__main__":
    old, new = move(PUT)                                     # the blind copy of step 2
    seen = []
    wrong = compare(old, new, 1, 1000, seen)
    for lo, hi, a, b in seen[:7]:
        print(f"{lo:4} to {hi:4}   old {a[0]:4} rows {a[1]}   new {b[0]:4} rows {b[1]}   {'same' if a == b else 'DIFFERENT'}")
    print("...")
    print(len(seen), "pairs of sums for 1,000 orders found", wrong)
    assert wrong == differ(old, new)
    new.executemany(GUARD, [row(old, id) for id in wrong])
    print("after the repair:", len(compare(old, new, 1, 1000, [])), "differ")
