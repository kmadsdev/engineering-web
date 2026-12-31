# The outbox nobody can empty: how long one look takes while an old transaction stays open. Run: python3 growth.py
# The planner is kept from reading the whole table: it did, because it took the table for nearly empty.
# Rows of 1 KB are sent and then deleted, marked, or left behind a bookmark. 100 new ones are always waiting.
import time
import pg

STEP, STEPS, BODY = 50_000, 4, "repeat(md5(g::text), 31)"      # 992 bytes, stored as they are
LOOK = {"delete": "SELECT id, body FROM {t} ORDER BY id LIMIT 100",
        "mark": "SELECT id, body FROM {t} WHERE sent_at IS NULL ORDER BY id LIMIT 100",
        "bookmark": """SELECT id, body FROM {t} WHERE (xid, id) > ((SELECT xid FROM marks WHERE reader = '{t}'), (SELECT id FROM marks WHERE reader = '{t}'))
                       AND xid < pg_snapshot_xmin(pg_current_snapshot()) ORDER BY xid, id LIMIT 100"""}
DONE = {"delete": "DELETE FROM {t} WHERE id <= {last} AND id > {last} - {n}",
        "mark": "UPDATE {t} SET sent_at = now() WHERE id <= {last} AND id > {last} - {n}", "bookmark": "CALL move('{t}', {last}, {n})"}

def main():
    home = pg.start("autovacuum=off", "synchronous_commit=off", "shared_buffers=1GB", "max_wal_size=8GB", "jit=off", "enable_seqscan=off")
    db, old = pg.Conn(home), pg.Conn(home)
    db.q("""CREATE TABLE marks (reader text PRIMARY KEY, xid xid8, id bigint);
            CREATE PROCEDURE move(t text, last bigint, n bigint) LANGUAGE plpgsql AS $$
            DECLARE x xid8; BEGIN
              EXECUTE format('SELECT xid FROM %I WHERE id = %s', t, last) INTO x;
              FOR i IN REVERSE 2499..0 LOOP UPDATE marks SET xid = x, id = last - i * n / 2500 WHERE reader = t; COMMIT; END LOOP;
            END $$""")                            # the bookmark moves 2,500 times a step, so 20 events at a time
    result = {}
    for held in (False, True):
        for way in LOOK:
            t = f"{way}_{'held' if held else 'free'}"
            db.q(f"CREATE TABLE {t} (id bigint PRIMARY KEY, sent_at timestamptz, body text, xid xid8 DEFAULT pg_current_xact_id()); ALTER TABLE {t} ALTER body SET STORAGE EXTERNAL")
            if way == "mark":
                db.q(f"CREATE INDEX ON {t} (id) WHERE sent_at IS NULL")
            if way == "bookmark":
                db.q(f"CREATE INDEX ON {t} (xid, id); INSERT INTO marks VALUES ('{t}', '0', 0)")
            if held:
                old.q("BEGIN ISOLATION LEVEL REPEATABLE READ; SELECT count(*) FROM pg_class")   # a report that runs and runs
            db.q(f"INSERT INTO {t} SELECT g, NULL, {BODY} FROM generate_series(1, 100) g")
            for step in range(STEPS + 1):
                last = step * STEP
                if step:
                    db.q(f"INSERT INTO {t} SELECT g, NULL, {BODY} FROM generate_series({last - STEP + 101}, {last + 100}) g")
                    db.q(DONE[way].format(t=t, last=last, n=STEP))
                db.q(f"VACUUM ANALYZE {t}"); db.q("VACUUM marks")      # the cleaner comes as often as one could wish
                times = []
                for _ in range(9):
                    begin = time.perf_counter()
                    rows = db.q(LOOK[way].format(t=t, last=last))
                    times.append((time.perf_counter() - begin) * 1000)
                    assert len(rows) == 100 and int(rows[0][0]) == last + 1
                result[way, held, step] = sorted(times)[4]
            result[way, held, "size"] = int(db.one(f"SELECT pg_total_relation_size('{t}')")) / 1e6
            if held:
                old.q("ROLLBACK")
    print("One look for the next 100 events, in ms (median of 9), after so many were sent")
    print("way                                " + "".join(f"{s * STEP:>9,}" for s in range(STEPS + 1)) + "     table")
    for held in (False, True):
        for way in LOOK:
            print(f"{way:9} {'old transaction open' if held else 'cleaner can work':24} "
                  + "".join(f"{result[way, held, s]:9.2f}" for s in range(STEPS + 1)) + f"{result[way, held, 'size']:7.0f} MB")
    # getting rid of a day: row by row, or the whole partition
    db.q(f"""CREATE TABLE p (id bigint, day date, body text, PRIMARY KEY (day, id)) PARTITION BY LIST (day);
             CREATE TABLE p1 PARTITION OF p FOR VALUES IN ('2026-12-29'); CREATE TABLE p2 PARTITION OF p FOR VALUES IN ('2026-12-30');
             INSERT INTO p SELECT g, date '2026-12-29' + (g % 2)::int, {BODY} FROM generate_series(1, 400000) g; CHECKPOINT""")
    print("\nGetting rid of 200,000 sent events")
    for name, sql in (("DELETE", "DELETE FROM p WHERE day = '2026-12-29'"), ("DROP TABLE of the partition", "DROP TABLE p2")):
        lsn, begin = db.one("SELECT pg_current_wal_insert_lsn()"), time.perf_counter()
        db.q(sql)
        ms = (time.perf_counter() - begin) * 1000
        print(f"{name:28} {ms:7.1f} ms {int(db.one(f'SELECT pg_wal_lsn_diff(pg_current_wal_insert_lsn(), {chr(39)}{lsn}{chr(39)})')) / 1e6:8.3f} MB of log")

if __name__ == "__main__":
    main()
