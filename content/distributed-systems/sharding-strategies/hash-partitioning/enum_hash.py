# The same word, two databases, two hashes: a hash-partitioned table on an enum column in PostgreSQL.
# Makes a throwaway server in a temporary folder. Run: python3 enum_hash.py   Needs PostgreSQL 17 (PGBIN = its bin folder).
import atexit, os, signal, subprocess, sys, tempfile
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
os.environ["LC_ALL"] = "C"
home = tempfile.TemporaryDirectory(dir="/tmp", prefix="enum")        # a short path: the socket's name has a limit

def run(tool, *args, text=None):
    r = subprocess.run([f"{BIN}/{tool}", *args], input=text, capture_output=True, text=True, timeout=60)
    return r.stdout.strip() or r.stderr.strip()

def sql(db, text):
    return run("psql", "-h", home.name, "-U", "ada", "-d", db, "-XAtq", "-F", " ", text=text)

def stop():
    run("pg_ctl", "-D", f"{home.name}/d", "-m", "immediate", "-w", "stop")

signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
run("initdb", "-D", f"{home.name}/d", "-U", "ada", "-A", "trust", "-N")
atexit.register(stop)
subprocess.run([f"{BIN}/pg_ctl", "-D", f"{home.name}/d", "-w", "-l", f"{home.name}/log", "-o",
                f"-c listen_addresses='' -k {home.name}", "start"], stdout=subprocess.DEVNULL, check=True, timeout=60)
TABLE = """CREATE TYPE status AS ENUM ('open', 'paid', 'sent', 'returned');
CREATE TABLE orders (id int, status status) PARTITION BY HASH (status);
""" + "".join(f"CREATE TABLE orders_{r} PARTITION OF orders FOR VALUES WITH (MODULUS 4, REMAINDER {r});\n" for r in range(4))
sql("postgres", "CREATE DATABASE old_shop")
sql("postgres", "CREATE DATABASE new_shop")
sql("new_shop", "CREATE TYPE color AS ENUM ('red', 'blue')")          # something else was there first
for db in "old_shop", "new_shop":
    sql(db, TABLE + "INSERT INTO orders VALUES (1, 'open'), (2, 'paid'), (3, 'sent'), (4, 'returned')")
    print(db + ":", sql(db, "SELECT string_agg(status || ' in ' || tableoid::regclass, ', ' ORDER BY id) FROM orders"))
where = sql("old_shop", "SELECT tableoid::regclass FROM orders WHERE status = 'open'")
print(f"load 'open' into {where} of the new shop:")
print("  " + sql("new_shop", f"INSERT INTO {where} VALUES (1, 'open')").splitlines()[0])
dump = run("pg_dump", "-h", home.name, "-U", "ada", "--data-only", "old_shop")
print("pg_dump 17 writes:", *sorted({line.split(" FROM")[0] for line in dump.splitlines() if line.startswith("COPY")}))
