"""Counts all orders and all ways to share the breakfast among cooks. Run: python3 kitchen.py"""
import sys
from functools import lru_cache
from itertools import combinations, permutations
sys.path.insert(0, "build")
from step1 import ARROWS, MINUTES, before
from step3 import behind, longest
from step4 import cook

NEEDS = before(MINUTES, ARROWS)
work, span = sum(MINUTES.values()), longest(MINUTES, ARROWS)[0]

def orders():
    return sum(all(row.index(u) < row.index(v) for u, v in ARROWS) for row in permutations(MINUTES))

def results(cooks, one_stove=False):
    """End of breakfast for every choice that busy cooks can make: nobody rests while a step is ready."""
    @lru_cache(None)
    def ends(done, busy, clock):
        running = {s for _, s in busy}
        if len(done) == len(MINUTES):
            return frozenset([clock])
        ready = [s for s in MINUTES if s not in done and s not in running and done.issuperset(NEEDS[s])]
        found = set()
        clash = {"pancakes", "cocoa"} if one_stove else set()
        fits = [p for k in range(cooks - len(busy) + 1) for p in combinations(ready, k) if not clash or not clash <= running | set(p)]
        for pick in fits:
            if any(set(pick) < set(more) for more in fits):          # somebody would rest without a reason
                continue
            now = sorted(list(busy) + [(clock + MINUTES[s], s) for s in pick])
            stop = now[0][0]
            found |= ends(done | {s for t, s in now if t == stop}, tuple(x for x in now if x[0] > stop), stop)
        return frozenset(found)
    return ends(frozenset(), (), 0)

if __name__ == "__main__":
    after = {s: set(behind(s, ARROWS)) for s in MINUTES}
    free = [(a, b) for a, b in combinations(MINUTES, 2) if b not in after[a] and a not in after[b]]
    widest = max((c for k in range(1, 9) for c in combinations(MINUTES, k) if all(p in free for p in combinations(c, 2))), key=len)
    print(f"{orders()} good orders of {40320:,}")
    print(f"{len(free)} of 28 pairs may swap or run together, at most {len(widest)} at once: {', '.join(widest)}")
    print("cooks  at least  best  longest chain first  worst  at most")
    for p in range(1, 7):
        ends = results(p)
        low, high = max(work / p, span), (work - span) / p + span
        assert low <= min(ends) and max(ends) <= high
        print(f"{p:5}  {low:8.1f}  {min(ends):4}  {cook(MINUTES, ARROWS, p)[0]:19}  {max(ends):5}  {high:7.1f}")
    assert cook(dict(zip("abcde", (3, 3, 2, 2, 2))), [], 2)[0] == 7           # the best plan needs 6
    assert cook(dict(zip("abc", (1, 1, 2))), [], 2, by_list=True)[0] == 3     # the best plan needs 2
    print(f"one stove for pancakes and cocoa, 3 cooks: {min(results(3, True))} minutes at best")
