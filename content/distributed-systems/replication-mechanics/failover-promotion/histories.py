# One night with two real PostgreSQL servers. The line between them is cut, F1 is promoted, and nobody stops L.
# python3 histories.py fork      two histories: files, records and balances
# python3 histories.py rewind    L comes back: refused, rewound, following
# python3 histories.py numbers   order numbers that are given out twice
# python3 histories.py stop      L is shut down normally, once with a whole line and once with a cut one
import os, re, shutil, sys
from pair import Line, follower, leader, tool, wait

number = lambda lsn: int(lsn.split("/")[0], 16) << 32 | int(lsn.split("/")[1], 16)
def payload(position):                                      # bytes of records before a position: pages have headers
    pages, inside = divmod(position % (1 << 24), 8192)
    return pages * (8192 - 24) - (16 if pages else 0) + max(inside - (24 if pages else 40), 0)
def pay(db, giver, taker, cents):
    db.ask(f"BEGIN; UPDATE accounts SET balance = balance - {cents} WHERE id = {giver};"
           f"UPDATE accounts SET balance = balance + {cents} WHERE id = {taker}; COMMIT")
def balances(name, db):
    print(f"  {name}: " + "  ".join(f"{who} {int(c) / 100:7.2f}" for who, c in db.ask("SELECT owner, balance FROM accounts ORDER BY id")))
def records(server, timeline, n):
    text = tool("pg_waldump", "-p", server.dir + "/pg_wal", "-t", str(timeline), "-s", "0/5A3F8210", "-n", str(n), check=False)
    for lsn, what, rest in re.findall(r"lsn: (\S+), prev \S+, desc: (\S+) ?(.*)", text):
        rest = re.sub(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d+ UTC", "(time)", rest)
        rest = re.sub(r".*old_xmax: (\d+), old_off: (\d+).*new_off: (\d+).*", r"transaction \1, row version \2 becomes \3", rest)
        print(f"  {lsn}  {what:<15} {rest}".rstrip())

mode = sys.argv[1] if len(sys.argv) > 1 else "fork"
if mode not in ("fork", "rewind", "numbers", "stop"): sys.exit("fork, rewind, numbers or stop?")
if mode == "stop":
    for state in ("whole", "cut"):
        L = leader(); db = L.connect(); db.ask("CREATE TABLE t (n int)"); line = Line(L); F1 = follower(L, line)
        wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_insert_lsn()"))
        if state == "cut": line.cut()
        db.ask("INSERT INTO t SELECT generate_series(1, 100)"); L.stop("fast")
        said = dict(re.findall(r"(Database cluster state|Latest checkpoint location): +(.+)", tool("pg_controldata", "-D", L.dir)))
        end = said["Latest checkpoint location"]; f = F1.connect()
        more = f.one(f"SELECT pg_last_wal_receive_lsn() > '{end}'") == "t"
        print(f"line {state}:".ljust(12), f"L says \"{said['Database cluster state']}\". F1 is past L's last checkpoint: {'yes' if more else 'NO':<3}  rows at F1: {f.one('SELECT count(*) FROM t')} of 100")
        F1.stop("immediate"); shutil.rmtree(L.dir); shutil.rmtree(F1.dir)
    sys.exit()
L = leader("000000010000000000000058")                      # the copy below moves on by two files, to 5A
db = L.connect()
db.ask("CREATE TABLE accounts (id int PRIMARY KEY, owner text, balance bigint CHECK (balance >= 0));"
       "INSERT INTO accounts VALUES (7, 'Ana', 50000), (8, 'Bruno', 20000), (9, 'Chloe', 9000)")
line = Line(L); F1 = follower(L, line)
if mode == "numbers":
    for k in (5, 100, 1000): db.ask(f"CREATE SEQUENCE s{k}; SELECT nextval('s{k}') FROM generate_series(1, 10)")
else:
    db.ask("UPDATE accounts SET owner = owner; SELECT pg_current_wal_insert_lsn()")
    here = number(db.one("SELECT pg_current_wal_insert_lsn()"))
    db.ask(f"SELECT pg_logical_emit_message(false, 'x', repeat('.', {payload(0x5A3F8210) - payload(here) - 55}), true)")
    assert db.one("SELECT pg_current_wal_insert_lsn()") == "0/5A3F8210", "another record came in between, run it again"
wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_insert_lsn()"))
line.cut()                                                  # 03:12:00, and L doesn't notice anything
if mode == "numbers":
    for k in (5, 100, 1000): db.ask(f"SELECT nextval('s{k}') FROM generate_series(1, {k})")
    new = F1.connect(); new.ask("SELECT pg_promote(true, 30)")
    print("After the cut L gave out | highest number at L | first number of F1 | given out twice")
    for k in (5, 100, 1000):
        first = int(new.one(f"SELECT nextval('s{k}')"))
        print(f"{k:>24} | {10 + k:>19} | {first:>18} | {max(0, 10 + k - first + 1):>15}")
    sys.exit()
pay(db, 7, 8, 10000)                                        # T1: Ana pays Bruno 100.00. L says yes
pay(db, 8, 9, 5000)                                         # T2: Bruno pays Chloe 50.00. L says yes
new = F1.connect(); new.ask("SELECT pg_promote(true, 30)")
pay(new, 7, 9, 45000)                                       # T3: Ana pays Chloe 450.00. F1 says yes
if mode == "fork":
    print("Files of the log at L: ", *sorted(f for f in os.listdir(L.dir + "/pg_wal") if f.startswith("0") and f[16:] == "0000005A"))
    print("Files of the log at F1:", *sorted(f for f in os.listdir(F1.dir + "/pg_wal") if f.startswith("0") and f[16:] == "0000005A" or "hist" in f))
    print("00000002.history holds:", repr(open(F1.dir + "/pg_wal/00000002.history").read()))
    print("\nL, timeline 1, from 0/5A3F8210:"); records(L, 1, 6)
    print("F1, timeline 2, from 0/5A3F8210:"); records(F1, 2, 4)
    print("\nBalances:"); balances("L ", db); balances("F1", new)
    print("T1 once more, at F1:")
    try: pay(new, 7, 8, 10000)
    except RuntimeError as e: print("  " + str(e).split("\n")[0])
else:
    L.stop()
    L.set(primary_conninfo=f"host={F1.door} user=ada application_name=l"); open(L.dir + "/standby.signal", "w").close()
    L.start()
    said = lambda: re.findall(r"(?:FATAL|LOG|DETAIL):  (.*fork.*)", open(L.dir + ".log").read())
    wait(said); print("L as a follower of F1, just so. Its log says:"); print("  " + said()[0]); L.stop()
    print("\npg_rewind:")
    print("  " + tool("pg_rewind", "-D", L.dir, f"--source-server=host={F1.door} user=ada dbname=postgres", "-R", "-N").strip().replace("\n", "\n  "))
    L.set(primary_conninfo=f"host={F1.door} user=ada application_name=l"); L.start()
    wait(lambda: new.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_insert_lsn()"))
    print("\nL follows F1 now:"); balances("L ", L.connect()); balances("F1", new)
