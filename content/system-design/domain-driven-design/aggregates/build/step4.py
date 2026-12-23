# Step 4: a lock lets only one buyer read at a time
import sys
from step2 import NR, load, report

def with_lock(db, name, price, all_are_here):
    all_are_here()
    db.execute("BEGIN IMMEDIATE")               # SQLite locks the whole file. PostgreSQL: SELECT ... FOR UPDATE locks one row
    try:
        version, order = load(db)               # read AFTER the lock, so the copy can't get old
        order.add_line(name, price)
        db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
        db.execute("UPDATE orders SET version = version + 1 WHERE id = ?", (NR,))
        db.execute("COMMIT")
    except BaseException:
        db.execute("ROLLBACK"); raise
    return 0

if __name__ == "__main__":
    report(with_lock, int(sys.argv[1]) if len(sys.argv) > 1 else 2)
