"""Two buyers add a line of $400 at the same moment in PostgreSQL 17. Which protection notices it, at which isolation level?
Makes its own throwaway server, every wait ends after 5 s. Run: python3 levels.py"""
import os, shutil, subprocess, sys, tempfile, time
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
D = tempfile.mkdtemp(prefix="pg-ad0742-")
PSQL = [BIN + "/psql", "-U", "ada", "-h", D, "-X", "-q", "-A", "-t", "-v", "VERBOSITY=sqlstate", "postgres"]
RESET = """DROP TABLE IF EXISTS order_lines, orders;
CREATE TABLE orders (id int PRIMARY KEY, version int, budget int); CREATE TABLE order_lines (order_id int, price int);
INSERT INTO orders VALUES (1, 7, 2000); INSERT INTO order_lines SELECT 1, 300 FROM generate_series(1, 5);"""
SUM = "SELECT sum(price) FROM order_lines WHERE order_id = 1;"
KEY = "SELECT 'locked' FROM orders WHERE id = 1 FOR UPDATE;"
CARD = "UPDATE orders SET version = version + 1 WHERE id = 1 AND version = 7 RETURNING 'raised';"
RAISE = "UPDATE orders SET version = version + 1 WHERE id = 1 RETURNING 'raised';"
ONE = "UPDATE orders SET version = version + 1 WHERE id = 1 AND 400 + (SELECT sum(price) FROM order_lines WHERE order_id = 1) <= budget RETURNING 'raised';"

def sql(text): return subprocess.run(PSQL, input=text, capture_output=True, text=True, timeout=10).stdout.strip()

class Buyer:
    def __init__(self, name, level):
        self.name, self.log = name, open(f"{D}/{name}.out", "w"); self.out = open(f"{D}/{name}.out")
        self.p = subprocess.Popen(PSQL, stdin=subprocess.PIPE, stdout=self.log, stderr=subprocess.STDOUT, text=True)
        self.ask(f"SET application_name = '{name}'; SET statement_timeout = '5s'; BEGIN ISOLATION LEVEL {level};")
    def send(self, text): self.p.stdin.write(text + "\n\\echo READY\n"); self.p.stdin.flush()
    def answer(self, or_blocked=False):         # None: the statement waits for a lock
        text, end = "", time.time() + 8
        while not text.endswith("READY\n"):
            if time.time() > end: sys.exit(self.name + " got no answer")
            if or_blocked and sql(f"SELECT count(*) FROM pg_stat_activity WHERE application_name = '{self.name}' AND wait_event_type = 'Lock'") == "1": return None
            time.sleep(0.005); text += self.out.read()
        return text.replace("READY\n", "").strip()
    def ask(self, text): self.send(text); return self.answer()
    def finish(self, first, total, write):      # decide in the program, then save
        if "ERROR" in first or (write is None and first != "raised"): return self.end(first)
        if write is not None:
            total = total or self.ask(SUM)
            if int(total) + 400 > 2000: return self.end("refused")
            if write:
                got = self.ask(write)
                if got != "raised": return self.end(got)
        got = self.ask("INSERT INTO order_lines VALUES (1, 400);") + self.ask("COMMIT;")
        return self.end(got) if got else self.end("saved")
    def end(self, what):
        self.ask("ROLLBACK;"); self.p.stdin.close(); self.p.wait(timeout=5)
        return "0 rows" if not what else "error " + what.split()[-1] if "ERROR" in what else what

def play(name, level, first, write):            # write: SQL for the root, "" = root stays untouched, None = `first` has checked the rule
    sql(RESET)
    a, b = Buyer("ronja", level), Buyer("emil", level)
    a1 = a.ask(first) if first else ""; at = a.ask(SUM) if write is not None else None
    if first: b.send(first); b1 = b.answer(or_blocked=True)
    else: b1 = ""
    bt = b.ask(SUM) if write is not None and b1 is not None else None
    assert a.finish(a1, at, write) == "saved"
    if b1 is None: b1 = b.answer()
    print(f"{name:<34} {level:<16} {b.finish(b1, bt, write):<12} {sql(SUM):>5}")

try:
    subprocess.run([BIN + "/initdb", "-D", D + "/data", "-U", "ada", "--no-sync"], check=True, capture_output=True)
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-l", D + "/log", "-w", "-o", f"-c listen_addresses='' -k {D}", "start"], check=True, capture_output=True)
    print(f"{'what both buyers do':<34} {'isolation level':<16} {'Emil':<12} lines")
    RC, RR, S = "READ COMMITTED", "REPEATABLE READ", "SERIALIZABLE"
    for level in (RC, RR, S): play("insert a line, root untouched", level, "", "")
    for level in (RC, RR): play("raise version where version = 7", level, "", CARD)
    for level in (RC, RR): play("FOR UPDATE, root untouched", level, KEY, "")
    play("FOR UPDATE, then raise version", RR, KEY, RAISE)
    play("one UPDATE that sums the lines", RC, ONE, None)
finally:
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-m", "immediate", "stop"], capture_output=True); shutil.rmtree(D, ignore_errors=True)
