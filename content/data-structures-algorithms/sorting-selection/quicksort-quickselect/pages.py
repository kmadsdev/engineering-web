# A list in pages of ten, sorted by a column with many equal values, in PostgreSQL. python3 pages.py
import atexit
import pathlib
import random
import shutil
import subprocess
import sys
import tempfile

BIN = "/opt/homebrew/opt/postgresql@17/bin/" if pathlib.Path("/opt/homebrew/opt/postgresql@17/bin").exists() else ""
if not (BIN or shutil.which("initdb")):
    sys.exit("This program needs PostgreSQL (initdb, pg_ctl and psql).")
D = tempfile.mkdtemp(prefix="pg", dir="/tmp")
atexit.register(shutil.rmtree, D, ignore_errors=True)
atexit.register(subprocess.run, [BIN + "pg_ctl", "-D", D + "/d", "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run([BIN + "initdb", "-D", D + "/d", "-U", "me", "-A", "trust", "--no-sync"], check=True, stdout=subprocess.DEVNULL)
subprocess.run([BIN + "pg_ctl", "-D", D + "/d", "-w", "-l", D + "/log", "-o", f"-c listen_addresses='' -k {D}", "start"], check=True, stdout=subprocess.DEVNULL)


def ask(sql):
    p = subprocess.run([BIN + "psql", "-h", D, "-U", "me", "-d", "postgres", "-XAtq", "-c", sql], capture_output=True, text=True, check=True)
    return p.stdout.split("\n")[:-1]


random.seed(1)
medals = [0] * 220 + [1] * 100 + [2] * 50 + [3] * 20 + [4] * 10
random.shuffle(medals)
ask("CREATE TABLE child (id int PRIMARY KEY, medals int)")
ask("INSERT INTO child VALUES " + ",".join(f"({i},{m})" for i, m in enumerate(medals, 1)))
print("PostgreSQL", ask("SHOW server_version")[0].split()[0])
for order in ("medals DESC", "medals DESC, id"):
    pages = [ask(f"SELECT id FROM child ORDER BY {order} LIMIT 10 OFFSET {10 * p}") for p in range(40)]
    shown = [i for page in pages for i in page]
    print(f"\nORDER BY {order} LIMIT 10 OFFSET 0, 10, 20 and so on: {len(shown)} rows on 40 pages")
    print("  page 2:", *pages[1])
    print("  page 3:", *pages[2])
    print("  on both:", *(sorted(set(pages[1]) & set(pages[2]), key=int) or ["nobody"]))
    print(f"  children shown more than once: {sum(shown.count(i) > 1 for i in set(shown))}, never shown: {400 - len(set(shown))}")
for line in ask("EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) SELECT id FROM child ORDER BY medals DESC LIMIT 10 OFFSET 10")[:4]:
    print(line)
for line in ask("EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) SELECT id FROM child ORDER BY medals DESC LIMIT 10 OFFSET 390")[:4]:
    print(line)
