# ON DELETE CASCADE on a PostgreSQL server of its own: python3 cascade.py speed, plan, inside, rules, locks or missing
import atexit, json, os, re, shutil, signal, subprocess, sys, tempfile

what = sys.argv[1] if len(sys.argv) == 2 else ""
if what not in ("speed", "plan", "inside", "rules", "locks", "missing"):
    sys.exit("usage: python3 cascade.py speed | plan | inside | rules | locks | missing")
BIN = next((d for d in ("/opt/homebrew/opt/postgresql@17/bin", os.path.dirname(shutil.which("initdb") or "")) if d and os.path.exists(d + "/initdb")), None)
if not BIN:
    sys.exit("this program needs PostgreSQL (initdb, pg_ctl, psql)")
home = tempfile.TemporaryDirectory(dir="/tmp")            # a folder of our own: data, socket and log lie in it
PORT = "54713"                                        # never 5432, where the reader's own server may listen
for name in [n for n in os.environ if n.startswith("PG")]:
    del os.environ[name]                              # PGHOSTADDR and its like would lead psql somewhere else
at = ["-X", "-q", "-h", home.name, "-p", PORT, "-U", "shop", "-d", "postgres", "-v", "ON_ERROR_STOP=1"]

def stop():
    subprocess.run([BIN + "/pg_ctl", "-D", home.name + "/data", "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
atexit.register(stop)
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))

def sql(text, *more, fine=True):
    run = subprocess.run([BIN + "/psql", *at, *more], input=text, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60)
    if fine and run.returncode:
        sys.exit(run.stdout)
    return run.stdout

subprocess.run([BIN + "/initdb", "-D", home.name + "/data", "-A", "trust", "-U", "shop", "-E", "UTF8", "--locale=C"], check=True, stdout=subprocess.DEVNULL)
options = f"-c listen_addresses='' -c port={PORT} -k {home.name} -c shared_buffers=512MB -c autovacuum=off -c fsync=off -c max_parallel_workers_per_gather=0 -c jit=off"
subprocess.run([BIN + "/pg_ctl", "-D", home.name + "/data", "-l", home.name + "/log", "-o", options, "-w", "start"], check=True, stdout=subprocess.DEVNULL)
found = sql("SHOW data_directory", "-At").strip()      # before anything is written: is this really our server?
if os.path.realpath(found) != os.path.realpath(home.name + "/data"):
    sys.exit(f"stopped: this server's data lies in {found}, not in our own folder")

ORDERS = 100000                                       # three lines each. Customer 501 has 40 orders, everybody else 10
LINES = "SELECT o, p, 30 + p, 800 * p, p FROM generate_series(1, {n}) o, generate_series(1, 3) p"
def shop(suffix, index):
    sql(f"""CREATE TABLE customers{suffix} (id bigint PRIMARY KEY);
        CREATE TABLE orders{suffix} (id bigint PRIMARY KEY, customer_id bigint NOT NULL REFERENCES customers{suffix} ON DELETE CASCADE);
        CREATE TABLE order_lines{suffix} (order_id bigint NOT NULL, place int NOT NULL, product bigint, cents bigint, quantity int);
        INSERT INTO customers{suffix} SELECT generate_series(1, 20000);
        INSERT INTO orders{suffix} SELECT o, CASE WHEN o % 2500 = 7 THEN 501 ELSE 1000 + o % 10000 END FROM generate_series(1, {ORDERS}) o;
        INSERT INTO order_lines{suffix} {LINES.format(n=ORDERS)};
        CREATE INDEX ON orders{suffix} (customer_id);
        ALTER TABLE order_lines{suffix} ADD CONSTRAINT order_lines{suffix}_order_id_fkey FOREIGN KEY (order_id) REFERENCES orders{suffix} ON DELETE CASCADE;""")
    if index:
        sql(f"CREATE INDEX ON order_lines{suffix} (order_id)")
    sql("VACUUM ANALYZE")

if what == "speed":
    shop("", False)
    shop("_ix", True)
    sql(f"""CREATE TABLE orders_doc (id bigint PRIMARY KEY, lines jsonb);
        INSERT INTO orders_doc SELECT o, '[[31,4200,1],[32,2500,2],[33,800,3]]' FROM generate_series(1, {ORDERS}) o; VACUUM ANALYZE orders_doc""")
    best, first = {}, 1
    for turn in range(3):
        for count in (1, 10, 100, 1000, 10000):
            for table in ("orders", "orders_ix", "orders_doc"):
                if table == "orders" and count > 100:
                    continue                              # would take minutes
                plan = json.loads(sql(f"EXPLAIN (ANALYZE, FORMAT JSON) DELETE FROM {table} WHERE id BETWEEN {first} AND {first + count - 1}", "-At"))[0]
                best[table, count] = min(best.get((table, count), 1e9), plan["Execution Time"])
            first += count
    print("ms for the delete of    1 order        10       100     1,000    10,000 orders")
    for table, name in (("orders", "rows, no index"), ("orders_ix", "rows and index"), ("orders_doc", "inside the order")):
        print(f"{name:20}" + "".join(f"{best[table, c]:11.2f}" if (table, c) in best else f"{'-':>11}" for c in (1, 10, 100, 1000, 10000)))
    scan = best["orders", 100] / 100                      # one look through 300,000 lines, without an index
    each = scan * 1e6 / (3 * ORDERS)
    print(f"one look through 300,000 lines: {scan:.1f} ms, {each:.0f} ns per line")
    print(f"30,000,000 lines and a customer with 40 orders: {40 * 30e6 * each / 1e9:.0f} s")
    left = sql("SELECT count(*) FROM order_lines_ix l LEFT JOIN orders_ix o ON o.id = l.order_id WHERE o.id IS NULL", "-At").strip()
    print("lines without an order:", left)
