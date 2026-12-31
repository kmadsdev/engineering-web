# Two real sessions of PostgreSQL 17 withdraw from account 7. Run: python3 sessions.py     Makes its own throwaway server and removes it.
import contextlib, io, os, signal, socket, subprocess, sys, tempfile, time

BIN = next((p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin") if os.path.isdir(p)), None)

class Session:
    """One psql that stays open: one server of the bank with its own connection."""
    def __init__(self, name, home, port):
        self.name = name
        self.p = subprocess.Popen([f"{BIN}/psql", "-X", "-A", "-t", "-h", home, "-p", port, "-U", "bank", "-d", "postgres"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        self.ask("SET lock_timeout = '20s'")
    def send(self, sql): self.p.stdin.write(sql + ";\n\\echo ---\n"); self.p.stdin.flush()
    def read(self):
        lines = []
        while True:
            line = self.p.stdout.readline()
            if not line: raise SystemExit("psql ended: " + " ".join(lines))
            if line == "---\n": return " ".join(lines)
            lines.append(line.strip())
    def ask(self, sql): self.send(sql); return self.read()
    def show(self, sql): print(f"{self.name}  {sql + ';':74}{self.ask(sql)}")

def until_waiting(watch):
    """Waits for the state 'one session waits for a lock', not for a fixed time."""
    end = time.time() + 20
    while watch.ask("SELECT count(*) FROM pg_stat_activity WHERE wait_event_type = 'Lock'") != "1":
        if time.time() > end: raise SystemExit("nobody waits")

def play(a, b, watch, write, guard):
    watch.ask("UPDATE account SET balance = 100 WHERE id = 7")
    look, act = "SELECT balance FROM account WHERE id = 7", f"UPDATE account SET balance = {write} WHERE id = 7{guard}"
    for s in (a, b): s.show("BEGIN")
    if not guard:
        for s in (a, b): s.show(look)
    a.show(act)
    b.send(act); until_waiting(watch)
    print(f"{b.name}  {act + ';':74}waits for A's row lock")
    a.show("COMMIT")
    print(f"{b.name}  {'':74}{b.read()}")
    b.show("COMMIT"); a.show(look)

if __name__ == "__main__":
    if not BIN: sys.exit("this program needs PostgreSQL 17")
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    with socket.socket() as s: s.bind(("127.0.0.1", 0)); port = str(s.getsockname()[1])
    assert port != "5432"
    with tempfile.TemporaryDirectory(prefix="race-", dir="/tmp") as home:           # its socket lies in here, never in /tmp itself
        data = os.path.join(home, "data")
        subprocess.run([f"{BIN}/initdb", "-D", data, "-A", "trust", "-U", "bank", "--locale=C", "-E", "UTF8"], check=True, stdout=subprocess.DEVNULL, timeout=60)
        crew = []
        try:
            subprocess.run([f"{BIN}/pg_ctl", "-D", data, "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home} -p {port} -c fsync=off", "-w", "start"],
                           check=True, stdout=subprocess.DEVNULL, timeout=60)
            crew = [Session(name, home, port) for name in "ABW"]
            if os.path.realpath(crew[2].ask("SHOW data_directory")) != os.path.realpath(data): sys.exit("this is not my own server, nothing was written")
            print("isolation level:", crew[0].ask("SHOW transaction_isolation"))
            crew[2].ask("CREATE TABLE account (id int PRIMARY KEY, balance int)"); crew[2].ask("INSERT INTO account VALUES (7, 100)")
            print("-- 1. the program looks, computes 100 - 80, and writes 20")
            play(*crew, "20", "")
            print("-- 2. the same, but the database subtracts. Only its last line:")
            with contextlib.redirect_stdout(io.StringIO()) as text: play(*crew, "balance - 80", "")
            print(text.getvalue().splitlines()[-1])
            print("-- 3. the look is part of the UPDATE")
            play(*crew, "balance - 80", " AND balance >= 80")
        finally:
            for s in crew: s.p.kill(); s.p.wait()
            subprocess.run([f"{BIN}/pg_ctl", "-D", data, "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
