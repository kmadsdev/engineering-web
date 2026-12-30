"""What it costs to turn 10,000 rows into objects, with the sessions of build/. Run it alone: python3 hydrate.py"""
import gc, os, statistics, sys, time, tracemalloc
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import step1, step4
db = step1.Db()
db.con.executemany("INSERT INTO orders VALUES (?, 1, ?, 'packed', 3)", ((i, f"Mill Lane {i}") for i in range(101, 10001)))
SQL = "SELECT id, customer_id, address, status, version FROM orders"
ways = {"rows as they come": lambda: db.con.execute(SQL).fetchall(),
        "plain objects (step 1)": lambda: step1.Session(db).select(step1.Order),
        "with map and photo (step 4)": lambda: step4.Session(db).select(step1.Order)}
for name, way in ways.items():
    times = []
    for _ in range(12):
        start = time.perf_counter()
        kept = way()
        times.append(time.perf_counter() - start)
        del kept
        gc.collect()
    tracemalloc.start()
    kept = way()
    size = tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    assert len(kept) == 10000
    print(f"{name:28} {statistics.median(times) * 1e6 / 10000:5.2f} us and {size / 10000:4.0f} B for each row")
    del kept