elif what == "plan":
    shop("", False)
    print(sql("EXPLAIN ANALYZE DELETE FROM customers WHERE id = 501", "-At"), end="")
elif what == "inside":
    shop("", False)
    shown = sql("""LOAD 'auto_explain'; SET auto_explain.log_min_duration = 0; SET auto_explain.log_nested_statements = on; SET auto_explain.log_analyze = on;
        SET auto_explain.log_timing = off; SET client_min_messages = log; DELETE FROM orders WHERE id = 1007;""")
    for line in shown[:shown.index("LOG:", 5)].splitlines():     # the second report is the outer statement
        print(re.sub(r"duration: \S+ ms|Trigger for constraint (\S+): time=\S+", lambda m: "Trigger for constraint " + m[1] + ": time=..." if m[1] else "duration: ... ms", line).rstrip())
elif what == "rules":
    print("ON DELETE                delete the order                 first the order, then its lines, in one transaction")
    for rule, column in (("CASCADE", ""), ("SET NULL", ""), ("SET NULL", "NOT NULL"), ("RESTRICT", ""), ("NO ACTION", "")):
        said = []
        for both in (False, True):
            sql(f"""DROP TABLE IF EXISTS order_lines, orders; CREATE TABLE orders (id bigint PRIMARY KEY);
                CREATE TABLE order_lines (order_id bigint {column} REFERENCES orders ON DELETE {rule} DEFERRABLE INITIALLY {'DEFERRED' if both else 'IMMEDIATE'});
                INSERT INTO orders VALUES (1007); INSERT INTO order_lines VALUES (1007), (1007), (1007)""")
            answer = sql("BEGIN; DELETE FROM orders WHERE id = 1007;" + ("DELETE FROM order_lines WHERE order_id = 1007;" if both else "") + "COMMIT;", fine=False)
            left, noted = sql("SELECT count(*), count(order_id) FROM order_lines", "-At").strip().split("|")
            said.append("refused" if "ERROR" in answer else f"done, {left} lines, {noted} with a number" if left != "0" else "done, 0 lines")
        print(f"{rule + (' (NOT NULL)' if column else ''):25}{said[0]:33}{said[1]}")
elif what == "locks":
    shop("", True)
    held = subprocess.Popen([BIN + "/psql", *at, "-At"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    held.stdin.write("BEGIN; DELETE FROM orders WHERE id = 1007; SELECT 'deleted, not committed';\n"); held.stdin.flush()
    print("session 1:", held.stdout.readline().strip())
    print(sql("SELECT relation::regclass || ': ' || mode FROM pg_locks WHERE locktype = 'relation' AND relation IN ('orders'::regclass, 'order_lines'::regclass) AND pid <> pg_backend_pid() ORDER BY 1", "-At").rstrip())
    for order in (1008, 1007):
        said = sql(f"SET lock_timeout = '300ms'; INSERT INTO order_lines VALUES ({order}, 4, 34, 100, 1);", fine=False).strip().splitlines()
        print(f"session 2: a new line for order {order}:", said[0].split("ERROR:  ")[-1] if said else "stored")
    held.stdin.write("COMMIT;\n"); held.stdin.close(); held.wait(timeout=20)
    said = sql("INSERT INTO order_lines VALUES (1007, 4, 34, 100, 1);", fine=False).strip().splitlines()
    print("after the commit, the same line for 1007:", said[0].split("ERROR:  ")[-1])
elif what == "missing":
    shop("", False)
    query = """SELECT c.conrelid::regclass AS child, c.conname AS foreign_key
FROM pg_constraint c
WHERE c.contype = 'f' AND NOT EXISTS (
    SELECT 1 FROM pg_index i
    WHERE i.indrelid = c.conrelid AND i.indisvalid AND i.indpred IS NULL
      AND (i.indkey::int2[])[0:cardinality(c.conkey) - 1] @> c.conkey);"""
    print(query + "\n")
    print("found:", sql(query, "-At").strip())
    sql("CREATE INDEX CONCURRENTLY order_lines_order_id_idx ON order_lines (order_id)")
    print("after CREATE INDEX CONCURRENTLY:", sql(query, "-At").strip() or "none")
    print(re.sub(r"time=\S+", "time=...", "\n".join(l for l in sql("EXPLAIN ANALYZE DELETE FROM customers WHERE id = 501", "-At").splitlines() if "Trigger" in l)))
