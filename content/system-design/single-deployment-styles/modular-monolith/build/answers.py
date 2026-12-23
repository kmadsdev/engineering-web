# Answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import os, shutil, sqlite3, sys, tempfile
import check
from shop import open_house, orders, shipping

HERE = os.path.dirname(os.path.abspath(__file__))

def one():
    """orders may no longer ask shipping"""
    rules = {**check.MAY_ASK, "orders": {"stock"}}
    check.report(check.crossings(HERE, rules))

def two():
    """old crossings are on a list. New ones fail, and so do lines of the list that nobody needs any more"""
    rules = {**check.MAY_ASK, "orders": set()}
    now = {(path, me, other, what) for path, _, _, me, other, what in check.crossings(HERE, rules)}      # no line numbers: they move
    old = {("shop/orders/__init__.py", "orders", "stock", "shop.stock"),
           ("shop/orders/inside.py", "orders", "stock", "stock.items")}
    for word, some in (("known", now & old), ("NEW", now - old), ("GONE, cross it off", old - now)):
        for path, me, other, what in sorted(some):
            print(f"{word}: {path}: {me} -> {what}")
    print("fails" if now != old else "passes")

def three():
    """a cycle in the rules, found by walking until a room comes up twice"""
    def cycle(rules):
        def walk(room, way):
            if room in way:
                return way[way.index(room):] + [room]
            for other in sorted(rules[room]):
                found = walk(other, way + [room])
                if found:
                    return found
        for room in sorted(rules):
            found = walk(room, [])
            if found:
                return found
    print("today:", cycle(check.MAY_ASK))
    print("shipping asks orders for the address:", " -> ".join(cycle({**check.MAY_ASK, "shipping": {"orders"}})))

def four():
    """what the round can't see, and a guard that stands at the wardrobe itself"""
    with tempfile.TemporaryDirectory() as folder:
        shutil.copytree(os.path.join(HERE, "shop"), os.path.join(folder, "shop"), ignore=shutil.ignore_patterns("__pycache__"))
        with open(os.path.join(folder, "shop", "shipping", "inside.py"), "a") as f:
            f.write('\ndef sneaky(db):\n    return db.execute("SELECT count(*) FROM " + "st" + "ock.items").fetchone()\n')
        check.report(check.crossings(folder))
        db = open_house(folder)
        def guard(action, a, b, room, trigger):                    # SQLite asks this before it runs a statement
            foreign = action in (sqlite3.SQLITE_READ, sqlite3.SQLITE_UPDATE, sqlite3.SQLITE_INSERT, sqlite3.SQLITE_DELETE) and room not in ("shipping", None)
            return sqlite3.SQLITE_DENY if foreign else sqlite3.SQLITE_OK
        db.set_authorizer(guard)
        print("own table:", shipping.parcels(db))
        try:
            db.execute("SELECT pieces FROM " + "st" + "ock.items").fetchone()
        except sqlite3.DatabaseError as error:
            print("foreign table:", error)
        db.close()

if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
