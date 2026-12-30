"""How much does a page cost that lies deep in the list? 1,000,000 orders of one shop in PostgreSQL 17, all in memory. Run: python3 depth.py"""
import re, statistics
import pg

pg.start("shared_buffers=1GB", "fsync=off", "autovacuum=off", "max_wal_size=4GB")
pg.sql("""INSERT INTO orders SELECT n, 817, timestamptz '2026-01-01 00:00Z' + (n / 3) * interval '20 s', 'paid', 12990, repeat('x', 150)
          FROM generate_series(1, 1000000) n;""")
pg.sql("VACUUM ANALYZE orders;")
live = pg.Session()
live.ask("SET TIME ZONE 'UTC'; SELECT count(*), sum(length(note)) FROM orders;")          # everything is in memory now
ORDER = "ORDER BY created_at DESC, id DESC LIMIT 100"
ALL = "SELECT * FROM orders WHERE shop_id = 817"


def explain(query):
    live.send("EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, SUMMARY ON) " + query)
    return live.answer()


def cost(query):
    """rows that the scan touched, blocks of 8 KiB, median time of 9 runs in ms"""
    plans = [explain(query) for _ in range(9)]
    scan = re.findall(r"(?:Index Only|Index|Seq|Bitmap Heap) Scan.*?actual rows=(\d+)", plans[0])
    removed = re.findall(r"Rows Removed by Filter: (\d+)", plans[0])
    blocks = int(re.search(r"Buffers: shared hit=(\d+)", plans[0])[1])
    times = [float(re.search(r"Execution Time: ([\d.]+)", p)[1]) for p in plans]
    return int(scan[0]) + sum(map(int, removed)), blocks, statistics.median(times), plans[0]


def key(offset):
    return live.ask(f"SELECT created_at, id FROM orders WHERE shop_id = 817 ORDER BY created_at DESC, id DESC LIMIT 1 OFFSET {offset - 1};").split("|")


print("              OFFSET                    keyset                 keyset written with OR")
print("skipped       rows  blocks      ms      rows  blocks     ms      rows  blocks      ms")
for offset in (100, 1_000, 10_000, 100_000, 500_000, 900_000):
    at, last = key(offset)
    a = cost(f"{ALL} {ORDER} OFFSET {offset};")
    b = cost(f"{ALL} AND (created_at, id) < ('{at}', {last}) {ORDER};")
    c = cost(f"{ALL} AND (created_at < '{at}' OR (created_at = '{at}' AND id < {last})) {ORDER};")
    print(f"{offset:>7,}  {a[0]:>9,} {a[1]:>7,} {a[2]:>7.2f} {b[0]:>9,} {b[1]:>7,} {b[2]:>6.2f} {c[0]:>9,} {c[1]:>7,} {c[2]:>7.2f}")
    assert b[0] == 100 and a[0] == offset + 100
    if offset == 100_000:
        keep, keep_at, keep_id = (a, b, c), at, last

names = "OFFSET 100000", "(created_at, id) < (..., ...)", "created_at < ... OR (created_at = ... AND id < ...)"
for name, plan in zip(names, keep):
    print("\n" + name)
    text = plan[3]
    for part in (r"(Index Scan Backward using \w+ on orders)", r"(Index Cond: .*?\)) (?=Filter|Buffers)", r"(Filter: .*?) (?=Rows Removed)", r"(Rows Removed by Filter: \d+)"):
        for hit in re.findall(part, text)[:1]:
            print("  " + hit.replace(" with time zone", "").replace("::timestamp", "").replace("::bigint", ""))
    print(f"  rows touched {plan[0]:,}, handed on 100")

skip = cost(f"SELECT o.* FROM (SELECT created_at, id FROM orders WHERE shop_id = 817 {ORDER} OFFSET 100000) k JOIN orders o USING (id);")
print(f"\nOFFSET 100000 that skips in the index alone: {skip[1]:,} blocks, {skip[2]:.2f} ms")
both = cost(f"{ALL} AND created_at <= '{keep_at}' AND (created_at < '{keep_at}' OR (created_at = '{keep_at}' AND id < {keep_id})) {ORDER};")
assert both[0] < 110
print(f"OR with created_at <= ... in front of it: {both[0]:,} rows, {both[1]:,} blocks, {both[2]:.2f} ms")
total = cost("SELECT count(*) FROM orders WHERE shop_id = 817;")
print(f"count(*) of all 1,000,000: {total[1]:,} blocks, {total[2]:.1f} ms")

walk = {}
walk["OFFSET"] = f"""DO $$ BEGIN FOR p IN 0..999 LOOP PERFORM * FROM orders WHERE shop_id = 817 {ORDER} OFFSET p * 100; END LOOP; END $$;"""
walk["keyset"] = f"""DO $$ DECLARE at timestamptz := 'infinity'; last bigint := 0; r record; BEGIN FOR p IN 0..999 LOOP
    FOR r IN {ALL} AND (created_at, id) < (at, last) {ORDER} LOOP at := r.created_at; last := r.id; END LOOP; END LOOP; END $$;"""
print("\n1,000 pages one after the other (100,000 orders)")
for name, block in walk.items():
    ms = live.ask("\\timing on\n" + block + "\n\\timing off")
    seconds = float(re.search(r"Time: ([\d.]+)", ms)[1]) / 1000
    print(f"  {name}: {seconds:.2f} s")
print("  rows touched with OFFSET:", f"{sum(p * 100 + 100 for p in range(1000)):,}")
size = pg.sql("SELECT pg_relation_size('orders') / 8192, pg_relation_size('orders_by_time') / 8192, (SELECT avg(pg_column_size(o.*))::int FROM (SELECT * FROM orders LIMIT 100) o);")[0]
print(f"table {int(size[0]):,} blocks, index {int(size[1]):,} blocks, a row {size[2]} bytes")
