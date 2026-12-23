# Batches in a real PostgreSQL 17 on a Mac, with a real drive flush. Run: python3 postgres.py batch | group | wal
# Makes its own cluster in a temporary folder with a Unix socket only, and deletes it at the end.
import re, subprocess, sys, tempfile, time
BIN = "/opt/homebrew/opt/postgresql@17/bin/"
home = tempfile.mkdtemp(prefix="pg", dir="/tmp")
def tool(name, *args, text=None): return subprocess.run([BIN + name, *args], input=text, capture_output=True, text=True, check=True).stdout
def sql(text): return tool("psql", "-h", home, "-U", "lab", "-d", "postgres", "-X", "-q", "-At", text=text).strip()
TABLE = """CREATE TABLE stock (sku bigint, warehouse int, qty int, seen timestamptz DEFAULT now(), PRIMARY KEY (sku, warehouse));
CREATE PROCEDURE load(n int, batch int) LANGUAGE plpgsql AS $$ BEGIN
  FOR i IN 1..n LOOP INSERT INTO stock (sku, warehouse, qty) VALUES (i, 1, i % 100); IF i % batch = 0 THEN COMMIT; END IF; END LOOP; END $$;"""

def batch():
    print("sync method          rows per commit   ms per commit   us per row    rows/s")
    for method in "fsync_writethrough", "open_datasync":
        sql(f"ALTER SYSTEM SET wal_sync_method = {method}; SELECT pg_reload_conf();"); time.sleep(0.3)
        for n, commits in (1, 400), (25, 400), (100, 400), (1000, 200):
            sql("TRUNCATE stock; CHECKPOINT;"); sql(f"CALL load({n}, {n}); TRUNCATE stock;")
            ms = float(re.search(r"Time: ([\d.]+) ms", sql(f"\\timing on\nCALL load({n * commits}, {n});"))[1])
            points = points + [(n, ms / commits)] if n > 1 else [(n, ms / commits)]
            print(f"{method:20} {n:15,} {ms / commits:15.3f} {1000 * ms / commits / n:12.1f} {1000 * n * commits / ms:9,.0f}")
        mx, my = sum(n for n, _ in points) / 4, sum(y for _, y in points) / 4               # the straight line that fits best
        slope = sum((n - mx) * (y - my) for n, y in points) / sum((n - mx) ** 2 for n, _ in points)
        print(f"  best line: F = {my - slope * mx:.2f} ms, V = {1000 * slope:.2f} us")

def group():
    sql("ALTER SYSTEM SET wal_sync_method = fsync_writethrough; SELECT pg_reload_conf(); CREATE SEQUENCE s;")
    open(home + "/one.sql", "w").write("INSERT INTO stock (sku, warehouse, qty) VALUES (nextval('s'), 1, 37);\n")
    print("clients   commits/s   ms per commit   commits per flush")
    for clients in 1, 2, 4, 8, 16, 32, 64:
        sql("CHECKPOINT; SELECT pg_stat_reset_shared('wal');")
        out = tool("pgbench", "-h", home, "-U", "lab", "-n", "-c", str(clients), "-j", str(min(4, clients)), "-T", "3", "-f", home + "/one.sql", "postgres")
        time.sleep(0.3); flushes = int(sql("SELECT wal_sync FROM pg_stat_wal"))
        done, ms, rate = (float(re.search(p, out)[1]) for p in (r"processed: (\d+)", r"average = ([\d.]+)", r"tps = ([\d.]+)"))
        print(f"{clients:7} {rate:11,.0f} {ms:15.1f} {done / flushes:19.1f}")

def wal():
    add = "INSERT INTO stock (sku, warehouse, qty) VALUES ({}, 1, 37);"
    sql("CHECKPOINT;" + add.format(1))                       # the first change of a page after a checkpoint writes the whole page
    total = []
    for title, text in ("8 rows, one commit each", "".join(add.format(i) for i in range(4711, 4719))), ("8 rows, one commit for all", "BEGIN;" + "".join(add.format(i) for i in range(4721, 4729)) + "COMMIT;"):
        begin = sql("SELECT pg_current_wal_insert_lsn()"); sql(text); end = sql("SELECT pg_current_wal_insert_lsn()")
        lines = [l for l in tool("pg_waldump", "-p", home + "/data/pg_wal", "-s", begin, "-e", end).splitlines() if re.search("Heap|Btree|Transaction", l)]
        total.append((title, len(lines), sum(int(re.search(r"/ *(\d+), tx", l)[1]) for l in lines)))
    for l in lines:
        kind, size, tx, lsn, what = re.search(r"rmgr: (\w+) +len \(rec/tot\): +\d+/ *(\d+), tx: +(\d+), lsn: (\S+), .*?desc: (\w+(?: off:? \d+)?)", l).groups()
        print(f"{lsn}  tx {tx}  {kind:12} {size:>3} bytes  {what}")
    for title, records, size in total: print(f"{title:27} {records:3} records, {size:5,} bytes")

try:
    tool("initdb", "-D", home + "/data", "-U", "lab", "-A", "trust", "--locale=C")
    tool("pg_ctl", "-D", home + "/data", "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home} -c autovacuum=off -c max_wal_size=4GB", "-w", "start")
    sql(TABLE); {"batch": batch, "group": group, "wal": wal}[(sys.argv + ["wal"])[1]]()
finally:
    subprocess.run([BIN + "pg_ctl", "-D", home + "/data", "-m", "fast", "-w", "stop"], capture_output=True); subprocess.run(["rm", "-rf", home])
