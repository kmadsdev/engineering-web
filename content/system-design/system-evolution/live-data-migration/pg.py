# Three looks into a real PostgreSQL 17, in a cluster of its own that's thrown away.
# Run: python3 pg.py log | clock | pages
import glob, shutil, subprocess, sys, tempfile, time

BIN = next(iter(glob.glob("/opt/homebrew/opt/postgresql@17/bin") + glob.glob("/usr/lib/postgresql/17/bin")), "")
dir = tempfile.mkdtemp(prefix="mig-", dir="/tmp")
ARGS = [f"{BIN}/psql", "-U", "ada", "-h", dir, "-X", "-q", "-At", "-F", "  ", "-v", "ON_ERROR_STOP=1", "postgres"]

def ctl(*args):
    subprocess.run([f"{BIN}/pg_ctl", "-D", dir + "/data", "-w", *args], check=True, stdout=subprocess.DEVNULL)

def sql(text):
    return subprocess.run(ARGS, input=text, check=True, capture_output=True, text=True).stdout.strip()

def log():                             # one change, as the log hands it to a follower
    sql("""CREATE TABLE orders (id bigint PRIMARY KEY, status text, version int);
           INSERT INTO orders VALUES (1298412907, 'shipped', 3);
           SELECT pg_create_logical_replication_slot('mover', 'test_decoding'), pg_create_logical_replication_slot('bytes', 'pgoutput');
           CREATE PUBLICATION orders_out FOR TABLE orders;""")
    sql("CHECKPOINT; SELECT pg_switch_wal();")
    sql("UPDATE orders SET status = 'delivered', version = 4 WHERE id = 1298412907; DELETE FROM orders WHERE id = 1298412907;")
    print(sql("SELECT lsn, data FROM pg_logical_slot_get_changes('mover', NULL, NULL) WHERE data LIKE 'table public.orders%'"))
    print(sql("""SELECT encode(data, 'hex') FROM pg_logical_slot_get_binary_changes('bytes', NULL, NULL,
                 'proto_version', '1', 'publication_names', 'orders_out') WHERE get_byte(data, 0) IN (85, 68)"""))

def clock():                           # the later change carries the earlier time
    sql("CREATE TABLE orders (id int PRIMARY KEY, status text, version int, updated_at timestamptz); INSERT INTO orders VALUES (1, 'placed', 1, now());")
    a = subprocess.Popen(ARGS, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
    a.stdin.write("BEGIN; SELECT now();\n"); a.stdin.flush()
    begun = a.stdout.readline()        # A's transaction has begun, and its now() stands still from here on
    change = "UPDATE orders SET status = '%s', version = version + 1, updated_at = now() WHERE id = 1;"
    keep = "INSERT INTO seen SELECT * FROM orders;"
    sql("CREATE TABLE seen (LIKE orders);" + change % "paid" + keep)
    a.communicate(change % "shipped" + keep + "COMMIT;\n")
    print(sql("""SELECT 'version ' || version, rpad(status, 7), CASE WHEN updated_at < max(updated_at) OVER ()
                 THEN 'updated_at is EARLIER than the other' ELSE 'updated_at is the latest' END FROM seen ORDER BY version"""))
    assert begun

def pages(rows=3_000_000):             # the next 1,000 rows, far down in the table
    sql(f"CREATE TABLE orders (id bigint PRIMARY KEY, status text, version int); INSERT INTO orders SELECT i, 'shipped', 3 FROM generate_series(1, {rows}) i; VACUUM ANALYZE orders;")
    def ms(query):
        text = f"EXPLAIN (ANALYZE, TIMING OFF) {query};" * 5
        return min(float(l.split()[2]) for l in sql(text).splitlines() if l.startswith("Execution"))
    print("rows before the page   OFFSET      id > last")
    for skip in (0, 500_000, 1_000_000, 2_000_000, rows - 1000):
        a = ms(f"SELECT * FROM orders ORDER BY id LIMIT 1000 OFFSET {skip}")
        b = ms(f"SELECT * FROM orders WHERE id > {skip} ORDER BY id LIMIT 1000")
        print(f"{skip:12,} {a:16.1f} ms {b:10.2f} ms")

if __name__ == "__main__":
    try:
        subprocess.run([f"{BIN}/initdb", "-D", dir + "/data", "-U", "ada", "--locale=C", "-E", "UTF8"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        ctl("-l", dir + "/log", "-o", f"-c listen_addresses='' -k {dir} -c wal_level=logical", "start")
        {"log": log, "clock": clock, "pages": pages}[sys.argv[1]]()
    finally:
        subprocess.run([f"{BIN}/pg_ctl", "-D", dir + "/data", "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        shutil.rmtree(dir, ignore_errors=True)
