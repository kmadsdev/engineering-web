# How long a finished event waits for the next look, at 116 orders a second. Run: python3 waiting.py
import math, random, threading, time
import pg

SECONDS = 12

def main():
    random.seed(7001)
    home = pg.start("synchronous_commit=off")
    db = pg.Conn(home)
    db.q("CREATE TABLE outbox (id bigint, reader int, body text); CREATE INDEX ON outbox (reader, id)")
    looks, written, read, empty, stop, writing = (1, 10, 100, 1000), {}, {}, {}, threading.Event(), [True]

    def relay(every):
        c, n, begin = pg.Conn(home), 0, time.perf_counter()
        empty[every] = [0, 0]
        while not stop.is_set():
            n = max(n + 1, int((time.perf_counter() - begin) * 1000 / every))    # a look that comes too late is skipped
            time.sleep(max(0, begin + n * every / 1000 - time.perf_counter()))
            rows = c.q(f"DELETE FROM outbox WHERE reader = {every} RETURNING id")
            now = time.perf_counter()
            if writing:
                empty[every][0] += 1; empty[every][1] += not rows
            for i, in rows:
                read[every, int(i)] = now

    threads = [threading.Thread(target=relay, args=(every,)) for every in looks]
    for th in threads: th.start()
    begin, t, i = time.perf_counter(), 0.0, 0
    while t < SECONDS:
        t += random.expovariate(116); i += 1
        time.sleep(max(0, begin + t - time.perf_counter()))
        db.q(f"INSERT INTO outbox SELECT {i}, reader, 'created' FROM unnest(ARRAY[1, 10, 100, 1000]) reader")   # one tray per relay
        written[i] = time.perf_counter()
    writing.clear(); time.sleep(1.2); stop.set()
    for th in threads: th.join()
    print(f"{i:,} events in {SECONDS} s\nlook every   mean wait   half of it    longest   looks/s   in vain   computed")
    for every in looks:
        waits = [(read[every, n] - at) * 1000 for n, at in written.items()]
        n, vain = empty[every]
        print(f"{every:7,} ms {sum(waits) / len(waits):8.1f} ms {every / 2:9.1f} ms {max(waits):7.0f} ms {n / SECONDS:9.0f} {100 * vain / n:7.0f} % {100 * math.exp(-0.116 * every):8.0f} %")

if __name__ == "__main__":
    main()
