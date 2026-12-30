# Two sums about a crowd of clients. Run: python3 crowd.py habits | weeks | csv
import math, random, sys
CLIENTS = 12_000
def someone(n, one_in): return 1 - (1 - 1 / one_in) ** n                 # at least one of n clients has the habit
GROUPS = {"look after it": (1500, 4), "get to it some day": (700, 20), "nobody is there": (200, None)}   # clients, mean weeks
def left(week): return sum(n * (math.exp(-week / m) if m else 1) for n, m in GROUPS.values())
def one_run(seed):
    rng = random.Random(seed)
    moves = [rng.expovariate(1 / m) if m else math.inf for n, m in GROUPS.values() for _ in range(n)]
    return [sum(t > week for t in moves) for week in range(27)]

if __name__ == "__main__":
    if sys.argv[1] == "habits":
        print("clients   one client in 100   in 1,000   in 10,000 has the habit")
        for n in (1, 10, 100, 1000, CLIENTS):
            print(f"{n:7,}" + "".join(f"{100 * someone(n, k):{w}.1f} %" for k, w in ((100, 18), (1000, 9), (10000, 10))))
        print("expected among 12,000:", ", ".join(f"{CLIENTS / k:g}" for k in (100, 1000, 10000)))
    else:
        run = one_run(37)
        if sys.argv[1] == "csv": print("\n".join(f"{w},{n},{left(w):.1f}" for w, n in enumerate(run))); sys.exit()
        print("week   simulated   by formula")
        for w in (0, 4, 8, 13, 26): print(f"{w:4} {run[w]:11,} {left(w):12,.0f}")
        for w in range(27): assert abs(run[w] - left(w)) < 80
