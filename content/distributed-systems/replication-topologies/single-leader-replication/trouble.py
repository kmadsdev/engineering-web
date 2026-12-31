# Trouble between L and F1: python3 trouble.py report | slot | limit | late | lock | fork
import os, subprocess, sys, time
from pair import BIN, follower, leader, tool, wait

def report():                                               # a long report on F1, and a clean-up on L
    L = leader(); db = L.connect()
    db.ask("CREATE TABLE payments AS SELECT n AS id, n % 7 AS account FROM generate_series(1, 100000) n")
    F1 = follower(L); F1.set(max_standby_streaming_delay="2s"); F1.stop(); F1.start()
    wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_lsn()"))
    r, other = F1.connect(), F1.connect()
    r.ask("BEGIN ISOLATION LEVEL REPEATABLE READ"); print("report on F1 counts", r.one("SELECT count(*) FROM payments"), "payments")
    db.ask("DELETE FROM payments WHERE id <= 50000"); db.ask("VACUUM payments"); db.ask("SELECT txid_current()")
    begin = time.monotonic(); r.start("SELECT pg_sleep(30)")
    time.sleep(1)
    print("one second later F1 has received everything:", other.one("SELECT pg_last_wal_receive_lsn() >= '%s'" % db.one("SELECT pg_current_wal_lsn()")) == "t")
    print("and has replayed everything:                ", other.one("SELECT pg_last_wal_replay_lsn() = pg_last_wal_receive_lsn()") == "t")
    try: r.answer()
    except RuntimeError as e: print(f"after {time.monotonic() - begin:.0f} seconds:"); print(e)

def fill(limit):                                            # F1 is switched off, and L goes on writing
    more = dict(max_slot_wal_keep_size=limit) if limit else {}
    L = leader(max_wal_size="64MB", min_wal_size="32MB", **more); db = L.connect(); F1 = follower(L)
    wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_lsn()"))
    F1.stop(); begin = db.one("SELECT pg_current_wal_lsn()")
    print("limit:", db.one("SHOW max_slot_wal_keep_size")); print("log written   log on L's disk   slot f1")
    for step in range(9):
        if step:
            for _ in range(32): db.ask("SELECT pg_logical_emit_message(false, 'x', repeat('.', 1000000), true)")
            db.ask("CHECKPOINT")
        written, disk, state = db.ask(f"""SELECT round((pg_current_wal_lsn() - '{begin}') / 1e6), (SELECT round(sum(size) / 1e6) FROM pg_ls_waldir()),
                                          (SELECT wal_status FROM pg_replication_slots)""")[0]
        print(f"{written:>8} MB {disk:>14} MB   {state}")
    read = os.path.getsize(F1.dir + ".log"); F1.start()
    caught_up = lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_lsn()")
    problems = lambda: [l.split("] ", 1)[1].strip() for l in open(F1.dir + ".log").read()[read:].splitlines() if "FATAL" in l]
    wait(lambda: caught_up() or problems())
    if problems(): print("F1 is switched on again:", problems()[0]); return
    db.ask("CHECKPOINT")
    print("F1 is switched on again and gets everything. Log on L's disk:", db.one("SELECT round(sum(size) / 1e6) FROM pg_ls_waldir()"), "MB")

def late():                                                 # F1 replays an hour later, and saves a table that was dropped on L
    L = leader(); db = L.connect(); db.ask("CREATE TABLE payments AS SELECT n AS id FROM generate_series(1, 1000) n")
    F1 = follower(L); F1.set(recovery_min_apply_delay="1h"); F1.stop(); F1.start()
    db.ask("INSERT INTO payments VALUES (1001)")
    before = db.one("SELECT pg_current_wal_lsn()"); db.ask("DROP TABLE payments"); print("1. DROP TABLE on L")
    wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE flush_lsn = pg_current_wal_lsn()"))
    f = F1.connect(); f.ask("SELECT pg_wal_replay_pause()")
    print("2. replay paused. F1 has the log of it, and still", f.one("SELECT count(*) FROM payments"), "payments")
    end = db.one("SELECT pg_current_wal_lsn()")
    log = tool("pg_waldump", "-p", F1.dir + "/pg_wal", "-s", before, "-e", end).splitlines()
    drop = [l for l in log if "COMMIT" in l][0].split("tx:")[1].split(",")[0]              # the transaction of the DROP
    first = [l for l in log if l.split("tx:")[1].split(",")[0] == drop][0]                 # its first record is a lock
    print("   its first record:", first.split("rmgr: ")[1].split()[0], first.split("desc: ")[1].split()[0])
    F1.set(recovery_target_lsn=first.split("lsn: ")[1].split(",")[0], recovery_target_inclusive="off", recovery_min_apply_delay="0")
    F1.stop(); F1.start(); f = F1.connect()
    wait(lambda: f.one("SELECT pg_get_wal_replay_pause_state()") == "paused")
    print("3. replayed up to this record:", f.one("SELECT count(*) FROM payments"), "payments")
    dump = subprocess.run([BIN + "/pg_dump", "-h", F1.door, "-U", "ada", "-t", "payments", "postgres"], capture_output=True, timeout=30).stdout
    subprocess.run([BIN + "/psql", "-q", "-h", L.door, "-U", "ada", "postgres"], input=dump, capture_output=True, timeout=30)
    print("4. copied back to L:", db.one("SELECT count(*) FROM payments"), "payments")
    print("   F1 is", "connected" if db.ask("SELECT 1 FROM pg_stat_replication") else "not connected, and its slot keeps L's log")
    F1.set(recovery_target_lsn=""); F1.stop(); F1.start()                                 # no target, no delay: catch up first
    wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_lsn()"))
    F1.set(recovery_min_apply_delay="1h"); f = F1.connect(); f.ask("SELECT pg_reload_conf()")
    wait(lambda: F1.connect().one("SHOW recovery_min_apply_delay") == "1h")
    print("5. target removed, F1 has caught up:", f.one("SELECT count(*) FROM payments"), "payments, and the delay is 1h again")

