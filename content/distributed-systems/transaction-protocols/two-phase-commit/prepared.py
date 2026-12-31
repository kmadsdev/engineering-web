# T1's half on shard 3, in a real PostgreSQL: the promise, its lock, who waits, a crash, and the end.
# Run: python3 prepared.py          needs PostgreSQL 13 or later. `python3 prepared.py save` writes t1.txt for state_file.py
import glob, os, subprocess, sys, threading, time
import pg

home = pg.start("max_prepared_transactions=10", "wal_level=minimal", "max_wal_senders=0", "autovacuum=off")
db = pg.Conn(home)
db.q("CREATE TABLE account (id int PRIMARY KEY, owner text, balance numeric(12,2)); "
     "INSERT INTO account VALUES (7, 'Ana', 500.00), (9, 'Carl', 80.00)")
db.q("CHECKPOINT")
start = db.one("SELECT pg_current_wal_insert_lsn()")

def show(sql):
    print("=> " + sql)
    for row in db.q(sql):
        print("   " + " | ".join(row))

s = pg.Conn(home)
s.q("BEGIN; UPDATE account SET balance = balance - 100 WHERE id = 7; PREPARE TRANSACTION 'T1'")
s.cut()                                            # the session that made the promise is gone
print("The session has prepared T1 and closed its connection.")
show("SELECT gid, owner, database, now() - prepared < interval '1 minute' AS fresh FROM pg_prepared_xacts")
show("SELECT locktype, coalesce(relation::regclass::text, 'number ' || transactionid), mode, coalesce(pid::text, 'no process') FROM pg_locks WHERE pid IS NULL ORDER BY 1, 2")
show("SELECT owner, xmax FROM account WHERE id = 7")
show("SELECT owner, balance FROM account ORDER BY id")

print("\nAna pays for a coffee:")
waiter, said = pg.Conn(home), []
pid = waiter.one("SELECT pg_backend_pid()")
def coffee():
    try:
        waiter.q("SET lock_timeout = '1s'; UPDATE account SET balance = balance - 4.50 WHERE id = 7")
    except RuntimeError as e:
        said.append(str(e).splitlines()[0])
t = threading.Thread(target=coffee)
t.start()
while db.one(f"SELECT coalesce(wait_event_type, '') FROM pg_stat_activity WHERE pid = {pid}") != "Lock":
    time.sleep(0.01)
print("   waits for a lock. pg_blocking_pids says:", db.one(f"SELECT pg_blocking_pids({pid})"))
t.join()
print("   after a second:", said[0])
db.q("UPDATE account SET balance = balance - 4.50 WHERE id = 9")
print("   Carl's row in the same table: paid at once")

end = db.one("SELECT pg_current_wal_flush_lsn()")
dump = subprocess.run([pg.BIN + "/pg_waldump", "-p", home + "/data/pg_wal", "-s", start, "-e", end], capture_output=True, text=True).stdout
line = next(l for l in dump.splitlines() if "PREPARE" in l)
print("\nIts record in the log:\n   " + " ".join(line.split()[:6]) + " ... " + line[line.index("desc:"):].split(" 20")[0])
print("Files in pg_twophase before a checkpoint:", len(os.listdir(home + "/data/pg_twophase")), end="")
db.q("CHECKPOINT")
path, = glob.glob(home + "/data/pg_twophase/*")
print(", after it:", len(os.listdir(home + "/data/pg_twophase")), f"with {os.path.getsize(path)} bytes")
if sys.argv[1:] == ["save"]:
    state = open(path, "rb").read()
    open("t1.txt", "w").write("".join(state[i:i + 32].hex() + "\n" for i in range(0, len(state), 32)))

pg.crash_and_restart(home)
db = pg.Conn(home)
print("\nThe server was killed and started again.")
show("SELECT gid FROM pg_prepared_xacts")
db.q("COMMIT PREPARED 'T1'")
print("COMMIT PREPARED 'T1', from a session that has never seen T1 before:")
show("SELECT owner, balance FROM account ORDER BY id")
show("SELECT count(*) AS promises FROM pg_prepared_xacts")
