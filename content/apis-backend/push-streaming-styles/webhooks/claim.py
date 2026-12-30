"""Finding the next slip while 229,000 slips of one dead shop lie in front of it. Needs PostgreSQL 17.
Run: python3 claim.py      It makes its own database server in a temporary folder and removes it."""
import json, statistics
from pg import sql, start
SETUP = """
CREATE INDEX due ON deliveries (next_at) WHERE state = 'waiting';                 -- only for the simple question
-- a million slips that are done, with ids as they look in real life
INSERT INTO deliveries (event_id, endpoint_id, state, attempts, heard)
  SELECT 'evt_' || upper(substr(md5(n::text), 1, 8)) || n, 2 + n % 8999, 'delivered', 1, '200' FROM generate_series(1, 1000000) n;
SELECT pg_total_relation_size('deliveries') / 1000000.0;
-- shop 1 has been dead for six hours: 10.6 slips a second more than its ten connections could try
INSERT INTO deliveries (event_id, endpoint_id, next_at)
  SELECT 'evt_dead' || n, 1, now() - interval '6 hours' + n * interval '0.0943 s' FROM generate_series(1, 229000) n;
INSERT INTO deliveries (event_id, endpoint_id, next_at)
  SELECT 'evt_ok' || n, 2 + n % 8999, now() - n * interval '1 ms' FROM generate_series(1, 100) n;
INSERT INTO lanes SELECT e, CASE e WHEN 1 THEN 10 ELSE 0 END, (SELECT min(next_at) FROM deliveries d WHERE d.endpoint_id = e AND state = 'waiting') FROM generate_series(1, 9000) e;
VACUUM ANALYZE;"""
ONE_LINE = """SELECT id FROM deliveries WHERE state = 'waiting' AND next_at <= now() AND endpoint_id <> ALL ('{1}')
  ORDER BY next_at LIMIT 1 FOR UPDATE SKIP LOCKED"""
LANES = """WITH lane AS (SELECT endpoint_id FROM lanes WHERE open < 10 AND next_at <= now() ORDER BY next_at LIMIT 1 FOR UPDATE SKIP LOCKED)
  SELECT d.id FROM lane, LATERAL (SELECT id FROM deliveries WHERE state = 'waiting' AND endpoint_id = lane.endpoint_id AND next_at <= now() ORDER BY next_at LIMIT 1) d"""

def measure(query):
    text = "SET max_parallel_workers_per_gather = 0;\n" + f"EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) {query};\n\\echo =\n" * 11
    plans = [json.loads(part)[0] for part in sql(text).split("\n=") if part.strip()][1:]      # the first one warms up
    pages = plans[-1]["Plan"]["Shared Hit Blocks"] + plans[-1]["Plan"]["Shared Read Blocks"]
    return statistics.median(p["Execution Time"] for p in plans), pages

if __name__ == "__main__":
    start()
    print(f"a delivered slip takes {float(sql(SETUP)):.0f} bytes, table and indexes")
    print("the next slip of a healthy shop    middle of 10    pages of 8 KB")
    for name, query in (("one index by time, skip the full", ONE_LINE), ("first the shop, then its slip", LANES)):
        ms, pages = measure(query)
        print(f"{name:34}{ms:9.3f} ms{pages:14,}")
        if query is ONE_LINE: pace = 1000 / ms
    print(f"with the one index, one session finds {pace:.0f} slips a second")
    assert pace < 116
