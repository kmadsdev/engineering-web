# Where is each byte of the log? Measures the four positions of F1. Run: .research/lab positions.py  (about 45 s)
import re, statistics, subprocess, time
from pair import BIN, ROOT, follower, leader, tool, wait

L = leader(); db = L.connect()
db.ask("CREATE TABLE accounts AS SELECT n AS id, 50000::bigint AS balance FROM generate_series(1, 500000) n")
db.ask("ALTER TABLE accounts ADD PRIMARY KEY (id)")
F1 = follower(L); f = F1.connect()
caught_up = lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_lsn()")
wait(caught_up)
open(ROOT + "/pay.sql", "w").write("\\set id random(1, 500000)\nUPDATE accounts SET balance = balance - 1 WHERE id = :id;\n")
def writers(seconds, *more):
    return subprocess.Popen([BIN + "/pgbench", "-n", "-h", L.door, "-U", "ada", "-f", ROOT + "/pay.sql", "-c", "8", "-j", "4",
                             "-T", str(seconds), *more, "postgres"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

ms, name = [], [f"gone{i}" for i in range(20)]                # 1. nobody else writes: when does F1 show a new balance?
for i in range(300):
    db.ask(f"UPDATE accounts SET balance = {i} WHERE id = 7"); t = time.perf_counter()
    while f.one("SELECT balance FROM accounts WHERE id = 7") != str(i): pass
    ms.append((time.perf_counter() - t) * 1e3)
print(f"calm: F1 shows the new balance {statistics.median(ms):.1f} ms after L said yes (median of 300, slowest {max(ms):.1f} ms)")
for n in name: db.ask(f"CREATE TABLE {n} AS SELECT 1")
wait(caught_up); ms = []
for n in name:
    db.ask(f"DROP TABLE {n}"); t = time.perf_counter()
    while f.one(f"SELECT to_regclass('{n}')"): pass
    ms.append((time.perf_counter() - t) * 1e3)
print(f"DROP TABLE has reached F1 after {statistics.median(ms):.1f} ms (median of 20, slowest {max(ms):.1f} ms)\n")

print("2,000 payments/s, replay is paused from second 3 to 6. MB behind L:")
print("second   sent  written  flushed  replayed")
place = lambda: db.one("SELECT pg_current_wal_lsn()")
p, begin = writers(10, "-R", "2000"), time.monotonic()
for step in range(1, 20):
    time.sleep(max(0, begin + step / 2 - time.monotonic()))
    if step == 6: f.ask("SELECT pg_wal_replay_pause()")
    if step == 6: a = place()
    if step == 12: b = place(); f.ask("SELECT pg_wal_replay_resume()")
    row = db.ask("SELECT " + ", ".join(f"round((pg_current_wal_lsn() - {c}_lsn) / 1e6, 2)" for c in ("sent", "write", "flush", "replay")) + " FROM pg_stat_replication")[0]
    print(f"{step / 2:>6} {row[0]:>6} {row[1]:>8} {row[2]:>8} {row[3]:>9}")
p.wait(); wait(caught_up)
total = tool("pg_waldump", "-p", L.dir + "/pg_wal", "--stats", "-s", a, "-e", b).strip().splitlines()[-1]
sizes = [int(n) for n in re.findall(r"(\d+) \[", total)]       # records, whole pages
print(f"log written during the pause: {sizes[1] / 1e6:.2f} MB of whole pages and {sizes[0] / 1e6:.2f} MB of everything else")

print("\n8 writers as fast as they can for 5 s, then F1 replays the same log alone:")
times = []
for round_ in range(3):
    f.ask("SELECT pg_wal_replay_pause()"); a = db.one("SELECT pg_current_wal_lsn()")
    text = writers(5).communicate()[0].decode(); rate = float(text.split("tps = ")[1].split()[0])
    b = db.one("SELECT pg_current_wal_lsn()"); size = float(db.one(f"SELECT ('{b}'::pg_lsn - '{a}') / 1e6"))
    wait(lambda: f.one(f"SELECT pg_last_wal_receive_lsn() >= '{b}'") == "t")
    t = time.perf_counter(); f.ask("SELECT pg_wal_replay_resume()")
    wait(lambda: f.one(f"SELECT pg_last_wal_replay_lsn() >= '{b}'") == "t"); took = time.perf_counter() - t
    times.append(5 / took); print(f"{rate:,.0f} payments/s, {size:.0f} MB of log in 5 s, replayed in {took:.2f} s = {5 / took:.1f} times as fast")
print(f"slowest round {min(times):.0f} times, fastest {max(times):.0f} times")
