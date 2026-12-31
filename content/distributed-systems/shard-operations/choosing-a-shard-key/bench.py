# What does a shard query cost that finds nothing? 16 SQLite files, 1.6 million orders by shop. Run: python3 bench.py
import os
import random
import sqlite3
import tempfile
import time

SHARDS, ROWS, SHOPS, BUYERS = 16, 100_000, 800, 160_000


def percentile(times, p):
    return sorted(times)[int(len(times) * p)] / 1000


with tempfile.TemporaryDirectory() as folder:
    dbs, dice = [], random.Random(1)
    for s in range(SHARDS):                                      # shop and shard: shop % 16
        db = sqlite3.connect(os.path.join(folder, f"{s}.db"))
        db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, shop INT, buyer INT, total INT, note TEXT)")
        db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)",
                       ((i * SHARDS + s, dice.randrange(SHOPS) * SHARDS + s, dice.randrange(BUYERS), i, "x" * 200) for i in range(ROWS)))
        db.execute("CREATE INDEX by_shop ON orders (shop, id)")
        db.execute("CREATE INDEX by_buyer ON orders (buyer, id)")
        db.commit()
        dbs.append(db)
    ONE = "SELECT * FROM orders WHERE id = ?"
    LIST = "SELECT * FROM orders WHERE shop = ? ORDER BY id DESC LIMIT 20"
    MINE = "SELECT * FROM orders WHERE buyer = ? ORDER BY id DESC LIMIT 20"

    def clock(sql, value, where):
        start = time.perf_counter_ns()
        rows = [r for s in where for r in dbs[s].execute(sql, (value,)).fetchall()]
        return time.perf_counter_ns() - start, len(rows)

    every, kinds = range(SHARDS), {k: ([], []) for k in ("one order, right shard", "one order, wrong shard", "one order, all 16",
                                                          "list of a shop, right shard", "orders of a buyer, all 16",
                                                          "control: right, one long read", "control: wrong, one long read")}
    for round_ in range(20_000):                                 # the kinds take turns
        i, shop, buyer = dice.randrange(ROWS * SHARDS), dice.randrange(SHOPS * SHARDS), dice.randrange(BUYERS)
        for kind, sql, value, where in (("one order, right shard", ONE, i, [i % SHARDS]), ("one order, wrong shard", ONE, i, [(i + 1) % SHARDS]),
                                        ("one order, all 16", ONE, i, every), ("list of a shop, right shard", LIST, shop, [shop % SHARDS]),
                                        ("orders of a buyer, all 16", MINE, buyer, every)):
            ns, found = clock(sql, value, where)
            kinds[kind][0].append(ns)
            kinds[kind][1].append(found)
    for db in dbs:                                               # control: one read transaction around everything
        db.execute("BEGIN")
        db.execute(ONE, (0,)).fetchall()
    for round_ in range(20_000):
        i = dice.randrange(ROWS * SHARDS)
        for kind, s in (("control: right, one long read", i % SHARDS), ("control: wrong, one long read", (i + 1) % SHARDS)):
            ns, found = clock(ONE, i, [s])
            kinds[kind][0].append(ns)
            kinds[kind][1].append(found)
    print(f"{'':30}{'rows found':>10}{'median us':>11}{'p99 us':>9}")
    for kind, (times, found) in kinds.items():
        print(f"{kind:30}{sum(found) / len(found):10.1f}{percentile(times, .5):11.1f}{percentile(times, .99):9.1f}")
