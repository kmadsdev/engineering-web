"""What the lock of a taken receipt looks like inside the page, and what two workers do without SKIP LOCKED.
Run: python3 row_lock.py      Uses the throwaway cluster of sql_queue.py."""
import threading, time
from sql_queue import Session, start, stop
SEE = ("SELECT t_xmin, t_xmax, array_to_string((heap_tuple_infomask_flags(t_infomask, t_infomask2)).raw_flags, ' '), "
       "encode(substring(get_raw_page('receipts', 0) FROM lp_off + 1 FOR 24), 'hex') "
       "FROM heap_page_items(get_raw_page('receipts', 0)) WHERE lp = 1;")
TAKE = "SELECT order_id FROM receipts ORDER BY id LIMIT 1 FOR UPDATE"

def look(s, title):
    xmin, xmax, flags, raw = s.ask(SEE)[0].split("|")
    print(f"{title}\n  xmin {xmin}  xmax {xmax}  {flags}\n  {' '.join(raw[i:i + 8] for i in range(0, 48, 8))}")

def fill(s, n):
    s.ask("TRUNCATE receipts RESTART IDENTITY; INSERT INTO receipts (order_id, body) "
          f"SELECT 7000 + g, 'receipt' FROM generate_series(1, {n}) g;")

def race(a, b, how):                             # A works 200 ms, B asks 10 ms after A
    fill(b, 3)
    a.ask("BEGIN; " + TAKE + how + ";")
    end = threading.Thread(target=lambda: (time.sleep(0.2), a.ask("DELETE FROM receipts WHERE order_id = 7001; COMMIT;")))
    end.start(); time.sleep(0.01); t = time.perf_counter()
    got = b.ask("BEGIN; " + TAKE + how + ";")
    print(f"{how.strip() or 'plain FOR UPDATE'}: B gets {got[0] if got else 'no row'} after {1000 * (time.perf_counter() - t):.0f} ms")
    end.join(); b.ask("ROLLBACK;")

def team(workers, how, jobs=32, work=0.05):      # each worker: take, 50 ms of work, delete, until the table is empty
    def one(s):
        while s.ask("SELECT count(*) FROM receipts;")[0] != "0":
            got = s.ask("BEGIN; " + TAKE + how + ";")
            if got: time.sleep(work); s.ask(f"DELETE FROM receipts WHERE order_id = {got[0]};")
            s.ask("COMMIT;")
            if not got: time.sleep(0.002)
    crew = [Session() for _ in range(workers)]
    fill(crew[0], jobs); t = time.perf_counter()
    threads = [threading.Thread(target=one, args=(s,)) for s in crew]
    [x.start() for x in threads]; [x.join() for x in threads]
    return time.perf_counter() - t

start()
try:
    a, b = Session(), Session()
    b.ask("CREATE EXTENSION pageinspect; CREATE TABLE receipts (id bigserial PRIMARY KEY, order_id bigint, attempts int DEFAULT 0, body text);")
    fill(b, 3); look(b, "ready")
    a.ask("BEGIN; " + TAKE + " SKIP LOCKED;"); look(b, "taken by A, not finished")
    print("  A's transaction:", a.ask("SELECT pg_current_xact_id();")[0])
    a.p.kill(); a.p.wait(); time.sleep(0.05); look(b, "A was killed")
    print("  B takes", b.ask("BEGIN; " + TAKE + " SKIP LOCKED;")[0]); look(b, "taken by B")
    b.ask("DELETE FROM receipts WHERE order_id = 7001;"); look(b, "deleted by B, not committed"); b.ask("COMMIT;")
    a = Session()
    race(a, b, ""); race(a, b, " NOWAIT"); race(a, b, " SKIP LOCKED")
    for how in ("", " SKIP LOCKED"):
        print(f"32 receipts of 50 ms, {how.strip() or 'plain FOR UPDATE'}:", ", ".join(f"{n} worker{'s' * (n > 1)} {team(n, how):.2f} s" for n in (1, 4)))
finally: stop()
