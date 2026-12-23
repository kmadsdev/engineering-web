# Answers to exercises 2 and 3. Run: python3 answers.py delete | erase | nothing | guard
import sys
from step1 import store, row
from step2 import GUARD, batch

NOTHING = "INSERT INTO orders VALUES (?, ?, ?) ON CONFLICT (id) DO NOTHING"

def gone(erase):                                             # order 413 goes while its copy is in Milan's hand
    old, new = store(1000), store()
    rows = batch(old, 400)
    if erase:                                                # the row stays, empty and with a new version
        old.execute("UPDATE orders SET status = 'erased', version = version + 1 WHERE id = 413")
        new.execute(GUARD, row(old, 413))
    else:
        for db in (old, new):
            db.execute("DELETE FROM orders WHERE id = 413")
    new.executemany(GUARD, rows)
    print("old:", row(old, 413), "  new:", row(new, 413))

def follower(rule):                                          # the copy came first, now the log brings a change
    new = store()
    for r in [(413, "shipped", 3), (413, "delivered", 4)]:
        new.execute(rule, r)
    print("new:", row(new, 413))

{"delete": lambda: gone(False), "erase": lambda: gone(True),
 "nothing": lambda: follower(NOTHING), "guard": lambda: follower(GUARD)}[sys.argv[1]]()
