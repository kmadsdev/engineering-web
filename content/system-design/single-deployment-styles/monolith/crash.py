# The program dies in the middle of order 5001. What does PostgreSQL keep? Run: python3 crash.py   (makes and removes its own database)
import os, re, shutil, signal, subprocess, tempfile, time

BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
home = tempfile.mkdtemp(prefix="pg", dir="/tmp")
PSQL = [f"{BIN}/psql", "-h", home, "-U", "ada", "-d", "postgres", "-qAt"]
run = lambda *a: subprocess.run([f"{BIN}/{a[0]}", *a[1:]], check=True, capture_output=True, text=True).stdout.strip()
sql = lambda q: subprocess.run([*PSQL, "-c", q], check=True, capture_output=True, text=True).stdout.strip()
ORDER = ("BEGIN;", "UPDATE stock SET pieces = pieces - 1 WHERE product = 77;", "INSERT INTO orders (product) VALUES (77);",
         "INSERT INTO payments SELECT max(id), 4900 FROM orders;", "COMMIT;")

def session(name, statements):
    s = subprocess.Popen([*PSQL, "-c", f"SET application_name = '{name}'", "-f", "-"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    s.stdin.write("\n".join(statements) + "\n")
    s.stdin.flush()
    time.sleep(0.4)
    return s

def look(title):
    print(f"\n{title}")
    print("  stoves, orders, payments:", sql("SELECT (SELECT pieces FROM stock), (SELECT count(*) FROM orders), (SELECT count(*) FROM payments)").replace("|", ", "))
    for line in sql("SELECT application_name, state, coalesce(wait_event_type, '') FROM pg_stat_activity WHERE application_name LIKE 'web%' ORDER BY 1").splitlines():
        print("  {:6} {:20} {}".format(*line.split("|")).replace("Lock", "waits for a lock").replace("Client", "").rstrip())

try:
    run("initdb", "-D", home, "-U", "ada", "--locale=C", "-E", "UTF8")
    run("pg_ctl", "-D", home, "-w", "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home} -c autovacuum=off", "start")
    sql("CREATE TABLE stock (product int PRIMARY KEY, pieces int CHECK (pieces >= 0)); INSERT INTO stock VALUES (77, 5);"
        "CREATE TABLE orders (id bigint GENERATED ALWAYS AS IDENTITY (START 5001 CACHE 1) PRIMARY KEY, product int);"
        "CREATE TABLE payments (order_id bigint REFERENCES orders, cents int); CHECKPOINT")
    names = dict(line.split("|") for line in sql("SELECT pg_relation_filenode(c.oid), relname FROM pg_class c WHERE relname ~ '^(stock|orders|payments)'").splitlines())
    begin = sql("SELECT pg_current_wal_lsn()")
    first = session("web-2", ORDER[:3])
    second = session("web-3", ORDER)
    look("web-2 has lowered the stock and written its order. web-3 wants a stove too")
    first.send_signal(signal.SIGKILL)
    first.wait()
    second.stdin.close()
    second.wait()
    look("web-2 is killed. web-3 goes on")
    print("  order numbers:", sql("SELECT id FROM orders"))
    print("\nthe log of the database (pg_waldump)")
    dump = subprocess.run([f"{BIN}/pg_waldump", "-p", home + "/pg_wal", "-s", begin], capture_output=True, text=True).stdout
    for line in dump.splitlines():
        m = re.search(r"rmgr: (\w+) +len \(rec/tot\): +\d+/ +(\d+), tx: +(\d+), .*desc: (\w+)", line)
        if m and m[3] != "0":
            rel = re.search(r"rel \d+/\d+/(\d+)", line)
            print(f"  tx {m[3]}  {m[1]:12} {m[4]:12} {names.get(rel[1], '') if rel else '':14} {m[2]:>5} bytes")
finally:
    subprocess.run([f"{BIN}/pg_ctl", "-D", home, "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(home, ignore_errors=True)
