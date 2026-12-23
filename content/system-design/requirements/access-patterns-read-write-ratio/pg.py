"""What PostgreSQL 17 does with the page's questions. Makes its own throwaway server.
python3 pg.py plans | row | stats | shift      (pages and bytes)
python3 pg.py indexes                          (a measurement, run it alone)"""
import json, os, re, shutil, subprocess, sys, tempfile
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
ORDERS = """CREATE TABLE orders (order_id bigint {pk}, customer_id bigint NOT NULL, created_at timestamptz NOT NULL,
  total_cents bigint NOT NULL, status smallint NOT NULL, currency char(3) NOT NULL);
INSERT INTO orders SELECT i, 1 + (i * 7919) % 20000, timestamptz '2026-12-21 00:00+00' + i * interval '86.4 ms',
  500 + (i * 104729) % 49500, 4, 'BRL' FROM generate_series(1::bigint, {n}) i; VACUUM (FREEZE, ANALYZE) orders;"""
LAST20 = "SELECT order_id, total_cents FROM orders WHERE customer_id = 4711 ORDER BY created_at DESC LIMIT 20"

def sql(text, *flags):
    r = subprocess.run([BIN + "/psql", "-U", "ada", "-h", D, "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1", *flags, "postgres"], input=text, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    return r.stdout.strip()

def explain(query):                             # pages that the plan touched, and its scan
    out = json.loads(sql("SET max_parallel_workers_per_gather = 0; SET enable_indexonlyscan = off; SET enable_bitmapscan = off;"
                         f"SELECT 1 FROM ({query}) q; EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) {query};").split("\n", 1)[1].lstrip("1\n"))[0]["Plan"]
    node = out
    while "Plans" in node: node = node["Plans"][0]
    return out["Shared Hit Blocks"] + out["Shared Read Blocks"], node["Node Type"], node.get("Rows Removed by Filter", 0)

def plans():
    sql(ORDERS.format(pk="PRIMARY KEY", n=1000000))
    print("table:", sql("SELECT relpages FROM pg_class WHERE relname = 'orders'"), "pages, 1,000,000 orders, 20,000 customers, 50 orders each")
    print(f"{'the last 20 orders of customer 4711':38}{'pages':>7}{'rows thrown away':>19}  scan")
    def show(title):
        n, scan, gone = explain(LAST20); print(f"{title:38}{n:7,}{gone:19,}  {scan}")
    show("1  sorted by arrival, no index")
    sql("CREATE INDEX by_customer ON orders (customer_id, created_at);"); show("2  sorted by arrival, with an index")
    print("   levels of the index:", 1 + int(sql("CREATE EXTENSION pageinspect; SELECT level FROM bt_metap('by_customer')")))
    sql("CLUSTER orders USING by_customer; VACUUM ANALYZE orders;"); show("3  sorted by customer, with an index")
    one = "SELECT total_cents FROM orders WHERE order_id = 500000"
    print("one order by its number:", explain(one)[0], "pages. All orders counted:", f"{explain('SELECT count(*) FROM orders')[0]:,}", "pages")

def row():
    sql(ORDERS.format(pk="PRIMARY KEY", n=1000000) + "CREATE INDEX by_customer ON orders (customer_id, created_at); CREATE EXTENSION pageinspect;")
    ctid = sql("SELECT ctid FROM orders WHERE customer_id = 4711 ORDER BY created_at DESC LIMIT 1"); page = int(re.findall(r"\d+", ctid)[0]); item = int(re.findall(r"\d+", ctid)[1])
    print("row", ctid, "=", sql(f"SELECT * FROM orders WHERE ctid = '{ctid}'"))
    print("in the table:", sql(f"SELECT lp_off || ' ' || lp_len || ' ' || t_hoff || ' ' || encode(t_data, 'hex') FROM heap_page_items(get_raw_page('orders', {page})) WHERE lp = {item}"))
    print("page header:", sql(f"SELECT lower || ' ' || upper || ' ' || pagesize FROM page_header(get_raw_page('orders', {page}))"), "| rows on it:", sql(f"SELECT count(*) FROM heap_page_items(get_raw_page('orders', {page}))"))
    print("in the index:", sql(f"SELECT blk || ' ' || i.itemoffset || ' ' || i.ctid || ' ' || i.itemlen || ' ' || i.data FROM generate_series(1, (SELECT relpages - 1 FROM pg_class WHERE relname = 'by_customer')) blk, bt_page_stats('by_customer', blk) s, bt_page_items('by_customer', blk) i WHERE s.type = 'l' AND i.ctid = '{ctid}' AND i.itemoffset > 0"))

def stats():
    sql("CREATE EXTENSION pg_stat_statements;" + ORDERS.format(pk="PRIMARY KEY", n=1000000) + "CREATE INDEX by_customer ON orders (customer_id, created_at);")
    calls = ["SET max_parallel_workers_per_gather = 0; SET enable_indexonlyscan = off; SET enable_bitmapscan = off;", LAST20 + ";", "SELECT count(*) FROM orders;", "SELECT pg_stat_statements_reset();"]
    calls += [LAST20.replace("4711", str(c)) + ";" for c in range(1, 201)]
    calls += [f"SELECT total_cents FROM orders WHERE order_id = {i};" for i in range(1, 900001, 1000)] + ["SELECT count(*) FROM orders;"]
    sql("\n".join(calls))
    print(sql("""SELECT calls, rows, shared_blks_hit + shared_blks_read AS pages, round(rows::numeric / calls, 1) AS rows_per_call,
      round((shared_blks_hit + shared_blks_read)::numeric / calls, 1) AS pages_per_call, left(regexp_replace(query, '\\s+', ' ', 'g'), 52) AS query
      FROM pg_stat_statements WHERE query LIKE 'SELECT%orders%' ORDER BY pages DESC""", "-P", "tuples_only=off", "-P", "footer=off", "-P", "format=aligned"))

def shift():
    print(f"{'100,000 customers, each seen once':44}{'log per change':>15}{'in-page changes':>17}")
    for title, fill, extra in (("half-empty pages, no index on last_seen", 50, ""), ("half-empty pages, index on last_seen", 50, "CREATE INDEX seen ON customers (last_seen);"),
                               ("full pages, no index on last_seen", 100, ""), ("full pages, index on last_seen", 100, "CREATE INDEX seen ON customers (last_seen);")):
        sql(f"""DROP TABLE IF EXISTS customers; CREATE TABLE customers (customer_id bigint PRIMARY KEY, name text, last_seen timestamptz) WITH (fillfactor = {fill}, autovacuum_enabled = off);
          INSERT INTO customers SELECT i, 'customer ' || i, '2026-12-21' FROM generate_series(1, 100000) i; VACUUM ANALYZE customers;""" + extra + "CHECKPOINT;")
        lsn = sql("SELECT pg_current_wal_insert_lsn()")
        sql("DO $$ BEGIN FOR i IN 1..100000 LOOP UPDATE customers SET last_seen = timestamptz '2026-12-22' + i * interval '1 ms' WHERE customer_id = 1 + (i * 7919) % 100000; END LOOP; END $$;")
        bytes_ = int(sql(f"SELECT (pg_current_wal_insert_lsn() - '{lsn}')::bigint")) / 1e5
        hot = sql("SELECT pg_stat_force_next_flush(); SELECT n_tup_hot_upd FROM pg_stat_user_tables WHERE relname = 'customers'").split()[-1]
        print(f"{title:44}{bytes_:13.0f} B{int(hot):17,}")

def indexes():
    asks = {"one order by its number": "SELECT * FROM orders WHERE order_id = 150000", "the last 20 of a customer": LAST20,
            "the 20 newest": "SELECT * FROM orders ORDER BY created_at DESC LIMIT 20", "the 20 most expensive": "SELECT * FROM orders ORDER BY total_cents DESC LIMIT 20"}
    idx = ["", "(order_id)", "(customer_id, created_at)", "(created_at)", "(total_cents)", "(status, order_id)", "(currency, order_id)"]
    print("indexes   log per order   time per order   pages for " + str(len(asks)) + " questions   the newest index")
    for n in range(len(idx)):
        sql("DROP TABLE IF EXISTS orders;" + ORDERS.format(pk="", n=200000) + "".join(f"CREATE INDEX i{k} ON orders {idx[k]};" for k in range(1, n + 1)) + "VACUUM ANALYZE orders;")
        p = sum(explain(q)[0] for q in asks.values())
        best = []
        for turn in range(3):
            sql("CHECKPOINT;")
            a = 200001 + turn * 50000
            wal, us = sql(f"""CREATE TEMP TABLE t (l pg_lsn, c timestamptz); INSERT INTO t VALUES (pg_current_wal_insert_lsn(), clock_timestamp());
              DO $$ BEGIN FOR i IN {a}..{a + 49999} LOOP INSERT INTO orders VALUES (i, 1 + (i::bigint * 7919) % 20000, timestamptz '2026-12-21 00:00+00' + i * interval '86.4 ms', 500 + (i::bigint * 104729) % 49500, 4, 'BRL'); END LOOP; END $$;
              SELECT ((pg_current_wal_insert_lsn() - l) / 50000)::int || ' ' || extract(epoch FROM clock_timestamp() - c) * 1e6 / 50000 FROM t;""").split()
            best.append((float(us), int(wal)))
        us, wal = sorted(best)[1][0], round(sum(w for _, w in best) / 3)       # median time, average log
        print(f"{n:7}{wal:13} B{us:14.1f} µs{p:22,}     {idx[n] or '-'}", flush=True)

if __name__ == "__main__":
    D = tempfile.mkdtemp(prefix="pg", dir="/tmp")
    quiet = dict(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    subprocess.run([BIN + "/initdb", "-D", D + "/data", "-U", "ada", "--no-sync", "-E", "UTF8", "--locale=C"], **quiet)
    try:
        subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-w", "-l", D + "/log", "-o", f"-c listen_addresses='' -k {D} -c shared_buffers=512MB -c max_wal_size=8GB -c timezone=UTC -c autovacuum=off -c full_page_writes=off -c shared_preload_libraries=pg_stat_statements", "start"], **quiet)
        globals()[sys.argv[1]]()
    finally:
        subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-w", "-m", "immediate", "stop"], stdout=subprocess.DEVNULL)
        shutil.rmtree(D, ignore_errors=True)
