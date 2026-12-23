"""How large may an aggregate be? The closed form, a simulation next to it, and the times of the slow motion. Run: python3 size.py table | check | clock"""
import random, sys
T = 0.020                                       # s from reading to saving: load 1 ms, price and stock 17 ms, save 2 ms
assert abs(T - (0.001 + 0.017 + 0.002)) < 1e-12

def failed(n, t=T): return n * t                # each save spoils everybody who read in the t before it
def tries(n, t=T): return 1 / (1 - n * t)
def wait(n, t=T): return n * t * t / (2 * (1 - n * t))      # mean wait for a lock that everybody holds for t (M/D/1 queue)

def simulate(n, t=T, pause=0.5, seconds=4000):
    """n changes a second arrive at random. Whoever fails comes back after a random pause. No formula in here."""
    import heapq
    rnd, events, commits, attempts, last = random.Random(42), [], 0, 0, -1.0
    now = 0.0
    while now < seconds:
        now += rnd.expovariate(n); heapq.heappush(events, (now, 0, 0.0))
    while events:
        now, kind, read = heapq.heappop(events)
        if now > seconds: break
        if kind == 0: heapq.heappush(events, (now + t, 1, now))                 # reads now, saves after t
        elif last > read: attempts += 1; heapq.heappush(events, (now + rnd.expovariate(1 / pause), 0, 0.0))
        else: attempts += 1; commits += 1; last = now
    return attempts / commits

def table():
    print("changes/s at one root | fail | tries per save | lock: wait ms")
    for n in (1, 4.6, 25, 46, 50):
        full = n * T >= 1
        print(f"{n:>21} | {failed(n):4.0%} | " + ("no end" if full else f"{tries(n):.2f}").rjust(14) + " | " + ("no end" if full else f"{wait(n) * 1000:.1f}").rjust(13))
    assert round(46 * 0.020, 2) == 0.92 and round(1 / 0.08, 1) == 12.5 == round(tries(46), 1) and round(wait(46) * 1000) == 115
    assert 1 / T == 50 and 0.5 / T == 25 and round(1 / (T + 0.160), 1) == 5.6

def check():
    print("changes/s | tries per save, simulated | 1/(1 - n t)")
    for n in (4.6, 25, 40):
        print(f"{n:>9} | {simulate(n):25.2f} | {tries(n):11.2f}")

def clock():
    ronja, emil = 0, 6                          # ms: the moments at which both read
    saved = ronja + 18; done = ronja + 20; late = emil + 18
    again = late + 1; decided = again + 1       # 0 rows and rollback, then 1 ms to load version 8
    for ms, who, what in ((ronja, "Ronja", "reads version 7, total 1500"), (emil, "Emil", "reads version 7, total 1500"), (saved, "Ronja", "UPDATE ... WHERE version = 7: 1 row"),
                          (done, "Ronja", "COMMIT, version 8, total 1900"), (late, "Emil", "UPDATE ... WHERE version = 7: 0 rows"), (again, "Emil", "reads again"),
                          (decided, "Emil", f"has version 8, total 1900: {1900 + 400} > 2000, refused")):
        print(f"{ms:>3} ms  {who:<6}{what}")

if __name__ == "__main__": {"table": table, "check": check, "clock": clock}[sys.argv[1]]()
