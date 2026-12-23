# Two measurements with a real PostgreSQL 17. Run: python3 lab.py schemas | policy
import os, re, subprocess, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from pg import Postgres, BIN

def timed(connection, sql):
    start = time.perf_counter(); answer = connection(sql); return time.perf_counter() - start, answer

def schemas(db):
    admin, made = db.connect("admin"), 0
    print("schemas   tables   catalog MB   add a column, s   one connection, MB   pg_dump, s")
    for n in 10, 100, 1000, 8000:
        for first in range(made, n, 500):                    # three tables per tenant, each with a key and a text column
            admin("BEGIN;" + "".join(f"CREATE SCHEMA t{i};" + "".join(
                f"CREATE TABLE t{i}.{t} (id bigint PRIMARY KEY, note text);" for t in ("invoices", "lines", "payments")) for i in range(first, min(first + 500, n))) + "COMMIT;")
        made = n
        size = int(admin("SELECT sum(pg_total_relation_size(oid)) FROM pg_class WHERE relnamespace = 'pg_catalog'::regnamespace AND relkind = 'r';"))
        change, _ = timed(admin, "".join(f"ALTER TABLE t{i}.invoices ADD COLUMN vat{n} int;" for i in range(n)))
        used = "SELECT sum(total_bytes) FROM pg_backend_memory_contexts;"
        c = db.connect("admin"); c(used); before = int(c(used))
        c("DO $$ DECLARE x bigint; BEGIN FOR i IN 0.." + str(n - 1) + " LOOP " + "".join(
            f"EXECUTE format('SELECT count(*) FROM t%s.{t} WHERE id = 1', i) INTO x; COMMIT; " for t in ("invoices", "lines", "payments")) + "END LOOP; END $$;")
        start = time.perf_counter()
        dump = subprocess.run([BIN + "/pg_dump", "-h", db.home, "-U", "admin", "-s", "postgres"], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        took = f"{time.perf_counter() - start:.1f}" if dump.returncode == 0 else re.search(r"ERROR: +(.*)", dump.stderr)[1]
        print(f"{n:7,} {3 * n:8,} {size / 1e6:12.0f} {change:17.2f} {(int(c(used)) - before) / 1e6:20.1f}   {took}", flush=True)

def policy(db):
    admin = db.connect("admin")
    admin("""CREATE EXTENSION pg_prewarm; CREATE ROLE app LOGIN; CREATE ROLE app2 LOGIN;
      CREATE TABLE invoices (tenant_id bigint, id bigint, customer text, cents bigint, name_lower text GENERATED ALWAYS AS (lower(customer)) STORED);
      INSERT INTO invoices SELECT CASE WHEN i % 100 < 9 THEN 88 ELSE 1000 + i % 7999 END, i, 'Customer ' || i, i % 50000 FROM generate_series(1, 2000000) i;
      ALTER TABLE invoices ADD PRIMARY KEY (tenant_id, id); CREATE INDEX by_name ON invoices (tenant_id, lower(customer)); CREATE INDEX by_stored ON invoices (tenant_id, name_lower);
      GRANT SELECT ON invoices TO app, app2; ALTER TABLE invoices ENABLE ROW LEVEL SECURITY;
      CREATE POLICY p ON invoices TO app USING (tenant_id = current_setting('app.tenant')::bigint);
      CREATE POLICY q ON invoices TO app2 USING (true); VACUUM ANALYZE invoices;""")
    big = "SELECT i FROM (SELECT id i FROM invoices WHERE tenant_id = 88 ORDER BY id OFFSET 90000 LIMIT 1) x;"
    number = admin(big)
    asks = {"one invoice":            (f"SELECT * FROM invoices WHERE id = {number}", 2),
            "sum of 180,000 invoices": ("SELECT sum(cents) FROM invoices WHERE true", 3),
            "search by lower(name)":  (f"SELECT * FROM invoices WHERE lower(customer) = 'customer {number}'", 3),
            "search by stored name":  (f"SELECT * FROM invoices WHERE name_lower = 'customer {number}'", 2)}
    print("the largest tenant asks      WHERE by hand   policy   both     ms per request, one connection")
    for title, (query, seconds) in asks.items():
        cells = []
        admin("SELECT pg_prewarm('invoices'), pg_prewarm('invoices_pkey');")
        for role, where in ("app2", True), ("app", False), ("app", True):
            text = "BEGIN; SET LOCAL app.tenant = '88'; " + query + (" AND tenant_id = 88" if where else "") + "; COMMIT;"
            with open(db.home + "/q.sql", "w") as f: f.write(text.replace("; ", ";\n") + "\n")
            out = subprocess.run([BIN + "/pgbench", "-h", db.home, "-U", role, "-n", "-T", str(seconds), "-f", db.home + "/q.sql", "postgres"], capture_output=True, text=True).stdout
            cells.append(float(re.search(r"latency average = ([\d.]+)", out)[1]))
        print(f"{title:28}{cells[0]:14.2f}{cells[1]:9.2f}{cells[2]:7.2f}")
    app = db.connect("app"); app("SET app.tenant = '88';")
    print("\nplan of the search, policy alone"); print(app("EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) " + asks["search by lower(name)"][0] + ";"))

with Postgres() as db: {"schemas": schemas, "policy": policy}[sys.argv[1]](db)
