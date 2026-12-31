# Slot 563 moves between two real PostgreSQL servers while four programs take money from its accounts.
# Needs the programs of PostgreSQL 17 (PGBIN, or in the PATH). Run: python3 pgmove.py copy | stream | quick | trap | abort | gate
# The servers live in a folder that disappears afterwards. They listen on no network, only on a socket in that folder.
import atexit, os, shutil, signal, socket, struct, subprocess, sys, tempfile, threading, time

BIN = os.environ.get("PGBIN") or next((p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin")
                                       if os.path.exists(p + "/initdb")), os.path.dirname(shutil.which("initdb") or ""))
ROOT = tempfile.mkdtemp(prefix="pgmove")
SETTINGS = {"listen_addresses": "", "autovacuum": "off", "checkpoint_timeout": "1h", "shared_buffers": "64MB",
            "max_wal_size": "4GB", "wal_level": "logical", "wal_sync_method": "open_datasync", "logging_collector": "off", "log_min_messages": "warning"}

def tool(name, *args, check=True):
    env = dict(os.environ, LC_ALL="C", TZ="UTC")
    r = subprocess.run([os.path.join(BIN, name), *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=50)
    if check and r.returncode:
        sys.exit(f"{name} failed:\n{r.stdout.decode()}")
    return r.stdout.decode()

class Conn:
    """A connection in PostgreSQL's own protocol: each message is one letter, a length and the content."""
    def __init__(self, folder, seconds=50, **options):
        self.s = socket.socket(socket.AF_UNIX); self.s.settimeout(seconds); self.s.connect(folder + "/.s.PGSQL.5432")
        words = dict(user="ada", database="postgres", **options)
        body = struct.pack(">i", 196608) + b"".join(k.encode() + b"\0" + v.encode() + b"\0" for k, v in words.items()) + b"\0"
        self.s.sendall(struct.pack(">i", len(body) + 4) + body)
        self.answer()
    def exactly(self, n):
        data = b""
        while len(data) < n:
            more = self.s.recv(n - len(data))
            if not more: raise ConnectionError("server closed the connection")
            data += more
        return data
    def answer(self):
        rows, error = [], None
        while True:
            kind, size = struct.unpack(">ci", self.exactly(5)); body = self.exactly(size - 4)
            if kind == b"D":
                row, at = [], 2
                for _ in range(struct.unpack(">h", body[:2])[0]):
                    n, = struct.unpack(">i", body[at:at + 4]); at += 4
                    row.append(None if n < 0 else body[at:at + n].decode()); at += max(n, 0)
                rows.append(row)
            elif kind == b"E": error = {p[:1].decode(): p[1:].decode() for p in body.split(b"\0") if p}
            elif kind == b"Z": break
        if error: raise RuntimeError("ERROR:  " + error["M"] + ("\nDETAIL:  " + error["D"] if "D" in error else ""))
        return rows
    def ask(self, sql):
        self.start(sql); return self.answer()
    def start(self, sql):
        body = sql.encode() + b"\0"; self.s.sendall(b"Q" + struct.pack(">i", len(body) + 4) + body)
    def one(self, sql): return self.ask(sql)[0][0]

class Server:
    def __init__(self, name):
        self.name, self.dir, self.door = name, f"{ROOT}/{name}", f"{ROOT}/{name}.s"     # data, and the folder of its socket
        os.makedirs(self.door, exist_ok=True)
    def set(self, **values):
        with open(self.dir + "/postgresql.auto.conf", "a") as f:
            f.writelines(f"{k} = '{v}'\n" for k, v in values.items())
    def start(self):
        text = tool("pg_ctl", "-D", self.dir, "-w", "-l", self.dir + ".log", "-o", f"-k {self.door}", "start", check=False)
        if "server started" not in text: sys.exit(text + open(self.dir + ".log").read()[-1500:])
    def stop(self, how="fast"): tool("pg_ctl", "-D", self.dir, "-m", how, "-w", "stop", check=False)
    def connect(self, **options): return Conn(self.door, **options)


ROWS, PAID = 200_000, 1
TABLES = """CREATE TABLE account (slot int, id int, balance bigint NOT NULL, note text, PRIMARY KEY (slot, id));
CREATE TABLE slot_owner (slot int PRIMARY KEY, here boolean NOT NULL, epoch int NOT NULL);"""
# One transaction: take the slot's lock together with all others who pay, then pay. If the slot isn't here, nothing is changed.
PAY = """BEGIN; SELECT pg_advisory_xact_lock_shared(563);
UPDATE account SET balance = balance - 1 WHERE slot = 563 AND id = %d
   AND EXISTS (SELECT 1 FROM slot_owner WHERE slot = 563 AND here FOR SHARE) RETURNING balance; COMMIT"""
CLOSE = """BEGIN; SET LOCAL lock_timeout = '2s'; SELECT pg_advisory_xact_lock(563);
UPDATE slot_owner SET here = false, epoch = 8 WHERE slot = 563 AND epoch < 8; COMMIT"""
OPEN = "UPDATE slot_owner SET here = true, epoch = 8 WHERE slot = 563 AND epoch < 8"
DELETE = "DELETE FROM account WHERE slot = 563 AND EXISTS (SELECT 1 FROM slot_owner WHERE slot = 563 AND NOT here AND epoch = %d)"

def server(name):
    s = Server(name); tool("initdb", "-D", s.dir, "-U", "ada", "-A", "trust", "-N", "--no-locale", "-E", "UTF8")
    s.set(**SETTINGS); s.start(); atexit.register(s.stop, "immediate"); return s

class Payer(threading.Thread):
    """A program that pays from random accounts, one payment after the other, first at the server that its map names."""
    def __init__(self, n, doors, the_map):
        super().__init__(daemon=True); self.n, self.map = n, the_map; self.at = [d.connect() for d in doors]
        self.done, self.refused, self.gap, self.go = 0, 0, 0.0, True
    def run(self):
        k, last = self.n, time.monotonic()
        while self.go:
            k = (k * 48271) % 2147483647                    # the next account, by a simple random rule
            row = self.at[self.map[0]].ask(PAY % (k % ROWS))
            if len(row) < 2:                                  # the slot isn't here (or not yet)
                self.refused += 1; time.sleep(0.001); continue
            now = time.monotonic(); self.gap = max(self.gap, now - last); last = now; self.done += 1
            time.sleep(0.004)

def wait(what, seconds=40):
    end = time.monotonic() + seconds
    while not what():
        if time.monotonic() > end: sys.exit("waited too long")
        time.sleep(0.002)

def gate():
    """How long does closing take if 16 programs hold the slot for 20 ms each, one payment after the other?"""
    s = server("shard3"); c = s.connect(); c.ask(TABLES + "INSERT INTO slot_owner VALUES (563, true, 7)"); go = [True]
    def hold(sql):
        mine = s.connect()
        while go[0]: mine.ask(f"BEGIN; {sql}; SELECT pg_sleep(0.02); COMMIT")
    for name, sql, close in (("line held with FOR SHARE", "SELECT 1 FROM slot_owner WHERE slot = 563 FOR SHARE", "UPDATE slot_owner SET here = false WHERE slot = 563"),
                             ("advisory lock", "SELECT pg_advisory_xact_lock_shared(563)", CLOSE)):
        go[0] = True; crowd = [threading.Thread(target=hold, args=(sql,), daemon=True) for _ in range(16)]
        for t in crowd: t.start()
        time.sleep(0.5); start = time.monotonic()
        try: c.ask("SET lock_timeout = '2s'; SET statement_timeout = '15s'"); c.ask(close); end = f"closed after {(time.monotonic() - start) * 1000:,.0f} ms"
        except RuntimeError as e: end = f"not closed after {time.monotonic() - start:.0f} s ({str(e)[8:]})"
        go[0] = False
        for t in crowd: t.join(5)
        print(f"{name:26} {end}")
    c.ask("INSERT INTO account VALUES (563, 1, 100, '')"); d, look = s.connect(), s.connect()
    for level in ("READ COMMITTED", "REPEATABLE READ"):         # a payment stands in line while the mover closes
        c.ask("UPDATE slot_owner SET here = true"); d.ask(f"SET default_transaction_isolation = '{level}'")
        c.ask("BEGIN; SELECT pg_advisory_xact_lock(563)"); d.start(PAY % 1)
        wait(lambda: look.one("SELECT count(*) FROM pg_locks WHERE locktype = 'advisory' AND NOT granted") == "1")
        c.ask("UPDATE slot_owner SET here = false; COMMIT")
        try: end = "paid" if len(d.answer()) == 2 else "no row"
        except RuntimeError as e: end = str(e)[8:]; d.ask("ROLLBACK")
        print(f"a payment behind the mover, {level}: {end}, balance {look.one('SELECT balance FROM account WHERE id = 1')}")

def main(how):
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1)); atexit.register(shutil.rmtree, ROOT, True)
    if how == "gate": return gate()
    three, nineteen = server("shard3"), server("shard19"); a, b = three.connect(), nineteen.connect()
    for c in (a, b): c.ask(TABLES)
    a.ask(f"INSERT INTO account SELECT 563, n, 100000, repeat('x', 400) FROM generate_series(0, {ROWS - 1}) n;"
          "INSERT INTO account SELECT 51, n, 100000, 'another slot' FROM generate_series(0, 999) n;"
          "INSERT INTO slot_owner VALUES (563, true, 7)"); b.ask("INSERT INTO slot_owner VALUES (563, false, 7)")
    size = int(a.one("SELECT sum(pg_column_size(t)) FROM account t WHERE slot = 563")) / 1e6
    the_map = [0]; payers = [Payer(n + 1, (three, nineteen), the_map) for n in range(4)]
    for p in payers: p.start()
    time.sleep(1); zero = time.monotonic(); at = lambda: f"{time.monotonic() - zero:7.3f} s "
    print(f"slot 563: {ROWS:,} rows, {size:.0f} MB. Four programs pay from its accounts")
    if how == "copy":                                                   # the folder is copied, and nothing else
        a.ask(f"COPY (SELECT * FROM account WHERE slot = 563) TO '{ROOT}/folder'"); b.ask(f"COPY account FROM '{ROOT}/folder'")
        print(at(), "copied")
    else:
        a.ask("CREATE PUBLICATION move_563 FOR TABLE account WHERE (slot = 563)")
        b.ask(f"CREATE SUBSCRIPTION move_563 CONNECTION 'host={three.door} dbname=postgres user=ada' PUBLICATION move_563" + (" WITH (synchronous_commit = on)" if how == "quick" else ""))
        print(at(), "publication and subscription exist")
        wait(lambda: b.one("SELECT srsubstate FROM pg_subscription_rel") == "r")
        print(at(), "the table is copied and has caught up (srsubstate = r)")
    if how == "abort": b.ask("ALTER SUBSCRIPTION move_563 DISABLE")
    time.sleep(0.5)
    stop = time.monotonic()
    a.ask(CLOSE)                                                                # waits for payments that have begun
    if how != "copy":
        last = a.one("SELECT pg_current_wal_insert_lsn()"); print(at(), "shard 3 refuses. P is the end of its log")
        a.ask("SELECT pg_logical_emit_message(true, 'move', 'end')")                        # one more entry, so that the reader gets past it
        if how == "abort":                                                  # shard 19 has stopped listening, and we wait for a second
            time.sleep(1); ok = a.one(f"SELECT confirmed_flush_lsn >= '{last}' FROM pg_replication_slots WHERE slot_name = 'move_563'")
            print(at(), "confirmed by shard 19:", {"t": "yes", "f": "no"}[ok]); assert ok == "f"
            # here the map store would write "563 stays on 3, number 9". In this program the map is a variable, and it still says shard 3
            a.ask("UPDATE slot_owner SET here = true, epoch = 9 WHERE slot = 563 AND epoch < 9")
            print(at(), f"shard 3 is open again. Nobody could write for {(time.monotonic() - stop) * 1000:,.0f} ms")
            b.ask("DROP SUBSCRIPTION move_563"); b.ask("UPDATE slot_owner SET epoch = 9 WHERE slot = 563 AND epoch < 9")
            b.ask(DELETE % 9); a.ask("DROP PUBLICATION move_563")
            a.ask(CLOSE); b.ask(OPEN); a.ask(DELETE % 8); time.sleep(0.5)             # orders of the first try that come too late
            here = [c.one("SELECT here FROM slot_owner WHERE slot = 563") for c in (a, b)]; assert here == ["t", "f"]
            print("late orders with number 8 (close 3, open 19, delete on 3): nothing changed")
            for p in payers: p.go = False
            for p in payers: p.join(5)
            paid = sum(p.done for p in payers); found = int(a.one("SELECT sum(100000 - balance) FROM account WHERE slot = 563"))
            print(f"payments confirmed: {paid:,}, found on shard 3: {found:,}. Rows left on shard 19: {b.one('SELECT count(*) FROM account')}, log kept for it: "
                  + ("yes" if a.one("SELECT count(*) FROM pg_replication_slots") != "0" else "no"))
            assert paid == found and int(a.one("SELECT count(*) FROM account WHERE slot = 563")) == ROWS; return
        wait(lambda: a.one(f"SELECT confirmed_flush_lsn >= '{last}' FROM pg_replication_slots WHERE slot_name = 'move_563'") == "t")
        print(at(), "shard 19 has confirmed this position")
        if how != "trap": b.ask("DROP SUBSCRIPTION move_563")
    the_map[0] = 1; b.ask(OPEN)                                                 # first the map, then the new shard
    print(at(), f"shard 19 is open. Nobody could write for {(time.monotonic() - stop) * 1000:.0f} ms")
    time.sleep(1)
    a.ask(DELETE % 8); print(at(), "old rows deleted on shard 3")
    if how in ("stream", "quick"): a.ask("DROP PUBLICATION move_563")
    if how == "trap": wait(lambda: b.one("SELECT count(*) FROM account WHERE slot = 563") == "0")
    time.sleep(0.5)
    for p in payers: p.go = False
    for p in payers: p.join(5)
    paid = sum(p.done for p in payers); rows, balance = b.ask("SELECT count(*), coalesce(sum(100000 - balance), 0) FROM account WHERE slot = 563")[0]
    print(f"rows on shard 19: {int(rows):,}")
    if how != "trap":
        print(f"payments confirmed: {paid:,}, found on shard 19: {int(balance):,}, lost: {paid - int(balance):,}")
        print(f"longest wait of a program: {max(p.gap for p in payers) * 1000:.0f} ms")
    if how in ("stream", "quick"): assert paid == int(balance) and int(rows) == ROWS

if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "stream")
