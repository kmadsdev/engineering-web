# Deadlocks in PostgreSQL 17: the message, who notices when, and two bulk upserts. Run: python3 pg.py [when | bulk | share]
# Makes its own throwaway server and removes it. Session and until_waiting are explained on the page State Machine Diagrams.
import os, re, signal, socket, statistics, subprocess, sys, tempfile, time

BIN = next((p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin") if os.path.isdir(p)), None)

class Session:
    """One psql that stays open. ask() waits for the answer, send() doesn't."""
    def __init__(self, name, home, port):
        self.name = name
        self.p = subprocess.Popen([f"{BIN}/psql", "-X", "-A", "-t", "-v", "VERBOSITY=verbose", "-h", home, "-p", port, "-U", "bank", "-d", "postgres"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, bufsize=1)
        self.pid = self.ask("SET lock_timeout = '20s'; SELECT pg_backend_pid()").split()[-1]
    def send(self, sql): self.p.stdin.write(sql + ";\n\\echo ---\n"); self.p.stdin.flush()
    def read(self):
        lines = []
        while True:
            line = self.p.stdout.readline()
            if not line: raise SystemExit("psql ended: " + " ".join(lines))
            if line == "---\n": return "\n".join(lines)
            lines.append(line.rstrip())
    def ask(self, sql): self.send(sql); return self.read()

def until_waiting(watch, session):
    end = time.monotonic() + 20
    while watch.ask(f"SELECT count(*) FROM pg_stat_activity WHERE pid = {session.pid} AND wait_event_type = 'Lock'") != "1":
        if time.monotonic() > end: raise SystemExit("nobody waits")

STEP = "UPDATE account SET balance = balance {} WHERE id = {}"

def meet(a, b, watch, timeout, later):
    """A waits first, B closes the circle `later` seconds after. Returns who was sent back, and the seconds since the circle was closed."""
    for s in (a, b): s.ask(f"RESET ALL; SET lock_timeout = '20s'; SET deadlock_timeout = '{timeout}'; BEGIN")
    a.ask(STEP.format("- 30", 17)); b.ask(STEP.format("- 50", 42))
    a.send(STEP.format("+ 30", 42)); until_waiting(watch, a)
    time.sleep(later)
    closed = time.monotonic()
    b.send(STEP.format("+ 50", 17))
    first, second = a.read(), None               # one of the two gets the error, and then the other one goes on
    seconds = time.monotonic() - closed
    second = b.read()
    victim = a if "40P01" in first else b
    text = first if victim is a else second
    a.ask("ROLLBACK"); b.ask("ROLLBACK")
    return victim, seconds, text

def message(a, b, watch):
    victim, seconds, text = meet(a, b, watch, "1s", 0)
    print(f"A is process {a.pid}, B is process {b.pid}. {victim.name} gets:")
    print(re.sub(r"\nLOCATION.*", "", text))
    print(f"after {seconds:.1f} s, and the other one goes on")

def when(a, b, watch):
    print("deadlock_timeout   B closes the circle   sent back   s after the circle was closed (3 runs)")
    for timeout, later in (("100ms", 0), ("1s", 0), ("5s", 0), ("1s", 0.5), ("1s", 1.5)):
        runs = [meet(a, b, watch, timeout, later) for _ in range(3)]
        names = "A or B" if later == 0 else runs[0][0].name       # both timers end within a millisecond: chance decides
        assert later == 0 or all(v.name == names for v, _, _ in runs)
        times = sorted(s for _, s, _ in runs)
        print(f"{timeout:16}   {'at once' if not later else f'{later} s after A':19}   {names:9}   {times[0]:.2f} to {times[-1]:.2f}")

def share(a, b, watch):
    """One row, two sessions: both lock it for reading, then both want to change it."""
    for lock in ("FOR SHARE", "FOR UPDATE"):
        for s in (a, b): s.ask("SET deadlock_timeout = '100ms'; BEGIN")
        look, change = f"SELECT balance FROM account WHERE id = 17 {lock}", STEP.format("- 30", 17)
        a.ask(look)
        if lock == "FOR UPDATE": b.send(look); until_waiting(watch, b); a.ask(change); a.ask("COMMIT"); b.read()
        else: b.ask(look)
        if lock == "FOR SHARE": a.send(change); until_waiting(watch, a)
        b.send(change)
        answers = b.read() + (a.read() if lock == "FOR SHARE" else "")
        for s in (a, b): s.ask("ROLLBACK")
        print(f"SELECT ... {lock}, then UPDATE of the same row, in two sessions: {'40P01 for one of them' if '40P01' in answers else 'one after the other, both done'}")
        assert ("40P01" in answers) == (lock == "FOR SHARE")

def bulk(a, b, watch):
    """Two sessions write the same 200 rows in one statement each, in random order or sorted."""
    rows = "SELECT g, 0 FROM generate_series(1, 200) g ORDER BY "
    write = "INSERT INTO account SELECT * FROM ({}) t ON CONFLICT (id) DO UPDATE SET balance = account.balance + 1"
    for name, order in (("random order", "md5(g::text || '{}')"), ("sorted by id", "g")):
        errors = 0
        for n in range(200):
            for s in (a, b): s.ask("SET deadlock_timeout = '10ms'")
            for s in (a, b): s.send(write.format(rows + order.format(f"{s.name}{n}")))
            errors += sum("40P01" in s.read() for s in (a, b))
        print(f"{name}: {'some' if errors else 'none'} of 200 rounds ended with 40P01 ({errors})")
        assert (errors > 0) == (name == "random order")

if __name__ == "__main__":
    if not BIN: sys.exit("this program needs PostgreSQL 17")
    job = {"when": when, "bulk": bulk, "share": share}.get(sys.argv[1] if sys.argv[1:] else "", message)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    with socket.socket() as s: s.bind(("127.0.0.1", 0)); port = str(s.getsockname()[1])
    assert port != "5432"
    with tempfile.TemporaryDirectory(prefix="lock-", dir="/tmp") as home:           # its socket lies in here, never in /tmp itself
        data, crew = os.path.join(home, "data"), []
        subprocess.run([f"{BIN}/initdb", "-D", data, "-A", "trust", "-U", "bank", "--locale=C", "-E", "UTF8"], check=True, stdout=subprocess.DEVNULL, timeout=60)
        try:
            subprocess.run([f"{BIN}/pg_ctl", "-D", data, "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home} -p {port} -c fsync=off", "-w", "start"],
                           check=True, stdout=subprocess.DEVNULL, timeout=60)
            crew = [Session(name, home, port) for name in "ABW"]
            if os.path.realpath(crew[2].ask("SHOW data_directory")) != os.path.realpath(data): sys.exit("this is not my own server, nothing was written")
            crew[2].ask("CREATE TABLE account (id int PRIMARY KEY, balance int)")
            crew[2].ask("INSERT INTO account SELECT g, 100 FROM generate_series(1, 200) g")
            job(*crew)
        finally:
            for s in crew: s.p.kill(); s.p.wait()
            subprocess.run([f"{BIN}/pg_ctl", "-D", data, "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
