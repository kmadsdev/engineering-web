# How long does a takeover last, and what does it lose? Two real PostgreSQL servers on this computer take turns:
# the leader is killed, the follower is promoted, the old leader is rewound and follows, and so on. python3 takeover.py
# The monitor asks every 0.1 s and gives up after five questions without an answer.
import os, re, signal, socket, subprocess, sys, threading, time
from pair import Line, Server, follower, leader, tool, wait

EVERY, MISSES = 0.1, 5
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 3
now = time.monotonic
def processes(server):
    first = int(open(server.dir + "/postmaster.pid").readline())
    os.kill(first, signal.SIGSTOP)                          # from here on it can't start new ones, the others go on working
    return [int(p) for p in subprocess.run(["pgrep", "-P", str(first)], stdout=subprocess.PIPE, text=True).stdout.split()] + [first]
def kill(pids):                                             # all at once, as a power cut would
    for p in pids:
        try: os.kill(p, signal.SIGKILL)
        except ProcessLookupError: pass
def gone(pids):
    for p in pids:
        try: os.kill(p, 0); return False
        except ProcessLookupError: pass
    return True

class Writer(threading.Thread):                             # one client, which keeps its own list of every "yes"
    def __init__(self, servers, first):
        super().__init__(daemon=True); self.servers, self.n, self.yes, self.unknown, self.on = servers, first, [], [], True
    def leader(self):                                       # try all of them until one says that it takes writes
        while self.on:
            for s in self.servers:
                try:
                    c = s.connect()
                    if c.one("SELECT pg_is_in_recovery()") == "f": self.at = s; return c
                except (OSError, RuntimeError): pass
            time.sleep(0.01)
    def run(self):
        c = self.leader()
        while self.on:
            self.n += 1
            try: c.ask(f"INSERT INTO writes VALUES ({self.n})"); self.yes.append((now(), self.n, self.at))
            except (OSError, RuntimeError): self.unknown.append(self.n); c = self.leader()

def one_run(old, new, line, first):
    w = Writer((old, new), first); w.start()
    wait(lambda: w.yes); time.sleep(0.7 + 2 * line.late)
    asked = threading.Event(); state = {}
    def monitor():                                          # it doesn't know when the leader dies
        missed = 0
        while missed < MISSES:
            t = now()
            try: old.connect(seconds=EVERY).one("SELECT 1"); missed = 0
            except (OSError, RuntimeError): missed += 1
            asked.set(); time.sleep(max(0, EVERY - (now() - t)))
        state["down"] = now()
    m = threading.Thread(target=monitor); m.start(); asked.wait()
    pids = processes(old); t0 = now(); line.cut(); kill(pids); m.join()
    wait(lambda: gone(pids)); fenced = now()                # fence: not one process of the old leader is left
    new.connect().ask("SELECT pg_promote(true, 30)")
    wait(lambda: w.yes[-1][2] is new); time.sleep(0.05); w.on = False; w.join()
    before = [(t, n) for t, n, at in w.yes if at is old]; after = next(t for t, n, at in w.yes if at is new)
    have = {int(r[0]) for r in new.connect().ask(f"SELECT n FROM writes WHERE n > {first}")}
    lost = [n for t, n in before if n not in have]
    assert lost == [n for t, n in before][len(before) - len(lost):], "what's lost isn't the newest part"
    rate = sum(t > before[-1][0] - 0.5 for t, n in before) / 0.5
    print(f"{line.late * 1000:>8.1f} | {rate:>8.0f} | {state['down'] - t0:>6.2f} | {fenced - state['down']:>6.2f} | {after - fenced:>7.2f} | "
          f"{after - t0:>6.2f} | {len(lost):>4} | {rate * line.late:>11.0f} | {len(set(w.unknown) & have)} of {len(w.unknown)}", flush=True)
    return w.n + 1

def turn_around(old, new):                                  # the old leader forgets its own end and follows the new one
    tool("pg_rewind", "-D", old.dir, f"--source-server=host={new.door} user=ada dbname=postgres", "-R", "-N")
    line = Line(new)
    old.set(primary_conninfo=f"host={line.dir} user=ada application_name=f1", synchronous_standby_names="")
    old.start()
    wait(lambda: new.connect().ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_insert_lsn()"))
    return line

L = leader(); L.connect().ask("CREATE TABLE writes (n int PRIMARY KEY)")
line = Line(L); F = follower(L, line); old, new, n = L, F, 0
wait(lambda: L.connect().ask("SELECT 1 FROM pg_stat_replication WHERE state = 'streaming'"))
print("         |          |     seconds from the kill on      |      |             | unanswered")
print("line, ms | writes/s | detect | fence  | promote | in all | lost | rate x line | but there")
for late, waits in [(0.0003, False), (0.045, False), (0.2, False), (0.045, True)]:
    if waits: print("The leader waits for the follower's disk (synchronous_standby_names = 'f1'):")
    for _ in range(RUNS):
        line.late = late
        if waits:
            old.connect().ask("ALTER SYSTEM SET synchronous_standby_names = 'f1'"); old.connect().ask("SELECT pg_reload_conf()")
            wait(lambda: old.connect().ask("SELECT 1 FROM pg_stat_replication WHERE sync_state = 'sync'"))
        n = one_run(old, new, line, n); line = turn_around(old, new); old, new = new, old
