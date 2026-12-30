"""One report in three ways: for each country, the three customers who spent the most. Run it alone: python3 report.py"""
import statistics, time
from collections import defaultdict
from pg import SHOP, Server
server = Server("max_parallel_workers_per_gather=0", "jit=off")
server.script(SHOP)
db = server.connect(0.0005)

def objects():                                   # load what the classes offer, and compute in the program
    customers = {row[0]: row for row in db.run("SELECT id, name, country FROM customers WHERE id IN (SELECT customer_id FROM orders)")}
    spent = defaultdict(int)
    for order in db.run("SELECT id, customer_id, address, status, total_cents, version FROM orders"):
        spent[order[1]] += order[4]
    return best((customers[id][2], customers[id][1], total) for id, total in spent.items())

GROUPED = ("SELECT c.country, c.name, sum(o.total_cents)::int FROM orders o JOIN customers c ON c.id = o.customer_id "
           "GROUP BY c.id")
def grouped():                                   # what a simple builder can say: join and group
    return best(db.run(GROUPED))

def best(rows):
    lists = defaultdict(list)
    for country, name, total in rows: lists[country].append((-total, name))
    return [(country, name, -total) for country in sorted(lists) for total, name in sorted(lists[country])[:3]]

SQL = f"""SELECT country, name, total FROM (
  SELECT country, name, total, row_number() OVER (PARTITION BY country ORDER BY total DESC, name) AS place
  FROM ({GROUPED}) AS spent(country, name, total)) AS ranked
WHERE place <= 3 ORDER BY country, place"""
def windowed():
    return db.run(SQL)

assert objects() == grouped() == windowed() and len(windowed()) == 15
for name, way in (("objects, computed in the program", objects), ("GROUP BY, places in the program", grouped), ("one SQL statement", windowed)):
    times = []
    for _ in range(8):
        db.trips = db.received = 0
        start = time.perf_counter()
        way()
        times.append((time.perf_counter() - start) * 1000)
    print(f"{name:33} {db.trips} trips {db.received:10,} B {statistics.median(times[1:]):7.1f} ms")
print("--- the plan of the last one")
for (line,) in db.run("EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) " + SQL): print(line)
print("--- its first rows")
for row in windowed()[:4]: print(*row)
