# The three questions to a pair of servers, with their real answers: python3 watch.py
import time
from pair import follower, leader, wait

LAG = """SELECT application_name, pg_current_wal_lsn() - sent_lsn AS not_sent, pg_current_wal_lsn() - flush_lsn AS not_safe,
       flush_lsn - replay_lsn AS not_replayed FROM pg_stat_replication"""
SLOTS = """SELECT slot_name, active, wal_status, pg_current_wal_lsn() - restart_lsn AS kept FROM pg_replication_slots"""
CLOCK = "SELECT now() - pg_last_xact_replay_timestamp() FROM pg_stat_wal_receiver"

L = leader(); db = L.connect(); F1 = follower(L); f = F1.connect()
db.ask("CREATE TABLE t (x int)")
done = lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_lsn()")
def show(title):
    print(title)
    n, *lag = db.ask(LAG)[0]; print("  on L, bytes :", n, dict(zip(("not_sent", "not_safe", "not_replayed"), (f"{int(b) / 1e6:.0f} MB" for b in lag))))
    n, active, state, kept = db.ask(SLOTS)[0]; print("  on L, slot  :", n, "active" if active == "t" else "not active", state)
    print("  on F1, clock:", round(sum(float(p) * s for p, s in zip(f.one(CLOCK).split(":"), (3600, 60, 1)))), "s since the last commit that was replayed")
wait(done); db.ask("INSERT INTO t VALUES (1)"); wait(done); show("nothing to do, just after a commit")
time.sleep(3); show("nothing to do, and nobody has written for 3 seconds")
f.ask("SELECT pg_wal_replay_pause()"); db.ask("SELECT pg_logical_emit_message(false, 'x', repeat('.', 20000000), true)")
wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE flush_lsn = pg_current_wal_lsn()")); show("replay is paused, and L writes 20 MB")
