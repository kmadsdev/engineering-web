"""Two sessions change one order in PostgreSQL 17, then: what does it cost to load an order of N lines?
Makes its own throwaway server. Run it alone: python3 pg.py race, python3 pg.py load"""
import os, re, shutil, statistics, subprocess, sys, tempfile, time
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")
D = tempfile.mkdtemp(prefix="pg-ad0742-")
PSQL = [BIN + "/psql", "-U", "ada", "-h", D, "-X", "-v", "ON_ERROR_STOP=1", "postgres"]
SCHEMA = """
CREATE TABLE orders (id bigint PRIMARY KEY, version int NOT NULL, budget int NOT NULL, total int NOT NULL CHECK (total <= budget));
CREATE TABLE order_lines (order_id bigint REFERENCES orders, line int, sku text NOT NULL, price int NOT NULL, PRIMARY KEY (order_id, line));
INSERT INTO orders VALUES (8414126, 7, 2000, 1500);
INSERT INTO order_lines SELECT 8414126, i, 'shoes', 300 FROM generate_series(1, 5) i;"""

def sql(text):
    r = subprocess.run(PSQL + ["-q", "-A", "-t"], input=text, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    return r.stdout.strip()

class Session:                                  # one psql that stays open, like the connection of one app server
    def __init__(self, name):
        self.name, self.log = name, open(f"{D}/{name}.out", "a")     # psql appends, we read with a handle of our own
        self.answers = open(f"{D}/{name}.out"); self.p = subprocess.Popen(PSQL + ["-P", "footer=off"], stdin=subprocess.PIPE, stdout=self.log, stderr=subprocess.STDOUT, text=True)
        self.send(f"SET application_name = '{name}';"); self.answer()
    def send(self, text):
        self.p.stdin.write(text + "\n\\echo READY\n"); self.p.stdin.flush()
    def answer(self):                           # wait for a state, not for a time
        out = ""
        while not out.endswith("READY\n"):
            time.sleep(0.005); out += self.answers.read()
        return out.replace("READY\n", "").strip("\n")
    def say(self, text):
        print(f"{self.name}=> {text}"); self.send(text); print(self.answer())

def race():
    sql(SCHEMA)
    a, b = Session("ronja"), Session("emil")
    read = "SELECT version, budget, total FROM orders WHERE id = 8414126;"
    save = "UPDATE orders SET total = 1900, version = 8 WHERE id = 8414126 AND version = 7;"
    a.say(read); b.say(read)
    a.say("BEGIN;"); a.say(save)
    a.say("INSERT INTO order_lines VALUES (8414126, 6, 'jerseys', 400);")
    b.say("BEGIN;")
    print(f"emil=> {save}"); b.send(save)
    while sql("SELECT count(*) FROM pg_stat_activity WHERE application_name = 'emil' AND wait_event_type = 'Lock'") != "1": time.sleep(0.005)
    print("(no answer: " + sql("SELECT 'waits for ' || wait_event_type || ' ' || wait_event FROM pg_stat_activity WHERE application_name = 'emil'") + ")")
    print("a third session sees the old row, with the lock inside it:")
    print(subprocess.run(PSQL + ["-P", "footer=off", "-c", "SELECT xmin, xmax, version, total FROM orders;"], capture_output=True, text=True).stdout.strip("\n"))
    a.say("COMMIT;")
    print("(emil's answer arrives now)"); print(b.answer())
    b.say("ROLLBACK;"); b.say(read)
    assert sql("SELECT sum(price) FROM order_lines") == "1900"

def load():
    sql(SCHEMA)
    sizes = (1, 10, 100, 1000, 4000, 10000)
    for n in sizes:
        sql(f"INSERT INTO orders VALUES ({n}, 7, 2000000000, {n}); INSERT INTO order_lines SELECT {n}, i, 'sku-' || lpad(i::text, 12, '0'), 1 FROM generate_series(1, {n}) i;")
    sql("VACUUM ANALYZE;")
    print("lines  whole order ms  root only ms")
    for n in sizes:
        def ms(query):                          # as the client sees it, answer included: median of 41 after 9 to warm up
            out = subprocess.run(PSQL + ["-q"], input="\\timing on\n\\o /dev/null\n" + query * 50, capture_output=True, text=True).stdout
            return statistics.median([float(x) for x in re.findall(r"Time: ([\d.]+) ms", out)][9:])
        whole = ms(f"SELECT line, sku, price FROM order_lines WHERE order_id = {n} ORDER BY line;\n")
        root = ms(f"SELECT version, budget, total FROM orders WHERE id = {n};\n")
        print(f"{n:>5}  {whole:>14.2f}  {root:>12.2f}")

try:
    subprocess.run([BIN + "/initdb", "-D", D + "/data", "-U", "ada", "--no-sync"], check=True, capture_output=True)
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-l", D + "/log", "-w", "-o", f"-c listen_addresses='' -k {D}", "start"], check=True, capture_output=True)
    {"race": race, "load": load}[sys.argv[1]]()
finally:
    subprocess.run([BIN + "/pg_ctl", "-D", D + "/data", "-m", "immediate", "stop"], capture_output=True); shutil.rmtree(D, ignore_errors=True)
