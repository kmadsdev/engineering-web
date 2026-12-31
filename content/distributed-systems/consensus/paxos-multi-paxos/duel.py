# Two callers who overtake each other. How long until something is chosen? Run: python3 duel.py
# REF-QUORUM: five acceptors, 0.3 ms each way, a flush takes 0.9 ms, or scatters around it (p99 12 ms).
import heapq, math, random, sys

WAY, FLUSH, SIGMA = 0.3, 0.9, math.log(12 / 0.9) / 2.326
LIMIT = 60.0


def duel(rng, offsets, pause, scatter, limit=LIMIT):
    """Returns (ms until three have accepted one number, highest number used)."""
    promised, noted = [0] * 5, {}
    state = [{"n": 0, "yes": 0, "told": False} for _ in offsets]
    todo, count, top = [], 0, 0

    def later(t, *what):
        nonlocal count
        count += 1
        heapq.heappush(todo, (round(t, 4), count, what))

    for who, t in enumerate(offsets):
        later(t, "start", who, 0)
    while todo:
        now, _, (kind, who, n, *rest) = heapq.heappop(todo)
        if now > limit:
            return None, top
        me = state[who]
        if kind == "start":
            seen = max(promised) if me["n"] else 0               # the refusal told it the number to beat
            n = who + 1                                          # caller 1 has 1, 3, 5 ..., caller 2 has 2, 4, 6 ...
            while n <= max(seen, me["n"]):
                n += len(offsets)
            me.update(n=n, yes=0, told=False)
            top = max(top, me["n"])
            for i in range(5):
                later(now + WAY, "ask", who, me["n"], i)
        elif kind in ("ask", "tell"):
            i = rest[0]
            store = FLUSH * math.exp(rng.gauss(0, SIGMA)) if scatter else FLUSH
            if n < promised[i] or (kind == "ask" and n == promised[i]):
                later(now + WAY, "no", who, n)
            else:
                promised[i] = n
                later(now + store + (0 if kind == "tell" else WAY), "noted" if kind == "tell" else "yes", who, n)
        elif kind == "noted":
            noted[n] = noted.get(n, 0) + 1
            if noted[n] == 3:
                return now, top
        elif n == me["n"]:
            if kind == "yes":
                me["yes"] += 1
                if me["yes"] == 3 and not me["told"]:
                    me["told"] = True
                    for i in range(5):
                        later(now + WAY, "tell", who, n, i)
            elif kind == "no":
                me["n"] += 0.5                                   # ignore the other answers to this number
                later(now + pause(rng), "start", who, 0)


PAUSES = {"no pause": lambda r: 0.0, "random, up to 3 ms": lambda r: r.uniform(0, 3), "random, up to 100 ms": lambda r: r.uniform(0, 100)}


def many(pause, scatter, callers=2, runs=1000, seed=32):
    rng, times = random.Random(seed), []
    for _ in range(runs):
        t, _ = duel(rng, [0.0] + [rng.uniform(0, 3) for _ in range(callers - 1)], pause, scatter)
        times.append(t if t is not None else float("inf"))
    return sorted(times)


def q(times, p):
    t = times[int(len(times) * p)]
    return f"{t:6.1f}" if t < float("inf") else "  > 60"


if __name__ == "__main__":
    t, top = duel(random.Random(1), [0.0, 1.0], PAUSES["no pause"], False, 30.0)
    print(f"same speed, second caller 1.0 ms later, no pause: after 30 ms {'nothing is chosen' if t is None else t}, highest number so far {top}")
    print("callers  flush     pause                  p50     p99    open after 60 ms")
    for callers in (2, 5):
        for scatter in (False, True):
            for name, pause in PAUSES.items():       # 1,000 runs for each line
                ts = many(pause, scatter, callers)
                lost = sum(t == float("inf") for t in ts) / len(ts)
                print(f"{callers:7}  {'scatters' if scatter else 'equal':8}  {name:20} {q(ts, .5)}  {q(ts, .99)}   {100 * lost:5.1f} %")
