# Four workers, one door, long connections. Who gets them if the kernel always asks in the same order, if a worker goes
# to the end of the list after every 16th connection, and if the kernel draws lots?
# Model: 400 new connections a second, each keeps its worker busy for 1 ms at the start. Run: python3 workers.py
import random
RATE, WORK, WORKERS, N = 400, 0.001, 4, 400_000

def shares(rule, seed=1):
    rnd, t, free, got, order = random.Random(seed), 0.0, [0.0] * WORKERS, [0] * WORKERS, list(range(WORKERS))
    for _ in range(N):
        t += rnd.expovariate(RATE)
        asleep = [w for w in order if free[w] <= t]
        if rule != "lots": w = asleep[0] if asleep else min(range(WORKERS), key=free.__getitem__)
        else: w = rnd.randrange(WORKERS)
        free[w] = max(t, free[w]) + rnd.expovariate(1 / WORK); got[w] += 1
        if rule == "every 16th" and got[w] % 16 == 0: order.remove(w); order.append(w)
    return [g / N for g in got]

def erlang(a):                                           # share that worker k gets when the ones before it are busy
    blocked, out = 1.0, []
    for k in range(1, WORKERS + 1):
        nxt = a * blocked / (k + a * blocked); out.append(blocked - nxt); blocked = nxt
    return out

same, moved, lots, formula = shares("same order"), shares("every 16th"), shares("lots"), erlang(RATE * WORK)
assert all(abs(s - f) < 0.005 for s, f in zip(same, formula))
print("share of the connections, in %        w1    w2    w3    w4")
for name, s in ("same order, simulated", same), ("same order, Erlang's formula", formula), ("to the end after every 16th", moved), ("by lot, simulated", lots):
    print(f"{name:33}", "".join(f"{x * 100:6.1f}" for x in s))
print("later 40,000 requests a second of 50 us come over them, 2.0 cores of work. Each worker has one core:")
for name, s in ("same order", formula), ("by lot", lots):
    print(f"{name:33}", "".join(f"{x * 200:5.0f}%" for x in s))
