"""What PostgreSQL's log says about a price change. Starts its own server in a temporary folder.
Run: python3 log.py       (needs PostgreSQL 17, set PGBIN if it's elsewhere)"""
import os, subprocess, tempfile, shutil
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
home = tempfile.mkdtemp(prefix="inv", dir="/tmp")

class Session:
    """One open connection, so that two transactions can overlap."""
    def __init__(self):
        self.p = subprocess.Popen([f"{BIN}/psql", "-h", home, "-XqAt", "postgres"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    def __call__(self, sql):
        self.p.stdin.write(sql + ";\n\\echo end\n"); self.p.stdin.flush()
        return [l.rstrip() for l in iter(self.p.stdout.readline, "end\n")]

def events(a, keep=("table",)):
    for line in a("SELECT lsn || ' ' || data FROM pg_logical_slot_get_changes('cache', NULL, NULL)"):
        print("   ", line)

try:
    subprocess.run([f"{BIN}/initdb", "-D", f"{home}/d", "-A", "trust", "--no-sync"], check=True, capture_output=True)
    subprocess.run([f"{BIN}/pg_ctl", "-D", f"{home}/d", "-w", "-l", f"{home}/log", "-o", f"-c listen_addresses='' -k {home} -c wal_level=logical -c timezone=UTC", "start"], check=True, capture_output=True)
    a, b = Session(), Session()
    a("CREATE TABLE product (id int PRIMARY KEY, category text, price int, version int DEFAULT 7, changed timestamptz DEFAULT now())")
    a("INSERT INTO product VALUES (88121, 'shoes', 59), (88200, 'shoes', 45), (90001, 'lamps', 30)")
    a("CHECKPOINT"); a("SELECT pg_switch_wal()")             # begin a new log file, so that the positions are the same in each run
    a("SELECT pg_create_logical_replication_slot('cache', 'test_decoding')")
    print("1  one price change"); a("UPDATE product SET price = 49, version = 8 WHERE id = 88121"); events(a)
    print("2  a change that is taken back"); a("BEGIN; UPDATE product SET price = 1; ROLLBACK"); events(a)
    print("3  SQL typed by hand, one line for a whole category"); a("UPDATE product SET price = price - 4, version = version + 1 WHERE category = 'shoes'"); events(a)
    print("4  the lamp is changed first and committed last")
    a("BEGIN"); a("UPDATE product SET price = 31, version = 8 WHERE id = 90001"); b("UPDATE product SET price = 44, version = 10 WHERE id = 88121"); a("COMMIT"); events(a)
    print("5  two writers of one row, the one that began first commits last")
    a("BEGIN"); a("SELECT now()"); b("SELECT pg_sleep(0.01)")
    b("UPDATE product SET price = 43, version = version + 1, changed = now() WHERE id = 88121")
    first = b("SELECT price, version, to_char(changed, 'SS.MS') FROM product WHERE id = 88121")[0]
    a("UPDATE product SET price = 47, version = version + 1, changed = now() WHERE id = 88121"); a("COMMIT")
    last = b("SELECT price, version, to_char(changed, 'SS.MS') FROM product WHERE id = 88121")[0]
    print("    price|version|changed:  first commit", first, "  last commit", last)
    a("SELECT * FROM pg_logical_slot_get_changes('cache', NULL, NULL)")
    print("6  nobody listens for a while")
    b("NOTIFY cache, 'card:88121'"); a("LISTEN cache"); heard = [l for l in a("SELECT 1") if "notification" in l]
    b("UPDATE product SET price = 49, version = version + 1 WHERE id = 88121")
    print("    messages that a late LISTEN gets:", len(heard)); print("    rows that a late reader of the log gets:", len([l for l in a("SELECT data FROM pg_logical_slot_peek_changes('cache', NULL, NULL)") if "UPDATE" in l]))
    commit = a("SELECT lsn FROM pg_logical_slot_peek_changes('cache', NULL, NULL) WHERE data LIKE 'COMMIT%' ORDER BY lsn DESC LIMIT 1")[0]
    a(f"SELECT pg_replication_slot_advance('cache', '{commit}')")
    print("    rows that it gets again after it has moved the bookmark:", len([l for l in a("SELECT data FROM pg_logical_slot_peek_changes('cache', NULL, NULL)") if "UPDATE" in l]))
    a("CREATE TABLE filler (x text); INSERT INTO filler SELECT repeat('x', 1000) FROM generate_series(1, 100000)")
    print("    log kept for a reader that doesn't come:", a("SELECT pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) FROM pg_replication_slots")[0], "after 100,000 rows of 1 KB")
finally:
    subprocess.run([f"{BIN}/pg_ctl", "-D", f"{home}/d", "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(home, ignore_errors=True)