def count(server):                                          # asks, but waits for a lock for 2 seconds at most
    try: return server.connect(options="-c lock_timeout=2000").one("SELECT count(*) FROM payments") + " payments"
    except RuntimeError as e: return str(e)

def lock():                                                 # the same rescue when nobody wrote before the DROP
    L = leader(); db = L.connect(); db.ask("CREATE TABLE payments AS SELECT n AS id FROM generate_series(1, 1001) n")
    F1 = follower(L); F1.set(recovery_min_apply_delay="1h"); F1.stop(); F1.start()
    before = db.one("SELECT pg_current_wal_lsn()"); db.ask("DROP TABLE payments")
    wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE flush_lsn = pg_current_wal_lsn()"))
    wait(lambda: F1.connect().ask("SELECT 1 FROM pg_locks WHERE mode = 'AccessExclusiveLock' AND granted"))
    print("1. DROP TABLE on L. F1 waits an hour before the COMMIT, and a question to F1 gets:"); print("  ", count(F1))
    log = tool("pg_waldump", "-p", F1.dir + "/pg_wal", "-s", before, "-e", db.one("SELECT pg_current_wal_lsn()")).splitlines()
    place = lambda line: line.split("lsn: ")[1].split(",")[0]
    commit = [l for l in log if "COMMIT" in l][0]; drop = commit.split("tx:")[1].split(",")[0]
    first = [l for l in log if l.split("tx:")[1].split(",")[0] == drop][0]
    F1.set(recovery_target_lsn=place(first), recovery_target_inclusive="off", recovery_min_apply_delay="0"); F1.stop()
    tool("pg_ctl", "-D", F1.dir, "-w", "-l", F1.dir + ".log", "-o", f"-k {F1.door}", "start", check=False)
    print("2. target before the first record of the DROP. F1 doesn't start:")
    print("  ", [l.split("FATAL:")[1].strip() for l in open(F1.dir + ".log") if "FATAL" in l][-1])
    F1.set(recovery_target_lsn=place(commit)); F1.start(); f = F1.connect()
    wait(lambda: f.one("SELECT pg_get_wal_replay_pause_state()") == "paused")
    print("3. target before the COMMIT. F1 starts, and a question gets:"); print("  ", count(F1))
    f.ask("SELECT pg_promote()"); print("4. F1 is promoted at this place:", count(F1))

def fork():                                                 # L dies with a row that F1 doesn't have, and comes back as a follower
    L = leader(); db = L.connect(); db.ask("CREATE TABLE moves AS SELECT 41 AS n"); F1 = follower(L)
    wait(lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_lsn()"))
    F1.stop(); db.ask("INSERT INTO moves VALUES (42)"); L.stop("immediate")
    F1.start(); f = F1.connect(); f.ask("SELECT pg_promote()"); f.ask("INSERT INTO moves VALUES (43)")
    open(L.dir + "/standby.signal", "w").close(); L.set(primary_conninfo=f"host={F1.door} user=ada"); L.start()
    said = lambda: [l for l in open(L.dir + ".log") if "forked off" in l]
    wait(said); print("old L's log:", said()[0].split("LOG:")[1].split(" before ")[0].strip(), "before current recovery point")
    moves = "SELECT string_agg(n::text, ' ' ORDER BY n) FROM moves"
    print("F1, the new leader, has:   ", f.one(moves)); print("old L still answers with:  ", L.connect().one(moves))

what = sys.argv[1] if sys.argv[1:] else "report"
others = {"report": report, "late": late, "lock": lock, "fork": fork}
others[what]() if what in others else fill("100MB" if what == "limit" else None)
