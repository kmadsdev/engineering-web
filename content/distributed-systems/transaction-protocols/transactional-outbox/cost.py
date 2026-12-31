# What the outbox costs the shop: bytes of log, flushes, time, and the price of numbers without gaps. Run: python3 cost.py
import sys, threading, time
import pg

BODY = '{"type":"order.created","order":7001,"note":"'
BODY += "x" * (998 - len(BODY)) + '"}'                                              # 1,000 bytes
ORDER = "INSERT INTO orders (customer_id, total_cents) VALUES (88213, 5990);"
EVENT = f"INSERT INTO outbox (key, body) VALUES ('7001', '{BODY}');"
WAYS = {"the order alone": f"BEGIN; {ORDER} COMMIT",
        "order + outbox row": f"BEGIN; {ORDER} {EVENT} COMMIT",
        "order + message in the log only": f"BEGIN; {ORDER} SELECT pg_logical_emit_message(true, 'outbox', '{BODY}'); COMMIT",
        "order, then event, two commits": (f"BEGIN; {ORDER} COMMIT", f"BEGIN; {EVENT} COMMIT")}

def main():
    # On a Mac only fsync_writethrough reaches the drive itself. Page images are off, they'd depend on the last checkpoint.
    home = pg.start("full_page_writes=off", "autovacuum=off", *(["wal_sync_method=fsync_writethrough"] if sys.platform == "darwin" else []))
    db = pg.Conn(home)
    db.q("""CREATE TABLE orders (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, customer_id bigint, total_cents bigint);
            CREATE TABLE outbox (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, key text, body text);
            CREATE TABLE counter (last bigint); INSERT INTO counter VALUES (0)""")
    assert len(BODY) == 1000
    print("One order, one event of 1,000 bytes     log per order   flushes   time (median of 200)")
    for name, sql in WAYS.items():
        times, parts = [], sql if isinstance(sql, tuple) else (sql,)
        db.q(parts[0]); db.q("SELECT pg_stat_force_next_flush()")
        lsn, syncs = db.one("SELECT pg_current_wal_insert_lsn()"), int(db.one("SELECT wal_sync FROM pg_stat_wal"))
        for _ in range(200):
            begin = time.perf_counter()
            for part in parts:
                db.q(part)
            times.append((time.perf_counter() - begin) * 1000)
        size = int(db.one(f"SELECT pg_wal_lsn_diff(pg_current_wal_insert_lsn(), '{lsn}')")) / 200
        db.q("SELECT pg_stat_force_next_flush()")
        flushes = (int(db.one("SELECT wal_sync FROM pg_stat_wal")) - syncs) / 200
        print(f"{name:38} {size:9,.0f} bytes {flushes:9.0f} {sorted(times)[100]:10.1f} ms")

    print("\n16 writers, each transaction goes on for 2 ms after it has its number (commits without a flush)")
    for name, number in (("numbers from a sequence, with gaps", "nextval('outbox_id_seq')"), ("numbers from a counter row, no gaps", None)):
        done, end = [0] * 16, time.perf_counter() + 3
        def writer(me):
            c = pg.Conn(home); c.q("SET synchronous_commit = off")
            while time.perf_counter() < end:
                c.q(f"BEGIN; {ORDER}")
                c.q(f"SELECT {number}" if number else "UPDATE counter SET last = last + 1 RETURNING last")
                time.sleep(0.002)
                c.q("COMMIT")
                done[me] += 1
        threads = [threading.Thread(target=writer, args=(i,)) for i in range(16)]
        for th in threads: th.start()
        for th in threads: th.join()
        print(f"{name:38} {sum(done) / 3:9,.0f} orders/s")

if __name__ == "__main__":
    main()
