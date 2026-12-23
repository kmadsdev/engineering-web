# The herd on home:bestsellers, computed. Run: python3 stampede.py slow | pools | cures | dice | expiry
# 2,000 reads/s, one query needs 0.8 s of a core, 24 cores, 24 servers with 10 connections each, visitors wait 5 s.
# Cache trips (0.25 ms) and all other load are left out. Queries share the cores equally.
import math, random, sys
from collections import deque
READS, WORK, CORES, SERVERS, PATIENCE, LOCK, LOOK = 2000, 0.8, 24, 24, 5.0, 3.0, 0.050
STEP = 1 / READS                                            # one request per step of 0.5 ms

class Database:
    def __init__(self, pool): self.pool, self.running, self.done, self.started, self.most = pool, deque(), 0.0, 0, 0
    def start(self, who): self.running.append((self.done, who)); self.started += 1; self.most = max(self.most, len(self.running))
    def step(self):                                         # `done` = seconds of work that each running query has got
        self.done += STEP * min(1, CORES / max(1, len(self.running)))
        if self.running and self.done - self.running[0][0] >= WORK - 1e-9: return self.running.popleft()[1]

def herd(pool=240, patience=PATIENCE, until=12.0, show=()):
    db, line, k = Database(pool), deque(), 0
    first_work = {}
    while k * STEP < until:
        t = k * STEP
        while db.running and t - db.running[0][1] >= patience: db.running.popleft()   # gives up, all its work is lost
        while line and t - line[0] >= patience: line.popleft()
        line.append(t)
        while line and len(db.running) < pool: db.start(line.popleft())
        if round(t, 4) in show: print(f"{t*1000:6,.0f} ms  {k+1:6,} came  {len(db.running):3} run  {len(line):6,} in line   Mia's query has {(db.done)*1000:4.0f} of 800 ms")
        k += 1
        if db.step() is not None: return k * STEP, k, db.started
    return None, k, db.started

def left_behind(pool):
    """Requests that came before the first result and give up, if nobody looks into the cache again before asking."""
    first = herd(pool, PATIENCE, 30)[0]
    if not first: return None
    db, line, k, answered = Database(pool), deque(), 0, 0
    came = round(first * READS)
    while k * STEP < first + PATIENCE + 1:
        t = k * STEP
        while db.running and t - db.running[0][1] >= PATIENCE: db.running.popleft()
        while line and t - line[0] >= PATIENCE: line.popleft()
        if k < came: line.append(t)
        while line and len(db.running) < pool: db.start(line.popleft())
        db.done += STEP * min(1, CORES / max(1, len(db.running)))
        while db.running and db.done - db.running[0][0] >= WORK - 1e-9: db.running.popleft(); answered += 1
        k += 1
    return came - answered

def alone_in_crowd(pool): f = CORES / READS; return pool / READS + (WORK - f - f * math.log(pool / CORES)) * pool / CORES

def slow():
    herd(show=(0.0, 0.012, 0.12, 0.8, 2.0, 4.9995))
    t, came, _ = herd(patience=99)
    print(f"visitors with endless patience: first result after {t:.2f} s, {came:,} have come (closed form {alone_in_crowd(240):.2f} s)")
    assert abs(t - alone_in_crowd(240)) < 0.01 and abs(12 + 12 * math.log(10) - 39.6) < .1
    print(f"their queries, if nobody looks again: {came:,} x 0.8 s / 24 cores = {came*WORK/CORES:.0f} s of work")
    t, came, started = herd(until=600)
    print(f"visitors who leave after 5 s: first result after {t}, {came:,} have come in 600 s, {started:,} queries were started")

def pools():
    print("connections  a query takes  first result, visitors leave after 5 s  lost in line")
    for p in (24, 48, 96, 144, 168, 240, 480):
        t = herd(p, 99, 60)[0]; u = herd(p, 5.0, 30)[0]
        g = left_behind(p); print(f"{p:11}  {t:9.2f} s    {'%.2f s' % u if u else 'never':38}  {f'{g:,}' if u else '-'}")

def cure(way, cold=False, dies=False, until=8.0):
    """The first 8 s after 12:01:00.000. Returns queries, most at once, longest wait, oldest answer, failed requests.
    A copy lives for 60 s, so every way gives answers up to 60 s old. Older ones only come from `old`."""
    db, wait, old = Database(240), [deque() for _ in range(100)], not cold
    ready, locked, killed, longest, oldest, failed = None, -1, not dies, 0.0, 60.0, 0
    merged = {}
    for k in range(int(until * READS)):
        t = k * STEP
        if db.running and not killed and t >= 0.4: db.running.popleft(); killed = True          # the first renewer dies halfway
        def ask(a):                                         # one look at the cache at time t by the request of time a
            nonlocal locked, longest, oldest
            if ready is not None: longest = max(longest, t - a); return True
            if way == "merge":
                if k % SERVERS not in merged and a == t: merged[k % SERVERS] = 1; db.start(a)
            elif t >= locked: locked = t + LOCK; db.start(a)
            if way == "old" and old: oldest = max(oldest, 60 + t); return True
        if not ask(t): wait[k % 100].append(t)
        again = [a for a in wait[k % 100] if a != t]        # those who look again, 50 ms later
        for a in again:
            if t - a >= PATIENCE: failed += 1; wait[k % 100].remove(a)
            elif ask(a): wait[k % 100].remove(a)
        if db.step() is not None and ready is None: ready = t + STEP
    return db.started, db.most, longest, oldest, failed

