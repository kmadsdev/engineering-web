"""One hot order in PostgreSQL 17 under pgbench: how many attempts does a saved change need, and where is the ceiling?
Makes its own throwaway server. Run it alone: python3 hot.py attempts, python3 hot.py ceiling"""
import os, re, shutil, subprocess, sys, tempfile
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
D = tempfile.mkdtemp(prefix="pg-ad0742-")
CONN = ["-U", "ada", "-h", D]

def sql(text):
    r = subprocess.run([BIN + "/psql", *CONN, "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1", "postgres"], input=text, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    return r.stdout.strip()

def bench(script, seconds, clients, rate=None):
    path = D + "/script.sql"
    open(path, "w").write(script)
    r = subprocess.run([BIN + "/pgbench", *CONN, "-n", "-f", path, "-c", str(clients), "-j", "4", "-T", str(seconds), "--random-seed=42", "-r"] + (["-R", str(rate)] if rate else []) + ["postgres"],
                       capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    t = sum(float(x) for x in re.findall(r"^\s+([\d.]+)\s+\d+\s+\S", r.stdout.split("statement latencies")[1], re.M))       # mean ms of all lines of the script
    return int(re.search(r"actually processed: (\d+)", r.stdout)[1]) / seconds, t / 1000      # finished runs per second, seconds from reading to saving

READ = "SELECT version AS v FROM orders WHERE id = 1 \\gset\n\\sleep 20 ms\n"
SAVE = "UPDATE orders SET version = version + 1 WHERE id = 1 AND version = :v;\n"
LOCK = "BEGIN;\nSELECT version FROM orders WHERE id = {id} FOR UPDATE;\n\\sleep 20 ms\nUPDATE orders SET version = version + 1 WHERE id = {id};\nCOMMIT;\n"
ONE = "UPDATE orders SET version = version + 1, total = total + 1 WHERE id = {id} AND total + 1 <= budget;\n"
PICK = "\\set id random(1, 10)\n"

def attempts():
    print("tried/s  saved/s  real t ms  tried per saved  1/(1 - n t)")
    for rate in (10, 25, 50, 100, 200):         # pgbench -R lets them arrive at random moments
        before = int(sql("SELECT version FROM orders WHERE id = 1"))
        tried, t = bench(READ + SAVE, 8, 40, rate)
        saved = (int(sql("SELECT version FROM orders WHERE id = 1")) - before) / 8
        print(f"{tried:7.1f}  {saved:7.1f}  {t * 1000:9.1f}  {tried / saved:15.2f}  {1 / (1 - saved * t):11.2f}")

def ceiling():
    print("20 buyers without a pause                          saved/s")
    for name, script in (("lock 1 row, 20 ms of work inside", LOCK.format(id=1)), ("the same, spread over 10 rows", PICK + LOCK.format(id=":id")),
                         ("rule inside one UPDATE, 1 row", ONE.format(id=1)), ("rule inside one UPDATE, 10 rows", PICK + ONE.format(id=":id"))):
        print(f"{name:<48} {bench(script, 4, 20)[0]:9,.0f}")

try:
    subprocess.run([BIN + "/initdb", "-D", D + "/data", "-U", "ada", "--no-sync"], check=True, capture_output=True)
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-l", D + "/log", "-w", "-o", f"-c listen_addresses='' -k {D}", "start"], check=True, capture_output=True)
    sql("CREATE TABLE orders (id int PRIMARY KEY, version int NOT NULL, budget int NOT NULL, total int NOT NULL); INSERT INTO orders SELECT i, 7, 2000000000, 0 FROM generate_series(1, 10) i;")
    {"attempts": attempts, "ceiling": ceiling}[sys.argv[1]]()
finally:
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-m", "immediate", "stop"], capture_output=True); shutil.rmtree(D, ignore_errors=True)
