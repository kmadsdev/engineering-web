# Break it: somebody climbs in through the window
import os, sys, tempfile
from step2 import NR, connect, create, load
from step1 import OverBudget

def through_the_window(db):                     # a price correction by a script that knows only the table of lines
    db.execute("UPDATE lines SET price = 420 WHERE order_id = ? AND price = 300", (NR,))

def through_the_root(db):                       # the same correction, as a method of the order would do it
    version, order = load(db)
    new = sum(420 if price == 300 else price for _, price in order._lines)
    if new > order.budget: raise OverBudget(f"{order.total} would become {new}, more than {order.budget}")
    db.execute("BEGIN IMMEDIATE")
    if db.execute("UPDATE orders SET version = version + 1 WHERE id = ? AND version = ?", (NR, version)).rowcount:
        through_the_window(db)
    db.execute("COMMIT")

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "shop.db"); create(path); db = connect(path)
    change = {"window": through_the_window, "root": through_the_root}[sys.argv[1] if len(sys.argv) > 1 else "window"]
    try: change(db)
    except OverBudget as why: print("refused:", why)
    version, order = load(db); db.close()
    print(f"version {version}, total {order.total} of {order.budget}")
