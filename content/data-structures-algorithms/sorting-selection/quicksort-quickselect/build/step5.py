# Only one place is asked for: go on in one side only. python3 step5.py
import random
from step3 import split3, Counted
from step1 import heights


def select(a, k, tell=None):
    """Afterwards a[k] holds what a sorted list would have there. Nothing before it is larger."""
    if not 0 <= k < len(a):
        raise IndexError(f"place {k} of a list with {len(a)}")
    lo, hi = 0, len(a) - 1
    while lo < hi:
        pivot = a[random.randint(lo, hi)]
        l, r = split3(a, lo, hi, pivot)
        if tell:
            tell(pivot, l, r, a)
        if k < l:
            hi = l - 1
        elif k > r:
            lo = r + 1
        else:
            break
    return a[k]


if __name__ == "__main__":
    random.seed(4)
    a = heights[:]
    print("fourth of eight:", select(a, 3, lambda p, l, r, a: print(p, "at", l, a)))
    team = [Counted(v) for v in random.sample(range(1, 401), 400)]
    Counted.looks = 0
    select(team, 390)
    print("ten tallest of 400:", sorted(c.value for c in team[390:]))
    print(Counted.looks, "comparisons")
