"""The list "my orders" and what each cure costs, on PostgreSQL 17. Makes its own throwaway server.
python3 pg.py rows | late          (one order in all its shapes, a number that commits late)
python3 pg.py all                  (the three measurements, run it alone: about a minute and a half)"""
import glob, os, shutil, signal, subprocess, sys, tempfile
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
N = 400_000                                                     # orders, 20 for each of 20,000 customers
TABLES = """
CREATE TABLE product_texts (product_id bigint, lang char(2), name text, PRIMARY KEY (product_id, lang));
CREATE TABLE pictures  (picture_id bigint PRIMARY KEY, file text);
CREATE TABLE products  (product_id bigint PRIMARY KEY, picture_id bigint, stock integer);
CREATE TABLE addresses (address_id bigint PRIMARY KEY, city text);
CREATE TABLE carriers  (carrier_id smallint PRIMARY KEY, name text);
CREATE TABLE orders    (order_id bigint PRIMARY KEY, customer_id bigint, address_id bigint, created_at timestamptz, total_cents bigint, status text);
CREATE TABLE order_lines (order_id bigint, line smallint, product_id bigint, price_cents bigint, PRIMARY KEY (order_id, line));
CREATE TABLE payments  (order_id bigint PRIMARY KEY, state text);
CREATE TABLE shipments (order_id bigint PRIMARY KEY, carrier_id smallint, tracking text);
CREATE TABLE returns   (order_id bigint, line smallint, state text, PRIMARY KEY (order_id, line));
CREATE TABLE events    (seq bigserial PRIMARY KEY, order_id bigint, version integer, kind text, facts jsonb);
CREATE TABLE my_orders (customer_id bigint, order_id bigint, version integer, card jsonb, PRIMARY KEY (customer_id, order_id));
CREATE TABLE checkpoint (board text PRIMARY KEY, seq bigint);"""
FILL = f"""
INSERT INTO pictures SELECT i, 'p/' || md5(i::text) || '.jpg' FROM generate_series(1, 50000) i;
INSERT INTO products SELECT i, i, 1000000 FROM generate_series(1, 50000) i;
INSERT INTO product_texts SELECT i, l, 'product ' || l || ' ' || i FROM generate_series(1, 50000) i, unnest(ARRAY['en','pt']) l;
INSERT INTO addresses SELECT i, 'city ' || i % 900 FROM generate_series(1, 20000) i;
INSERT INTO carriers SELECT i, 'carrier ' || i FROM generate_series(1, 8) i;
INSERT INTO orders SELECT i, 1 + (i::bigint * 7919) % 20000, 1 + (i::bigint * 7919) % 20000, timestamptz '2026-01-01 00:00+00' + i * interval '75 s', 5000 + i % 5000, 'delivered' FROM generate_series(1, {N}) i;
INSERT INTO order_lines SELECT o, l, 1 + (o::bigint * 31 + l * 17) % 50000, 1000 + l FROM generate_series(1, {N}) o, generate_series(1, 3) l;
INSERT INTO payments SELECT i, 'paid' FROM generate_series(1, {N}) i;
INSERT INTO shipments SELECT i, 1 + i % 8, 'MA-' || i FROM generate_series(1, {N}) i;
INSERT INTO returns SELECT i, 1, 'refunded' FROM generate_series(1, {N}, 50) i;"""
LIST = """SELECT o.order_id, o.created_at, o.total_cents, o.status, y.state, c.name, s.tracking, a.city,
       json_agg(json_build_object('name', t.name, 'picture', i.file, 'returned', r.state) ORDER BY l.line) AS things
FROM (SELECT * FROM orders WHERE customer_id = {c} ORDER BY created_at DESC LIMIT 20) o
JOIN order_lines l   USING (order_id)
JOIN products p      USING (product_id)
JOIN product_texts t ON t.product_id = p.product_id AND t.lang = 'en'
JOIN pictures i      USING (picture_id)
JOIN addresses a     USING (address_id)
LEFT JOIN payments y  USING (order_id)
LEFT JOIN shipments s USING (order_id)
LEFT JOIN carriers c  USING (carrier_id)
LEFT JOIN returns r   ON r.order_id = o.order_id AND r.line = l.line
GROUP BY 1, 2, 3, 4, 5, 6, 7, 8 ORDER BY o.created_at DESC"""
BOARD = "SELECT card FROM my_orders WHERE customer_id = {c} ORDER BY order_id DESC LIMIT 20"
CARDS = """SELECT o.customer_id, o.order_id, 4, jsonb_build_object('at', o.created_at, 'total', o.total_cents, 'status', o.status, 'paid', y.state, 'carrier', c.name,
  'tracking', s.tracking, 'city', a.city, 'things', jsonb_agg(jsonb_build_object('name', t.name, 'picture', i.file) || CASE WHEN r.state IS NULL THEN '{}' ELSE jsonb_build_object('returned', r.state) END ORDER BY l.line))
FROM orders o JOIN order_lines l USING (order_id) JOIN products p USING (product_id) JOIN product_texts t ON t.product_id = p.product_id AND t.lang = 'en'
JOIN pictures i USING (picture_id) JOIN addresses a USING (address_id) LEFT JOIN payments y USING (order_id) LEFT JOIN shipments s USING (order_id)
LEFT JOIN carriers c USING (carrier_id) LEFT JOIN returns r ON r.order_id = o.order_id AND r.line = l.line
GROUP BY o.order_id, y.state, c.name, s.tracking, a.city"""

