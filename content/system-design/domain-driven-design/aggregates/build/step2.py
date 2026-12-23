# Step 2: the order lies in a database, and many buyers come at once
import os, sqlite3, sys, tempfile, threading
from step1 import CLUB, Order, OverBudget

NR = 8414126

def connect(path):
    return sqlite3.connect(path, timeout=30, isolation_level=None)     # no hidden transactions

def create(path):
    db = connect(path)
    db.executescript("""CREATE TABLE orders (id INTEGER PRIMARY KEY, version INTEGER NOT NULL, budget INTEGER NOT NULL);
                        CREATE TABLE lines (order_id INTEGER NOT NULL REFERENCES orders, name TEXT NOT NULL, price INTEGER NOT NULL);""")
    db.execute("INSERT INTO orders VALUES (?, 7, 2000)", (NR,))
    db.executemany("INSERT INTO lines VALUES (?, ?, ?)", [(NR, *line) for line in CLUB])
    db.close()

def load(db):                                   # the whole aggregate, and the version it had
    version, budget = db.execute("SELECT version, budget FROM orders WHERE id = ?", (NR,)).fetchone()
    lines = db.execute("SELECT name, price FROM lines WHERE order_id = ?", (NR,)).fetchall()
    return version, Order(NR, budget, lines)

def careless(db, name, price, all_have_read):
    version, order = load(db)
    all_have_read()                             # every buyer has read before the first one writes
    order.add_line(name, price)                 # the rule looks at MY copy
    db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
    return 0                                    # nobody told me to repeat

def round_of(buy, buyers, price=400):
    """All buyers at once, each with a thread and a connection of its own. Returns saved, refused, repeats, total."""
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "shop.db")
        create(path)
        gate, results = threading.Barrier(buyers), []
        def buyer(i):
            db = connect(path)
            try: results.append(("saved", buy(db, f"line of buyer {i}", price, gate.wait)))
            except OverBudget as why: results.append(("refused", getattr(why, "repeats", 0)))
            finally: db.close()
        threads = [threading.Thread(target=buyer, args=(i,)) for i in range(buyers)]
        for t in threads: t.start()
        for t in threads: t.join()
        assert len(results) == buyers
        saved = sum(kind == "saved" for kind, _ in results)
        db = connect(path); total = load(db)[1].total; db.close()
        return saved, buyers - saved, sum(n for _, n in results), total

def report(buy, buyers, rounds=10):
    broken = 0
    for _ in range(rounds):
        saved, refused, repeats, total = round_of(buy, buyers)
        broken += total > 2000
    print(f"{buy.__name__}: {buyers} buyers at once, last round: {saved} saved, {refused} refused, {repeats} repeats, total {total}")
    print(f"rule broken in {broken} of {rounds} rounds")

if __name__ == "__main__":
    report(careless, int(sys.argv[1]) if len(sys.argv) > 1 else 2)
