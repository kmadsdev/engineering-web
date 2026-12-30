# Adding 5 million amounts in three column types. Run: python3 sum_bench.py (makes its own throwaway database)
import re, pg
pg.start("shared_buffers=1GB", "max_parallel_workers_per_gather=0", "jit=off", "fsync=off", "autovacuum=off")
N = 5_000_000
cols = {"bigint": "12990", "numeric(12,2)": "129.90", "double precision": "129.90"}
for i, (kind, value) in enumerate(cols.items()):
    pg.sql(f"CREATE UNLOGGED TABLE t{i} (v {kind}); INSERT INTO t{i} SELECT {value} FROM generate_series(1, {N}); VACUUM t{i};")

def ms(query):                                          # median of 7 runs, after 2 to warm up
    plan = lambda: "\n".join(r[0] for r in pg.sql(f"EXPLAIN (ANALYZE, TIMING OFF, FORMAT JSON) {query}"))
    return sorted([float(re.search(r'"Execution Time": ([\d.]+)', plan())[1]) for _ in range(9)][2:])[3]

print(f"{N:,} rows        count      sum   difference   MB per million rows   result of sum")
for i, kind in enumerate(cols):
    c, s = ms(f"SELECT count(*) FROM t{i}"), ms(f"SELECT sum(v) FROM t{i}")
    size = int(pg.sql(f"SELECT pg_relation_size('t{i}')")[0][0])
    print(f"{kind:17} {c:5.0f} ms {s:5.0f} ms {s - c:9.0f} ms {size / N:21.1f}   {pg.sql(f'SELECT sum(v) FROM t{i}')[0][0]}")
