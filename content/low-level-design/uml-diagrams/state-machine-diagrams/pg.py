# Two programs move the same order in a real PostgreSQL 17.
# Run: python3 pg.py wait | arrows | race | retire      Makes its own throwaway server and removes it.
import os, signal, socket, subprocess, sys, tempfile, threading, time

BIN = next((p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin") if os.path.isdir(p)), None)
HERE = os.path.dirname(os.path.abspath(__file__))

class Session:
    """One psql that stays open: one program with its own connection."""
    def __init__(self, home, port):
        self.p = subprocess.Popen([f"{BIN}/psql", "-X", "-q", "-A", "-t", "-h", home, "-p", port, "-U", "shop", "-d", "postgres", "-v", "VERBOSITY=terse"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        self.ask("SET lock_timeout = '20s'")
    def send(self, sql):
        self.p.stdin.write(sql + ";\n\\echo changed :ROW_COUNT\n\\echo ---\n"); self.p.stdin.flush()
    def read(self):
        lines = []
        while True:
            line = self.p.stdout.readline()
            if not line: raise SystemExit("psql ended: " + " ".join(lines))
            if line == "---\n": return lines
            lines.append(line.strip())
    def ask(self, sql): self.send(sql); return self.read()
    def rows(self, sql): return int(self.ask(sql)[-1].split()[1])           # what UPDATE says: 0 or 1
    def one(self, sql): return self.ask(sql)[0]

def setup(s):
    s.ask("CREATE TABLE orders (id int PRIMARY KEY, state text NOT NULL, note text)")
    s.ask("CREATE TABLE arrow (state text, event text, after text, PRIMARY KEY (state, event))")
    with open(os.path.join(HERE, "build", "order.txt")) as f:
        for line in f:
            if line.strip() and not line.startswith("#"): s.ask("INSERT INTO arrow VALUES ('%s', '%s', '%s')" % tuple(line.split()))
    s.ask("INSERT INTO orders VALUES (5018, 'packed')")

def until_waiting(watch):
    """Waits for the state 'one session waits for a lock', not for a fixed time."""
    end = time.time() + 20
    while watch.one("SELECT count(*) FROM pg_stat_activity WHERE wait_event_type = 'Lock'") != "1":
        if time.time() > end: raise SystemExit("nobody waits")

def meet(one, two, watch, first, second, end="COMMIT", start="packed", level=None):
    """Program one has changed the order and hasn't committed yet. Program two comes, waits, and gets its answer."""
    watch.ask(f"UPDATE orders SET state = '{start}' WHERE id = 5018")
    if level: two.ask("BEGIN ISOLATION LEVEL " + level); two.ask("SELECT 1 FROM orders")
    one.ask("BEGIN"); assert one.rows(first) == 1
    two.send(second); until_waiting(watch); one.ask(end)
    out = two.read(); two.ask("ROLLBACK")
    return out[0].replace("ERROR:  ", "ERROR: "), watch.one("SELECT state FROM orders WHERE id = 5018")

SHIP = "UPDATE orders SET state = 'shipped' WHERE id = 5018 AND state = 'packed'"
CANCEL = "UPDATE orders SET state = 'canceled' WHERE id = 5018 AND state = 'packed'"

def wait(a, b, w):
    def say(n, how, end, answer, state): print(f"{n:3}{how:24}{end:10}{answer:61}{state}")
    say("", "", "hand_over", "cancel, which waited", "the order is")
    say("1", "READ COMMITTED", "COMMIT", *meet(a, b, w, SHIP, CANCEL))
    say("2", "READ COMMITTED", "ROLLBACK", *meet(a, b, w, SHIP, CANCEL, "ROLLBACK"))
    say("3", "REPEATABLE READ", "COMMIT", *meet(a, b, w, SHIP, CANCEL, level="REPEATABLE READ"))
    look, plain = "SELECT state FROM orders WHERE id = 5018", "UPDATE orders SET state = '%s' WHERE id = 5018"
    w.ask(plain % "packed"); a.ask("BEGIN"); b.ask("BEGIN"); assert a.one(look) == b.one(look) == "packed"
    a.ask(plain % "shipped"); a.ask("COMMIT"); n = b.rows(plain % "canceled"); b.ask("COMMIT")
    say("4", "SELECT, then UPDATE", "COMMIT", f"didn't wait, saw packed before, changed {n}", w.one(look))
    w.ask(plain % "packed"); a.ask("BEGIN"); b.ask("BEGIN"); a.one(look + " FOR UPDATE"); b.send(look + " FOR UPDATE"); until_waiting(w)
    a.ask(plain % "shipped"); a.ask("COMMIT"); seen = b.read()[0]; b.ask("ROLLBACK")
    say("5", "SELECT ... FOR UPDATE", "COMMIT", f"sees {seen}, stops", w.one(look))

JOIN = "UPDATE orders o SET state = t.after FROM arrow t WHERE o.id = 5018 AND t.state = o.state AND t.event = '%s'"

def arrows(a, b, w):
    def say(first, answer, state): print(f"{first:36}{answer:12}{state}")
    say("while cancel waits, the other does", "cancel", "the order is")
    say("pack, COMMIT", *meet(a, b, w, JOIN % "pack", JOIN % "cancel", start="paid"))
    w.ask("UPDATE orders SET state = 'packed' WHERE id = 5018")
    say("nothing: cancel once more", f"changed {b.rows(JOIN % 'cancel')}", w.one("SELECT state FROM orders WHERE id = 5018"))
    say("pack, ROLLBACK", *meet(a, b, w, JOIN % "pack", JOIN % "cancel", "ROLLBACK", start="paid"))
    say("write only a note, COMMIT", *meet(a, b, w, "UPDATE orders SET note = 'a gift' WHERE id = 5018", JOIN % "cancel", start="paid"))
    # the step and its line in the history, in one statement
    w.ask("CREATE TABLE history (id int, before text, event text, after text)"); w.ask("UPDATE orders SET state = 'paid' WHERE id = 5018")
    for event in ("pack", "hand_over", "cancel"):
        a.ask("WITH step AS (%s RETURNING o.id, t.state, t.event, t.after) INSERT INTO history SELECT * FROM step" % (JOIN % event))
    print("history of pack, hand_over, cancel:", ", ".join(w.ask("SELECT * FROM history")[:-1]))

def race(a, b, w, n=1000, runs=5):
    def both(how):
        w.ask("TRUNCATE orders"); w.ask(f"INSERT INTO orders SELECT i, 'packed' FROM generate_series(1, {n}) i")
        gate, deeds = threading.Barrier(2, timeout=60), [[0] * n, [0] * n]
        def program(me, s, after):
            for i in range(n):
                gate.wait()
                if how == "look, then write":
                    if s.one(f"SELECT state FROM orders WHERE id = {i + 1}") == "packed":
                        s.ask(f"UPDATE orders SET state = '{after}' WHERE id = {i + 1}"); deeds[me][i] = 1
                else: deeds[me][i] = s.rows(f"UPDATE orders SET state = '{after}' WHERE id = {i + 1} AND state = 'packed'")
        crew = [threading.Thread(target=program, args=x) for x in ((0, a, "shipped"), (1, b, "canceled"))]
        [t.start() for t in crew]; [t.join() for t in crew]
        sums = [x + y for x, y in zip(*deeds)]
        assert len(sums) == n and 0 not in sums
        return sums.count(2)
    for how in ("look, then write", "write under a condition"):
        wrong = [both(how) for _ in range(runs)]
        if how.startswith("write"): assert wrong == [0] * runs
        print(f"{how:24} of {n} orders both refunded and shipped: {min(wrong)} to {max(wrong)} in {runs} runs")

def retire(a, b, w):
    w.ask("INSERT INTO orders SELECT i, 'on_hold' FROM generate_series(10001, 50000) i")
    a.ask("BEGIN"); a.ask("UPDATE orders SET state = 'canceled' WHERE id = 10007 AND state = 'on_hold'")      # a customer, at the same time
    move = "UPDATE orders SET state = 'paid' WHERE id IN (SELECT id FROM orders WHERE state = 'on_hold' LIMIT 1000 FOR UPDATE SKIP LOCKED)"
    moved = []
    while True:
        moved.append(b.rows(move))
        if not moved[-1]: break
    print(f"{len(moved) - 1} batches, {sum(moved)} rows moved, the last batch {moved[-2]}")
    left = "SELECT count(*) FROM orders WHERE state = 'on_hold'"
    print("still on_hold:", w.one(left), "(a customer is at work on it)")
    a.ask("COMMIT"); print("after their commit:", w.one(left), "| that order is", w.one("SELECT state FROM orders WHERE id = 10007"))
    w.ask("INSERT INTO orders VALUES (50001, 'on_hold')"); print("a forgotten old program puts order 50001 on_hold")
    b.ask("ALTER TABLE orders ADD CONSTRAINT no_hold CHECK (state <> 'on_hold') NOT VALID"); print("the rule for new rows is on")
    print("it tries 50002:   ", a.ask("INSERT INTO orders VALUES (50002, 'on_hold')")[0])
    print("a note on 50001:  ", a.ask("UPDATE orders SET note = 'call back' WHERE id = 50001")[0])
    print("check the old rows:", b.ask("ALTER TABLE orders VALIDATE CONSTRAINT no_hold")[0])
    print("move it:          ", b.rows(move), "row | check again:", "ok" if "ERROR" not in b.ask("ALTER TABLE orders VALIDATE CONSTRAINT no_hold")[0] else "ERROR")

if __name__ == "__main__":
    what = {"wait": wait, "arrows": arrows, "race": race, "retire": retire}.get(sys.argv[1] if len(sys.argv) > 1 else "")
    if not what: sys.exit("say wait, arrows, race or retire")
    if not BIN: sys.exit("this program needs PostgreSQL 17")
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    with socket.socket() as s: s.bind(("127.0.0.1", 0)); port = str(s.getsockname()[1])
    assert port != "5432"
    with tempfile.TemporaryDirectory(prefix="sm-", dir="/tmp") as home:             # its socket lies in here, never in /tmp itself
        data = os.path.join(home, "data")
        subprocess.run([f"{BIN}/initdb", "-D", data, "-A", "trust", "-U", "shop", "--locale=C", "-E", "UTF8"], check=True, stdout=subprocess.DEVNULL, timeout=60)
        sessions = []
        try:
            subprocess.run([f"{BIN}/pg_ctl", "-D", data, "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home} -p {port} -c fsync=off", "-w", "start"],
                           check=True, stdout=subprocess.DEVNULL, timeout=60)
            sessions = [Session(home, port) for _ in range(3)]
            where = sessions[0].one("SHOW data_directory")
            if os.path.realpath(where) != os.path.realpath(data): sys.exit("this is not my own server, nothing was written")
            setup(sessions[2]); what(*sessions)
        finally:
            for s in sessions: s.p.kill(); s.p.wait()
            subprocess.run([f"{BIN}/pg_ctl", "-D", data, "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