def cures():
    global LOCK
    print("way                                queries  at once  longest wait  oldest answer  failed")
    row = lambda name, r: print(f"{name:34} {r[0]:7}  {r[1]:7}  {r[2]:9.2f} s  {r[3]:10.1f} s  {r[4]:7,}")
    row("merge inside each server", cure("merge")); row("lock, others look every 50 ms", cure("lock"))
    row("old value, one renewer", cure("old")); row("  the same, no old value there", cure("old", cold=True))
    row("lock of 3 s, its holder dies", cure("lock", dies=True)); row("old value, the renewer dies", cure("old", dies=True))
    LOCK = 10.0; r = cure("lock", dies=True, until=16); row("lock of 10 s, its holder dies", r)
    assert abs(r[4] - (10.8 - 5) * READS) < 150             # everyone who came in the first 5.8 s, up to one look

def first_roll(reads, beta, rnd, start, chance=False):
    """Rolls the dice for one lifetime. Returns seconds before expiry of the first refresh (or None) and the number of queries."""
    first, n, left = None, 0, start
    while left > 0 and (first is None or left > first - WORK):
        if rnd.random() < math.exp(-left / (WORK * beta)): n += 1; first = first or left
        left -= rnd.expovariate(reads) if chance else 1 / reads    # the next request, at a random or an even distance
    return first, n

def dice():
    print("seconds left  chance per read  refreshes that start per second")
    for s in (12, 8, 6, 4, 2, 1): print(f"{s:12}  {math.exp(-s/WORK):14.5%}  {READS*math.exp(-s/WORK):10.3f}")
    rnd = random.Random(7)
    for beta in (0.5, 1, 2):
        runs = [first_roll(READS, beta, rnd, 14 * WORK * beta + 2) for _ in range(300)]
        early = sum(f for f, _ in runs) / 300; n = sum(n for _, n in runs) / 300
        theory = WORK * beta * (math.log(READS * WORK * beta) + 0.5772), math.exp(1 / beta)
        print(f"beta {beta:3}: first refresh {early:4.1f} s early (formula {theory[0]:4.1f}), {n:3.1f} queries (formula {theory[1]:3.1f}), most in 300 runs {max(n for _, n in runs)}")
        assert abs(early - theory[0]) < 0.4 * beta and abs(n - theory[1]) < 1.2 / beta
    for reads in (1, 5, 20, 2000): print(f"{reads:5} reads/s: nobody rolls in time in {math.exp(-reads*WORK):8.3%} of the lifetimes")
    for name, chance in (("at even distances", False), ("at random", True)):   # 100 requests in the time of one query
        n = sum(first_roll(125, 1, rnd, 9.6, chance)[1] for _ in range(5000)) / 5000
        print(f"5,000 rounds, requests {name:17}: {n:.2f} queries on average (e = {math.e:.2f})")
        assert abs(n - math.e) < 0.12

def expiry(quiet=False):
    """A job writes the 1,000,000 most-read fragments in 10 s, each with a life of 24 h. What happens 24 h later?"""
    groups, a = [], 1                                       # fragments of nearly equal rank share one entry
    while a <= 1_000_000: b = min(1_000_001, a + max(1, a // 200)); groups.append((b - a, 620 / ((a + b - 1) / 2) ** 0.8)); a = b
    e = lambda x: math.exp(-x) if x > 0 else 1.0
    def misses(t, w): return sum(n * ((1 - e(r * t)) if t < w else (e(r * (t - w)) - e(r * t))) / w for n, r in groups)
    together = [(t, misses(t, 10)) for t in [x / 2 for x in range(0, 241)]]
    spread = misses(4.4 * 3600, 4.8 * 3600)
    if quiet: return together, spread
    peak = max(together, key=lambda p: p[1]); over = [t for t, m in together if m > 11000]
    print(f"these fragments get {sum(n*r for n, r in groups):,.0f} reads/s")
    print(f"same life for all: {peak[1]:,.0f} misses/s at second {peak[0]:.0f}, above the free 11,000/s from second {over[0]} to {over[-1]}, {sum(m for _, m in together if m > 11000)/len(over):,.0f} on average there")
    print(f"24 h +/- 10 %:     at most {1e6/(4.8*3600):.0f} misses/s, for 4.8 hours")
    assert spread <= 1e6 / (4.8 * 3600)

if __name__ == "__main__": {"slow": slow, "pools": pools, "cures": cures, "dice": dice, "expiry": expiry}[sys.argv[1]]()
