# One job and many trips on 1 to 8 processes, with a part that can't be divided. Run: python3 limits.py
import multiprocessing as mp, time

def spin(rounds):                                       # pure computing, no waiting
    x = 0
    for i in range(rounds):
        x += i & 3

def trips(count, share, rounds, lock, ready, go):       # each trip: road, then gate
    ready.release(); go.wait()
    for _ in range(count):
        spin(int(rounds * (1 - share)))
        with lock:
            spin(int(rounds * share))

def job(share, n, rounds, pool):                        # one job: the undivided part first, then all together
    start = time.perf_counter()
    spin(int(rounds * share))
    pool.map(spin, [int(rounds * (1 - share) / n)] * n, chunksize=1)
    return time.perf_counter() - start

def gate(share, n, rounds, count=40):
    lock, ready, go = mp.Lock(), mp.Semaphore(0), mp.Event()
    crew = [mp.Process(target=trips, args=(count, share, rounds, lock, ready, go)) for _ in range(n)]
    for p in crew: p.start()
    for p in crew: ready.acquire()
    start = time.perf_counter(); go.set()
    for p in crew: p.join()
    return n * count / (time.perf_counter() - start)

if __name__ == "__main__":
    mp.set_start_method("fork")
    start = time.perf_counter(); spin(5_000_000); per_ms = int(5_000_000 / (time.perf_counter() - start) / 1000)
    print("processes  job 0 %  job 10 %  job 25 %  trips 10 %  trips 25 %")
    base = {}
    for n in (1, 2, 4, 6, 8):
        with mp.Pool(n) as pool:
            pool.map(spin, [1000] * n, chunksize=1)
            now = [1 / min(job(s, n, per_ms * 500, pool) for _ in range(3)) for s in (0, .10, .25)]
        now += [max(gate(s, n, per_ms * 10) for _ in range(3)) for s in (.10, .25)]
        base = base or now
        print(f"{n:9} " + " ".join(f"{a / b:{w}.2f}" for a, b, w in zip(now, base, (8, 9, 9, 11, 11))))
