# Step 3: the version number notices that somebody was faster
import sys
from step1 import OverBudget
from step2 import NR, load, report

def with_version(db, name, price, all_have_read):
    repeats = 0
    while True:
        version, order = load(db)
        if repeats == 0: all_have_read()
        try: order.add_line(name, price)
        except OverBudget as why: why.repeats = repeats; raise
        db.execute("BEGIN IMMEDIATE")           # root and line in one transaction, IMMEDIATE = with the lock from the start
        changed = db.execute("UPDATE orders SET version = version + 1 WHERE id = ? AND version = ?", (NR, version)).rowcount
        if changed == 1:                        # rowcount: how many rows fitted the condition
            db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
            db.execute("COMMIT")
            return repeats
        db.execute("ROLLBACK")                  # 0 rows: my copy is old. Read again, decide again
        repeats += 1

if __name__ == "__main__":
    report(with_version, int(sys.argv[1]) if len(sys.argv) > 1 else 2)
