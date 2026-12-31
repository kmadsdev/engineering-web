# Transfers per second when all of them touch one row, on two real PostgreSQL servers: one commit on one
# server, two phases side by side, two phases with a round trip of 0.6 ms. And the same without a common row.
# Run: python3 hot.py          needs PostgreSQL 13 or later, takes about 40 s
import ctypes, os, statistics, tempfile, threading, time
import pg

CLIENTS, SECONDS = 8, 2.0
settings = ("max_prepared_transactions=64", "autovacuum=off")
home3, home7 = pg.start(*settings), pg.start(*settings)
for home in (home3, home7):
    pg.Conn(home).q("CREATE TABLE account (id int PRIMARY KEY, balance bigint) WITH (fillfactor = 50); "
                    "INSERT INTO account SELECT i, 1000000 FROM generate_series(1, 1000) i")
register = os.open(tempfile.mkstemp(prefix="register-", dir=home3)[1], os.O_WRONLY | os.O_APPEND)

def both(calls):                                   # two statements on two servers at the same time
    for conn, sql in calls:
        pg.pq.PQsendQuery(conn.c, sql.encode())
    for conn, _ in calls:
        while True:
            r = ctypes.c_void_p(pg.pq.PQgetResult(conn.c))
            if not r:
                break
            ok = pg.pq.PQresultStatus(r) == 1
            pg.pq.PQclear(r)
            assert ok, pg.pq.PQerrorMessage(conn.c)
pg.pq.PQgetResult.restype = ctypes.c_void_p

def way(seconds):
    if seconds:
        time.sleep(seconds)

def client(n, mode, hot, stop, out):
    a, b = pg.Conn(home3), pg.Conn(home7)
    ana, count = 7 if hot else 100 + n, 0
    while not stop.is_set():
        tx, count = f"{mode}-{hot}-{n}-{count}", count + 1
        take, give = (f"UPDATE account SET balance = balance {x} 1 WHERE id = {i}" for x, i in (("-", ana), ("+", 200 + n)))
        t = time.perf_counter()
        if mode == "one commit":
            a.q(f"BEGIN; {take}; {give}; COMMIT")
        else:
            w = 0.0003 if mode == "two phases, 0.6 ms apart" else 0
            way(w)
            both([(a, f"BEGIN; {take}; PREPARE TRANSACTION '{tx}'"), (b, f"BEGIN; {give}; PREPARE TRANSACTION '{tx}'")])
            way(w)
            os.write(register, tx.encode() + b"\n")
            os.fsync(register)
            way(w)
            both([(a, f"COMMIT PREPARED '{tx}'"), (b, f"COMMIT PREPARED '{tx}'")])
            way(w)
        out.append(time.perf_counter() - t)
    a.cut(), b.cut()

def measure(mode, hot, clients):
    out, stop = [], threading.Event()
    team = [threading.Thread(target=client, args=(n, mode, hot, stop, out)) for n in range(clients)]
    for t in team:
        t.start()
    time.sleep(SECONDS)
    stop.set()
    for t in team:
        t.join()
    return len(out) / SECONDS, statistics.mean(out) * 1000

if __name__ == "__main__":
    for mode in ("one commit", "two phases"):      # warm up
        measure(mode, True, 2)
    print(f"{'':28} 1 client      {CLIENTS} clients, one row   {CLIENTS} clients, a row each")
    for mode in ("one commit", "two phases", "two phases, 0.6 ms apart"):
        alone, ms = measure(mode, True, 1)
        runs = [(measure(mode, True, CLIENTS)[0], measure(mode, False, CLIENTS)[0]) for _ in range(2)]
        hot, cold = ([r[i] for r in runs] for i in (0, 1))
        print(f"{mode:28} {ms:5.2f} ms  {min(hot):8,.0f} to {max(hot):6,.0f}/s  {min(cold):8,.0f} to {max(cold):6,.0f}/s")
    print("(the flush here is fsync on a Mac, which doesn't wait for the drive itself)")
    left = [int(pg.Conn(h).one("SELECT sum(balance) FROM account")) for h in (home3, home7)]
    assert sum(left) == 2 * 1000 * 1_000_000, left
