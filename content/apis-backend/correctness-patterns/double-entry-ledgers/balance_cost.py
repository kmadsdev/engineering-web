"""What it costs to add up a balance from n entries, against a stored one. Run: python3 balance_cost.py (about 30 s)"""
import statistics
import pg

SIZES = {1000: 1_000, 1001: 10_000, 1002: 100_000, 1003: 1_000_000}
pg.start("fsync=off", "shared_buffers=1GB", "max_parallel_workers_per_gather=0", "max_wal_size=8GB", "autovacuum=off", "jit=off")
pg.sql("""ALTER TABLE entry DISABLE TRIGGER ALL;
          INSERT INTO account SELECT i, 'a' || i, 'EUR' FROM generate_series(1, 1999) i;""")
parts = " UNION ALL ".join(f"SELECT {a} AS account FROM generate_series(1, {n})" for a, n in SIZES.items())
pg.sql(f"""SELECT setseed(0.5);
           INSERT INTO entry SELECT row_number() OVER (), 1, account, 'EUR', -407
           FROM (SELECT account FROM ({parts} UNION ALL SELECT 1 FROM generate_series(1, 2000000)) x ORDER BY random()) y;
           UPDATE account a SET balance = coalesce((SELECT sum(amount) FROM entry WHERE account_id = a.id), 0) WHERE id >= 1000;""")
pg.sql("VACUUM ANALYZE")


def milliseconds(query):
    runs = [float(pg.sql("EXPLAIN (ANALYZE, TIMING OFF) " + query)[-1][0].split()[2]) for _ in range(7)]
    return statistics.median(runs[2:])                      # the first two fill the memory


def series():
    return [milliseconds(f"SELECT sum(amount) FROM entry WHERE account_id = {a}") for a in SIZES]


plain = series()
pg.sql("CREATE INDEX covering ON entry (account_id) INCLUDE (amount);")
pg.sql("VACUUM ANALYZE entry")
covering = series()
stored = [milliseconds(f"SELECT balance FROM account WHERE id = {a}") for a in SIZES]
print(f"{'entries':>9}{'sum, ms':>11}{'covering, ms':>14}{'stored, ms':>12}")
for (n, a, b, c) in zip(SIZES.values(), plain, covering, stored):
    print(f"{n:>9}{a:>11.2f}{b:>14.2f}{c:>12.3f}")
size = int(pg.sql("SELECT pg_relation_size('covering')")[0][0]) / sum((*SIZES.values(), 2_000_000))
print(f"the covering index takes {size:.1f} bytes per entry")
