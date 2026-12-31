"""A queue in one PostgreSQL table: a worker takes receipt 7001 and gets kill -9. Then the price of dead rows.
Run: python3 sql_queue.py      It makes its own throwaway cluster in /tmp/pg-ad08-sql_queue (Unix socket only) and removes it."""
import os, shutil, subprocess, sys, time
BIN, D = "/opt/homebrew/opt/postgresql@17/bin/", "/tmp/pg-ad08-" + os.path.basename(sys.argv[0])[:-3]
TAKE = "SELECT order_id FROM receipts ORDER BY id LIMIT 1 FOR UPDATE SKIP LOCKED;"

class Session:                                   # one psql process = one connection = one worker
    def __init__(self):
        self.p = subprocess.Popen([BIN + "psql", "-h", D, "-XAtq", "postgres"], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1)
    def ask(self, sql):
        self.p.stdin.write(sql + "\n\\echo END\n"); self.p.stdin.flush()
        return list(iter(lambda: self.p.stdout.readline().strip(), "END"))

def rows(s, title):
    print(title); [print("   ", r) for r in s.ask("SELECT order_id, attempts, xmax <> 0 AS marked FROM receipts ORDER BY id;")]

def pages(s):                                    # pages touched by one take, from EXPLAIN
    plan = s.ask("BEGIN; EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF) " + TAKE + " ROLLBACK;")
    line = next(l for l in plan if "Buffers" in l)
    return sum(int(w.split("=")[1]) for w in line.split() if w.startswith(("hit=", "read=")))

def start():
    stop()
    subprocess.run([BIN + "initdb", "-D", D, "-A", "trust"], stdout=subprocess.DEVNULL, check=True)
    subprocess.run([BIN + "pg_ctl", "-D", D, "-l", D + "/log", "-w", "-o", f"-c listen_addresses='' -k {D}", "start"],
                   stdout=subprocess.DEVNULL, check=True)

def stop():
    if os.path.exists(D): subprocess.run([BIN + "pg_ctl", "-D", D, "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(D, ignore_errors=True)

def main():
    a, b, old = Session(), Session(), Session()
    b.ask("CREATE TABLE receipts (id bigserial PRIMARY KEY, order_id bigint, attempts int DEFAULT 0, body text);"
          "INSERT INTO receipts (order_id, body) SELECT 7000 + g, repeat('x', 1900) FROM generate_series(1, 3) g;")
    print("worker A takes", a.ask("BEGIN; " + TAKE)[0], "and counts the attempt")
    a.ask("UPDATE receipts SET attempts = attempts + 1 WHERE order_id = 7001;")
    print("worker B takes", b.ask("BEGIN; " + TAKE)[0], "and finishes it")
    b.ask("DELETE FROM receipts WHERE order_id = 7002; COMMIT;")
    rows(b, "rows while A works (order | attempts | marked by a transaction)")
    a.p.kill(); t = time.perf_counter()          # SIGKILL: no handler runs, the kernel closes the socket
    while b.ask("BEGIN; " + TAKE)[0] != "7001": b.ask("ROLLBACK;")
    print(f"kill -9 A. B has 7001 after {1000 * (time.perf_counter() - t):.1f} ms")
    b.ask("ROLLBACK;"); rows(b, "rows after the crash")
    b.ask("INSERT INTO receipts (order_id, body) SELECT 7003 + g, repeat('x', 1900) FROM generate_series(1, 100000) g;")
    print("pages read by one take, 100,002 receipts waiting:", pages(b))
    old.ask("BEGIN ISOLATION LEVEL REPEATABLE READ; SELECT 1 FROM receipts LIMIT 1;")
    b.ask("DELETE FROM receipts WHERE id <= 100000;")
    print("100,000 done while a report holds an old snapshot:", pages(b), "pages, second take", pages(b))
    old.ask("COMMIT;"); b.ask("VACUUM receipts;")
    print("report ended, vacuum ran:", pages(b), "pages")

if __name__ == "__main__":
    start()
    try: main()
    finally: stop()