def sql(text, *flags):
    r = subprocess.run([BIN + "/psql", "-U", "ada", "-h", D, "-XqAt", "-v", "ON_ERROR_STOP=1", *flags, "postgres"], input=text, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    return r.stdout.strip()

def bench(script, seconds=4, loops=None):                       # pgbench with one connection. Returns the median, the slowest 1 in 100 (ms), and calls a second
    for f in glob.glob(D + "/log*"): os.remove(f)
    open(D + "/s.sql", "w").write(script)
    how = ["-t", str(loops)] if loops else ["-T", str(seconds)]
    r = subprocess.run([BIN + "/pgbench", "-n", "-M", "prepared", "-U", "ada", "-h", D, *how, "-l", "--log-prefix", D + "/log", "-f", D + "/s.sql", "postgres"], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    t = sorted(int(line.split()[2]) / 1000 for f in glob.glob(D + "/log*") for line in open(f))
    return t[len(t) // 2], t[len(t) * 99 // 100], len(t) / sum(t) * 1000

def look():                                                     # 1: how long does one look at the list take?
    sql(TABLES + FILL + "VACUUM ANALYZE;")
    ask = "\\set c random(1, 20000)\n"
    print(f"{'my orders, 20 orders with 3 things each':44}{'median':>10}{'1 in 100':>11}{'cores for 200/s':>17}")
    def show(name, script):
        rounds = [bench(script, seconds=2) for _ in range(3)]          # the lowest value of three rounds, here and below
        print(f"{name:44}{min(r[0] for r in rounds):7.2f} ms{min(r[1] for r in rounds):8.2f} ms{200 / max(r[2] for r in rounds):17.3f}")
    show("nine joins, no index on the customer", ask + LIST.format(c=":c") + ";")
    sql("CREATE INDEX by_customer ON orders (customer_id, created_at DESC); ANALYZE orders;")
    show("nine joins, with that index", ask + LIST.format(c=":c") + ";")
    sql("INSERT INTO my_orders " + CARDS + "; VACUUM ANALYZE my_orders;")
    show("read table, one row per order", ask + BOARD.format(c=":c") + ";")
    size, idx = sql("SELECT pg_table_size('my_orders'), pg_indexes_size('my_orders')").split("|")
    each = (int(size) + int(idx)) / N
    print(f"read table: {int(size) / N:.0f} B a row with its page, {int(idx) / N:.0f} B in the index, so three years take {each * 1.095:.0f} GB")
    sql("CREATE MATERIALIZED VIEW mine AS " + CARDS + ";")
    ms = float(sql("\\timing on\nREFRESH MATERIALIZED VIEW mine;").split()[1])
    print(f"materialized view of these 400,000 orders, made new: {ms / 1000:.1f} s = {N / ms * 1000:,.0f} orders/s")
    print(f"at that pace the 1,095,000,000 orders of three years take {1.095e9 / (N / ms * 1000) / 3600:.1f} hours")

ORDER = """\\set c random(1, 20000)
\\set p random(1, 49000)
BEGIN;
SELECT nextval('numbers') AS id \\gset
INSERT INTO orders VALUES (:id, :c, :c, now(), 5881, 'placed');
INSERT INTO order_lines VALUES (:id, 1, :p, 1990), (:id, 2, :p + 1, 2500), (:id, 3, :p + 2, 1500);
UPDATE products SET stock = stock - 1 WHERE product_id IN (:p, :p + 1, :p + 2);
"""
EVENT = """INSERT INTO events (order_id, version, kind, facts) SELECT :id, 1, 'OrderPlaced', jsonb_build_object('customer_id', :c::bigint, 'total', 5881, 'things',
  jsonb_agg(jsonb_build_object('name', t.name, 'picture', i.file))) FROM product_texts t JOIN pictures i ON i.picture_id = t.product_id WHERE t.lang = 'en' AND t.product_id IN (:p, :p + 1, :p + 2);
"""
DIRECT = """INSERT INTO my_orders SELECT :c, :id, 1, jsonb_build_object('total', 5881, 'status', 'placed', 'things', jsonb_agg(jsonb_build_object('name', t.name, 'picture', i.file)))
  FROM product_texts t JOIN pictures i ON i.picture_id = t.product_id WHERE t.lang = 'en' AND t.product_id IN (:p, :p + 1, :p + 2);
"""
def write():                                                    # 2: what does placing an order cost, with and without a board? In the same database
    sql(f"DROP MATERIALIZED VIEW mine; CREATE SEQUENCE numbers START {N + 1}; VACUUM ANALYZE; CHECKPOINT;")
    pages = lambda on: sql(f"ALTER SYSTEM SET full_page_writes = {on}; SELECT pg_reload_conf(); SELECT pg_sleep(1);")
    def log_of(script):                                         # median, slowest 1 in 100, bytes of log for one order
        before = sql("SELECT pg_current_wal_insert_lsn()")
        p50, p99, _ = bench(script, loops=4000)
        return p50, p99, int(sql(f"SELECT (pg_current_wal_insert_lsn() - '{before}')::bigint")) / 4000
    pages("off")                                                # count the log without copies of whole pages
    plans = {"the order alone": "", "+ read row in the same transaction": DIRECT, "+ event for a projector": EVENT}
    best = {}
    for _ in range(3):                                          # three rounds in turn
        for name, extra in plans.items():
            best[name] = [min(pair) for pair in zip(best.get(name, [9e9] * 3), log_of(ORDER + extra + "COMMIT;\n"))]
    print(f"{'placing one order':44}{'median':>10}{'1 in 100':>11}{'log':>12}")
    for name, (p50, p99, log) in best.items(): print(f"{name:44}{p50:7.2f} ms{p99:8.2f} ms{log:10,.0f} B")
    pages("on"); sql("CHECKPOINT")
    print(f"right after a checkpoint, with the read row and copies of whole pages: {log_of(ORDER + DIRECT + 'COMMIT;')[2]:,.0f} B")

PROJECT = """CREATE FUNCTION project(n integer) RETURNS bigint LANGUAGE plpgsql AS $$
DECLARE done bigint; last bigint;
BEGIN
  SELECT seq INTO done FROM checkpoint WHERE board = 'my_orders' FOR UPDATE;
  SELECT max(seq) INTO last FROM (SELECT seq FROM events WHERE seq > done ORDER BY seq LIMIT n) e;
  INSERT INTO my_orders AS b SELECT DISTINCT ON (order_id) (facts->>'customer_id')::bigint, order_id, version, facts FROM events WHERE seq > done AND seq <= last
    ORDER BY order_id, version DESC                               -- each event carries the whole card, so the newest of an order is enough
    ON CONFLICT (customer_id, order_id) DO UPDATE SET version = excluded.version, card = excluded.card WHERE b.version < excluded.version;
  UPDATE checkpoint SET seq = last WHERE board = 'my_orders';
  RETURN last;
END $$;"""
def read():                                                     # 3: how many events does a projector manage?
    sql("TRUNCATE my_orders, events RESTART IDENTITY;" + PROJECT + """INSERT INTO checkpoint VALUES ('my_orders', 0);
      INSERT INTO events (order_id, version, kind, facts) SELECT i, 1, 'OrderPlaced', jsonb_build_object('customer_id', 1 + i % 20000, 'total', 5881, 'things', (SELECT jsonb_agg(jsonb_build_object('name', 'product en ' || i + k, 'picture', 'p/' || md5((i + k)::text) || '.jpg')) FROM generate_series(1, 3) k)) FROM generate_series(1, 330000) i; VACUUM ANALYZE; CHECKPOINT;""")
    print(f"{'the projector, one connection':44}{'one commit':>12}{'events/s':>12}")
    for n, loops in ((1, 10000), (10, 2000), (100, 1000), (1000, 200)):
        p50, _, per_s = bench(f"SELECT project({n});\n", loops=loops)
        print(f"{n:5} events in one commit{'':20}{p50:9.2f} ms{per_s * n:12,.0f}")

def all_():
    for part in (look, write, read):
        part()
        if part != read: print()

def rows():
    sql(TABLES + """INSERT INTO products VALUES (4711, 4711, 9), (120034, 120034, 9), (88, 88, 9);
      INSERT INTO product_texts VALUES (4711, 'en', 'kettle'), (120034, 'en', 'garden hose'), (88, 'en', 'tea tin'); INSERT INTO pictures VALUES (4711, 'p/4711.jpg'), (120034, 'p/120034.jpg'), (88, 'p/88.jpg');
      INSERT INTO addresses VALUES (51, 'Porto'); INSERT INTO carriers VALUES (3, 'Rapid'); INSERT INTO orders VALUES (7431882, 88213, 51, '2026-03-14 20:19:40+00', 5881, 'shipped');
      INSERT INTO order_lines VALUES (7431882, 1, 4711, 1990), (7431882, 2, 120034, 2500), (7431882, 3, 88, 1500); INSERT INTO payments VALUES (7431882, 'paid'); INSERT INTO shipments VALUES (7431882, 3, 'MA-204-118');
      INSERT INTO events VALUES (9001, 7431882, 1, 'OrderPlaced', '{"customer_id": 88213, "total": 5881, "things": ["kettle", "garden hose", "tea tin"]}'), (9190, 7431882, 2, 'OrderPaid', '{}'), (3871204, 7431882, 3, 'OrderShipped', '{"carrier": "Rapid", "tracking": "MA-204-118"}');
      INSERT INTO my_orders """ + CARDS.replace(", 4,", ", 3,") + ";")
    print("THE BOOK")
    for t in ("orders", "order_lines", "payments", "shipments"):
        print(sql(f"SELECT '{t}', * FROM {t}", "-F", " | "))
    print("\nTHE LINES FOR THE PROJECTOR, table events: number | order | version | what | facts")
    print(sql("SELECT * FROM events ORDER BY seq", "-F", " | "))
    print("\nTHE BOARD, table my_orders")
    print(sql("SELECT customer_id || ' | ' || order_id || ' | version ' || version || E'\\n' || jsonb_pretty(card) FROM my_orders"))
    print("the card takes", sql("SELECT pg_column_size(card) FROM my_orders"), "bytes")

class Session:                                                  # one open connection, so that a transaction can stay open
    def __init__(self):
        self.p = subprocess.Popen([BIN + "/psql", "-U", "ada", "-h", D, "-XqAt", "postgres"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    def __call__(self, text):
        self.p.stdin.write(text + "\n\\echo end\n"); self.p.stdin.flush()
        out = []
        while (line := self.p.stdout.readline().strip()) != "end": out.append(line)
        return " ".join(out)

def late():
    sql("""CREATE TABLE book (seq bigserial PRIMARY KEY, tx xid8 DEFAULT pg_current_xact_id(), what text);
      CREATE TABLE door (dummy integer); INSERT INTO book (what) VALUES ('older')""")
    say = lambda who, text: print(f"{who:11}{text}")
    news = "SELECT string_agg(seq || ' ' || what, ', ' ORDER BY seq) FROM book WHERE seq > {};"
    pair = "SELECT string_agg(seq || ' ' || what, ', ' ORDER BY tx, seq) FROM book WHERE (tx, seq) > ('{}', {}) AND tx < pg_snapshot_xmin(pg_current_snapshot());"
    last = lambda: livia("SELECT tx FROM book WHERE seq = 1;")
    a, b, livia = Session(), Session(), Session()
    say("Ana", "BEGIN, her order gets number " + a("BEGIN; INSERT INTO book (what) VALUES ('order of Ana') RETURNING seq;") + ". No COMMIT yet")
    say("Ben", "BEGIN, his order gets number " + b("BEGIN; INSERT INTO book (what) VALUES ('order of Ben') RETURNING seq;") + ", COMMIT" + b("COMMIT;"))
    say("projector", "what is newer than 1?   " + livia(news.format(1)) + ".  Checkpoint = 3")
    say("careful", "what is finished?       " + (livia(pair.format(last(), 1)) or "nothing new. Somebody older is still writing"))
    say("Ana", "COMMIT" + a("COMMIT;"))
    say("projector", "what is newer than 3?   " + (livia(news.format(3)) or "nothing. Number 2 will never be read"))
    say("careful", "what is finished?       " + livia(pair.format(last(), 1)))
    print("\nThe number and the transaction can also run against each other:")
    a("BEGIN; INSERT INTO door VALUES (1);")                     # Ana's transaction is the older one ...
    say("Ben", "older number, younger transaction: " + b("BEGIN; INSERT INTO book (what) VALUES ('Ben again') RETURNING seq;") + ". No COMMIT yet")
    say("Ana", "younger number, older transaction: " + a("INSERT INTO book (what) VALUES ('Ana again') RETURNING seq;") + ", COMMIT" + a("COMMIT;"))
    tx, seq = livia("SELECT tx FROM book WHERE seq = 3;"), 3
    first = livia(pair.format(tx, seq))
    tx5 = livia("SELECT tx FROM book WHERE seq = 5;")
    b("COMMIT;")
    say("careful", f"with the checkpoint (transaction, number): first {first}, then {livia(pair.format(tx5, 5))}")
    say("by number", "with the checkpoint 5: " + (livia(news.format("5 AND tx < pg_snapshot_xmin(pg_current_snapshot())")) or "nothing. Number 4 is lost, in spite of the guard"))
    for s in (a, b, livia): s.p.stdin.close(); s.p.wait()

if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))     # stopped from outside: still stop the server below
    D = tempfile.mkdtemp(prefix="ad0753")
    try:
        subprocess.run([BIN + "/initdb", "-D", D + "/data", "-U", "ada", "-A", "trust", "--locale=C", "--encoding=UTF8"], check=True, capture_output=True)
        subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-l", D + "/server.log", "-w", "-o", f"-c listen_addresses='' -k {D} -c shared_buffers=1GB -c max_wal_size=4GB -c timezone=UTC -c autovacuum=off -c max_parallel_workers_per_gather=0", "start"], check=True, capture_output=True)
        {"all": all_, "rows": rows, "late": late}[sys.argv[1]]()
    finally:
        subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-m", "immediate", "-w", "stop"], capture_output=True)
        shutil.rmtree(D, ignore_errors=True)
