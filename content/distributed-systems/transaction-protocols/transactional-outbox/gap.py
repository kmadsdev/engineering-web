# How many events does a reader with a bookmark lose? Run: python3 gap.py [seconds]
# 116 quick transactions a second, and next to them slow ones that stay open for 5 to 400 ms.
# Four readers look every 100 ms, each with its own rule. Needs PostgreSQL 13 or newer, uses pg.py.
import math, queue, random, sys, threading, time
import pg

RATE, POLL, LONG = 116, 0.100, (5, 10, 20, 50, 100, 200, 400)
SECONDS = float(sys.argv[1]) if len(sys.argv) > 1 else 40

def lost_share(long_ms, rate=RATE, poll_ms=POLL * 1000, quick_ms=1.0):   # closed form, for quick neighbors only
    m = max(0.0, long_ms - quick_ms)              # a later number must be committed and read before this one commits
    a, r = min(poll_ms, m), rate / 1000
    return (a - (math.exp(-r * (m - a)) - math.exp(-r * m)) / r) / poll_ms

def main():
    random.seed(73)
    home = pg.start("synchronous_commit=off")     # the flush isn't what we measure here
    db = pg.Conn(home)
    db.q("""CREATE TABLE orders (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, total_cents bigint);
            CREATE TABLE outbox (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                                 xid xid8 NOT NULL DEFAULT pg_current_xact_id(), kind text);
            CREATE INDEX ON outbox (xid, id);
            CREATE TABLE tray (id bigint PRIMARY KEY)""")
    plan, t = [], 0.0
    while t < SECONDS:
        t += random.expovariate(RATE)
        plan.append((t, "quick", 0))
    for kind in ("after", "before"):              # the pause comes after the number is drawn, or before
        for ms in LONG:
            t = 0.0
            while t < SECONDS:
                t += random.expovariate(2.5)
                plan.append((t, kind, ms))
    work, committed, begin = queue.Queue(), {}, time.perf_counter() + 0.5
    for job in sorted(plan):
        work.put(job)

    def writer():
        c = pg.Conn(home)
        while True:
            try:
                at, kind, ms = work.get_nowait()
            except queue.Empty:
                return
            time.sleep(max(0, begin + at - time.perf_counter()))
            c.q("BEGIN; INSERT INTO orders (total_cents) VALUES (5990)")
            if kind == "before":
                time.sleep(ms / 1000)
            number = int(c.one(f"INSERT INTO outbox (kind) VALUES ('{kind}') RETURNING id"))
            c.q(f"INSERT INTO tray VALUES ({number})")
            if kind == "after":
                time.sleep(ms / 1000)
            c.q("COMMIT")
            committed[number] = (time.perf_counter(), kind, ms)

    seen = [{} for _ in range(4)]                 # per rule: number of the event -> when it was read
    def reader(stop):
        c, last_a, last_b, last_c, n = pg.Conn(home), 0, 0, (0, 0), 0
        old = "xid < pg_snapshot_xmin(pg_current_snapshot())"
        while not stop.is_set():
            n += 1
            time.sleep(max(0, begin + n * POLL - time.perf_counter()))
            a = [int(i) for i, in c.q(f"SELECT id FROM outbox WHERE id > {last_a} ORDER BY id")]
            b = [int(i) for i, in c.q(f"SELECT id FROM outbox WHERE id > {last_b} AND {old} ORDER BY id")]
            both = [(int(x), int(i)) for x, i in c.q(f"SELECT xid, id FROM outbox WHERE (xid, id) > ('{last_c[0]}'::xid8, {last_c[1]}) AND {old} ORDER BY xid, id")]
            d = [int(i) for i, in c.q("DELETE FROM tray RETURNING id")]
            now = time.perf_counter()
            last_a, last_b, last_c = (a or [last_a])[-1], (b or [last_b])[-1], (both or [last_c])[-1]
            for rule, numbers in enumerate((a, b, [i for _, i in both], d)):
                for i in numbers:
                    assert i not in seen[rule]    # nobody reads an event twice
                    seen[rule][i] = now

    stop, writers = threading.Event(), [threading.Thread(target=writer) for _ in range(64)]
    look = threading.Thread(target=reader, args=(stop,))
    for th in writers + [look]:
        th.start()
    for th in writers:
        th.join()
    time.sleep(3 * POLL)
    stop.set(); look.join()

    print(f"{len(committed):,} events in {SECONDS:.0f} s, four readers, one look every {POLL * 1000:.0f} ms\n")
    print("rule of the reader                    lost   wait p50   p99    longest")
    for rule, name in enumerate(("id > last", "id > last, older ones finished", "(xid, id) > last, older ones finished", "take all rows and delete them")):
        waits = sorted((seen[rule][i] - committed[i][0]) * 1000 for i in seen[rule])
        print(f"{name:37} {len(committed) - len(seen[rule]):5,} {waits[len(waits) // 2]:7.0f} ms {waits[int(len(waits) * .99)]:4.0f} ms {waits[-1]:5.0f} ms")
    assert len(seen[2]) == len(seen[3]) == len(committed)
    print("\nopen after the number   events   lost with id > last   computed")
    for ms in (0,) + LONG:
        kind = "after" if ms else "quick"
        mine = [i for i, v in committed.items() if v[1:] == (kind, ms)]
        gone = sum(i not in seen[0] for i in mine)
        print(f"{ms or 'under 1':>12} ms {len(mine):14,} {gone:8,} = {100 * gone / len(mine):4.1f} % {100 * lost_share(ms):13.1f} %")

if __name__ == "__main__":
    main()
