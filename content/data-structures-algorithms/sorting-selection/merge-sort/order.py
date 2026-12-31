"""Which neighbors to merge next. Cost = photos carried.
Run: python3 order.py   or   python3 order.py stack (the broken rule of 2002)"""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step4 import level

def by_rounds(runs):
    cost, runs = 0, list(runs)
    while len(runs) > 1:
        joined = [runs[k] + runs[k + 1] for k in range(0, len(runs) - 1, 2)]
        cost += sum(joined)
        runs = joined + runs[len(joined) * 2:]
    return cost

def timsort(runs, repaired=True, show=None):
    """The rule until Python 3.10. In the first version the second test was missing."""
    cost, p = 0, []
    def merge(k):
        p[k:k + 2] = [p[k] + p[k + 1]]
        return p[k]
    for run in runs:
        p.append(run)
        while len(p) > 1:
            n = len(p) - 2
            if (n > 0 and p[n - 1] <= p[n] + p[n + 1]) or (repaired and n > 1 and p[n - 2] <= p[n - 1] + p[n]):
                cost += merge(n - 1 if p[n - 1] < p[n + 1] else n)
            elif p[n] <= p[n + 1]:
                cost += merge(n)
            else:
                break
        if show:
            show(run, p)
    while len(p) > 1:
        n = len(p) - 2
        cost += merge(n - 1 if n > 0 and p[n - 1] < p[n + 1] else n)
    return cost

def broken_places(p):
    return [f"{p[k]} <= {p[k + 1]} + {p[k + 2]}" for k in range(len(p) - 2) if p[k] <= p[k + 1] + p[k + 2]]

def story(runs, repaired):
    """Prints the stack after each run, and where it breaks its promise."""
    def tell(run, p):
        print(f"  found {run:3}   stack {str(p):32} {', '.join(broken_places(p))}".rstrip())
    timsort(runs, repaired, tell)

def powersort(runs):
    total, cost, start, piles, seams = sum(runs), 0, 0, [], []
    for k, run in enumerate(runs):
        if k:
            new = level(start - runs[k - 1], runs[k - 1], run, total)
            while seams and seams[-1] > new:
                seams.pop()
                piles[-2:] = [piles[-2] + piles[-1]]
                cost += piles[-1]
            seams.append(new)
        piles.append(run)
        start += run
    while len(piles) > 1:
        k = len(piles) - 2
        if k > 0 and piles[k - 1] < piles[k + 1]:
            k -= 1
        piles[k:k + 2] = [piles[k] + piles[k + 1]]
        cost += piles[k]
    return cost

def best(runs):
    """Every order of merging neighbors, by trying each last seam."""
    at = [0]
    for run in runs:
        at.append(at[-1] + run)
    cost = {(i, i + 1): 0 for i in range(len(runs))}
    for width in range(2, len(runs) + 1):
        for i in range(len(runs) - width + 1):
            j = i + width
            cost[i, j] = at[j] - at[i] + min(cost[i, m] + cost[m, j] for m in range(i + 1, j))
    return cost[0, len(runs)]

if __name__ == "__main__" and sys.argv[1:] == ["stack"]:
    print("first version, a test is missing")
    story([120, 80, 25, 20, 30], False)
    print("with the test")
    story([120, 80, 25, 20, 30], True)
    print("first version, the runs of the paper of 2018: two breaks in a row")
    story([109, 83, 25, 16, 8, 7, 26, 2, 27], False)
elif __name__ == "__main__":
    assert by_rounds([5, 3, 3, 14, 2, 2]) == 29 + 25 + 29 and powersort([5, 3, 3, 14, 2, 2]) == 8 + 11 + 4 + 18 + 29
    assert powersort([196, 49, 57, 59]) == 106 + 165 + 361       # 49 + 57 first, as in Python
    dice = random.Random(35)
    lists = {"25 films of 32": [32] * 25, "40 imports of 25,000": [25_000] * 40,
             "900,000 old, 10 x 10,000": [900_000] + [10_000] * 10,
             "10 x 10,000, 900,000 old": [10_000] * 10 + [900_000],
             "2 long, 1 short, repeated": [40_000, 40_000, 2_000] * 12}
    print("photos carried, per photo    in rounds   Python 3.10   since 3.11   best possible")
    for name, runs in lists.items():
        print(f"{name:28}", "".join(f"{way(runs) / sum(runs):12.2f}" for way in (by_rounds, timsort, powersort, best)))
    worse, loses, ratio = 0, 0, []
    for _ in range(300):
        runs = [int(2 ** dice.uniform(5, 14)) for _ in range(40)]
        a, b, c = timsort(runs), powersort(runs), best(runs)
        worse, loses = max(worse, b / c), loses + (a < b)
        ratio.append(a / b)
    ratio.sort()
    print(f"300 lists of 40 random runs: the old rule carries {100 * ratio[150] - 100:.0f} % more in the middle case,")
    print(f"it's better {loses} times, and the new one is never more than {100 * worse - 100:.1f} % above the best")
