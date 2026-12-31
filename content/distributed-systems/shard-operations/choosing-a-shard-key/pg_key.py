# The shard key in a real database: PostgreSQL 17 with 16 partitions by shop_id. Run: python3 pg_key.py
# Starts its own server in a temporary folder, without a network port, and removes it at the end.
import atexit
import glob
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

BIN = next((d for d in ["/opt/homebrew/opt/postgresql@17/bin", *glob.glob("/usr/lib/postgresql/17/bin")] if os.path.exists(d)), None)
if not BIN:
    sys.exit("needs PostgreSQL 17")
HOME = tempfile.mkdtemp(prefix="key")
ENV = {**os.environ, "LC_ALL": "C", "PGOPTIONS": ""}


def stop():
    subprocess.run([f"{BIN}/pg_ctl", "-D", HOME, "-m", "immediate", "stop"], capture_output=True, env=ENV)
    shutil.rmtree(HOME, ignore_errors=True)


atexit.register(stop)
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
subprocess.run([f"{BIN}/initdb", "-D", HOME, "-U", "ada", "--auth=trust", "--no-sync"], check=True, capture_output=True, env=ENV)
subprocess.run([f"{BIN}/pg_ctl", "-D", HOME, "-w", "-l", f"{HOME}/log", "-o", f"-c listen_addresses='' -k {HOME} -c fsync=off", "start"],
               check=True, capture_output=True, env=ENV)


def wait_until(done, seconds=20):
    end = time.monotonic() + seconds
    while not done():
        if time.monotonic() > end:
            sys.exit("gave up waiting")
        time.sleep(0.01)


def sql(text, show=True):
    out = subprocess.run([f"{BIN}/psql", "-h", HOME, "-U", "ada", "-d", "postgres", "-X", "-q", "-A", "-t", "-F", " | "],
                         input=text, capture_output=True, text=True, env=ENV)
    answer = (out.stdout + out.stderr).strip()
    if show:
        print(answer.replace("<stdin>:", "line "))
    return answer


PARTS = "".join(f"CREATE TABLE orders_{i:02} PARTITION OF orders FOR VALUES WITH (MODULUS 16, REMAINDER {i});" for i in range(16))
sql(f"""CREATE EXTENSION pg_walinspect;
CREATE TABLE orders (order_id bigint, shop_id int, buyer_id int, status text, PRIMARY KEY (shop_id, order_id)) PARTITION BY HASH (shop_id);
{PARTS}
CREATE INDEX ON orders (buyer_id);
INSERT INTO orders SELECT n, 1 + n % 5000, n % 9973, 'paid' FROM generate_series(1, 200000) n;
ANALYZE orders;""", show=False)

part = sys.argv[1] if len(sys.argv) > 1 else "plans"
if part == "plans":
    print("-- the question knows the shop")
    sql("EXPLAIN (COSTS OFF) SELECT * FROM orders WHERE shop_id = 77 AND order_id = 5076;")
    print("-- the question knows only the buyer")
    plan = sql("EXPLAIN (COSTS OFF) SELECT * FROM orders WHERE buyer_id = 4711;", show=False).splitlines()
    print("\n".join(plan[:7]) + f"\n  ... {sum('Bitmap Heap Scan' in p or 'Index Scan using' in p for p in plan)} partitions in all")
    print("-- one order number may exist only once")
    sql("ALTER TABLE orders ADD UNIQUE (order_id);")
if part == "slot":
    sql("""CREATE TABLE by_slot (slot int, order_id bigint, shop_id int, PRIMARY KEY (slot, order_id), CHECK (slot = order_id % 1024)) PARTITION BY HASH (slot);
""" + PARTS.replace("orders", "by_slot") + "INSERT INTO by_slot VALUES (572, 5120572, 1);", show=False)
    print("-- the number alone")
    plan = sql("EXPLAIN (COSTS OFF) SELECT * FROM by_slot WHERE order_id = 5120572;", show=False)
    searched = set(re.findall(r" on by_slot_(\d\d) ", plan))              # the table's name, not its alias by_slot_1 to by_slot_16
    assert len(searched) == 16
    print(len(searched), "partitions are searched")
    print("-- the program adds the slot, 5120572 % 1024 = 572")
    sql("EXPLAIN (COSTS OFF) SELECT * FROM by_slot WHERE slot = 572 AND order_id = 5120572;")
if part == "move":
    look = "SELECT tableoid::regclass AS partition, ctid, order_id, shop_id, status FROM orders WHERE order_id = 5076;"
    wal = """SELECT resource_manager, record_type, block_ref FROM pg_get_wal_records_info('{}', pg_current_wal_insert_lsn())
             WHERE record_type ~ 'INSERT|DELETE|UPDATE|COMMIT';"""
    for change in ("status = 'sent'", "shop_id = 78"):
        lsn = sql("CHECKPOINT; SELECT pg_current_wal_insert_lsn();", show=False)
        print(f"-- UPDATE orders SET {change} WHERE order_id = 5076")
        sql(f"UPDATE orders SET {change} WHERE order_id = 5076;" + look)
        for line in sql(wal.format(lsn), show=False).splitlines():
            kind, record = line.strip(" |").split(" | ")[:2]
            print(f"   log: {kind:12}{record}")
if part == "race":
    a = subprocess.Popen([f"{BIN}/psql", "-h", HOME, "-U", "ada", "-d", "postgres", "-X", "-q"], stdin=subprocess.PIPE, text=True, env=ENV)
    a.stdin.write("BEGIN; UPDATE orders SET shop_id = 78 WHERE order_id = 5076;\n\\! touch " + HOME + "/moved\n")
    a.stdin.flush()
    wait_until(lambda: os.path.exists(HOME + "/moved"))
    b = subprocess.Popen([f"{BIN}/psql", "-h", HOME, "-U", "ada", "-d", "postgres", "-X", "-q"], stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=ENV)
    b.stdin.write("SET lock_timeout = '10s';\n\\set VERBOSITY verbose\nUPDATE orders SET status = 'sent' WHERE order_id = 5076;\n")
    b.stdin.close()
    wait_until(lambda: sql("SELECT count(*) FROM pg_stat_activity WHERE wait_event_type = 'Lock';", show=False) == "1")
    a.stdin.write("COMMIT;\n")
    a.stdin.close()
    a.wait()
    print("-- session A moves the order to shop 78. Session B waits, then gets:")
    print(b.stdout.read().split("LOCATION")[0].strip())
