# Two real servers: what PostgreSQL says and shows while a commit waits for a follower that isn't there. Run: python3 waiting.py
import re, time
from cluster import Cluster

WAITS = "select count(*) from pg_stat_activity where wait_event = 'SyncRep'"
ALARM = "select count(*) from pg_stat_replication where state = 'streaming' and sync_state in ('sync', 'quorum')"
ROWS = "select count(*) from transfer where id = "

if __name__ == "__main__":
    c = Cluster()
    c.one("create table transfer (id int primary key, cents int)")
    c.set(synchronous_standby_names="f1")
    c.until("select sync_state from pg_stat_replication", "sync")
    print("1. The follower is there")
    print(c.psql("select application_name, state, sync_state, sync_priority from pg_stat_replication"))
    print(c.psql("insert into transfer values (1, 10000)"))

    print("\n2. The follower dies, and the next commit waits")
    c.stop(c.F)
    c.until("select count(*) from pg_stat_replication", "0")
    waiting = c.psql("set statement_timeout = '500ms'", "insert into transfer values (2, 10000)", wait=False)
    c.until(WAITS, "1")
    time.sleep(1.5)                                          # three times the time limit
    print(c.psql("select wait_event_type, wait_event, state, left(query, 40) as query from pg_stat_activity where wait_event = 'SyncRep'"))
    print("rows that others see:", c.one(ROWS + "2"))

    print("\n3. Somebody cancels the waiting")
    c.one("select pg_cancel_backend(pid) from pg_stat_activity where wait_event = 'SyncRep'")
    print(waiting.communicate()[0].strip())
    print("rows that others see:", c.one(ROWS + "2"))

    print("\n4. The leader crashes while a commit waits, and starts again")
    waiting = c.psql("insert into transfer values (3, 10000)", wait=False)
    c.until(WAITS, "1")
    c.stop(c.L)
    print(waiting.communicate()[0].strip().split("\n")[-1])
    c.start(c.L)
    print("rows that others see:", c.one(ROWS + "3"))

    print("\n5. One commit that doesn't want to wait, then the way out at three in the morning")
    print(c.psql("begin", "set local synchronous_commit = local", "insert into transfer values (4, 10000)", "commit").replace("\n", ", "))
    waiting = c.psql("insert into transfer values (5, 10000)", wait=False)
    c.until(WAITS, "1")
    c.set(synchronous_standby_names="")
    print(waiting.communicate()[0].strip())
    c.start(c.F)
    c.until("select count(*) from pg_stat_replication where state='streaming'", "1")
    print(c.psql("select application_name, state, sync_state, sync_priority from pg_stat_replication"))
    print("followers that a commit waits for:", c.one(ALARM))

    print("\n6. A contract that nobody waits for asks for its copy itself (the way to the follower takes a second now)")
    c.one_way.value = 1.0
    c.one("insert into transfer values (6, 10000)")
    position = c.one("select pg_current_wal_lsn()")
    there = f"select flush_lsn >= '{position}' from pg_stat_replication where application_name = 'f1'"
    print("committed on L. Is it on the follower's disk?", c.one(there))
    c.until(there, "t", limit=15)                            # with a time limit: the follower may be gone
    print("asked again and again until the answer was:", c.one(there))
