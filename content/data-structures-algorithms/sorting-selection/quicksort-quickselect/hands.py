# One hand or two, and the ways to get the border wrong. python3 hands.py
import random
import sys
from itertools import product
sys.path.insert(0, __file__.rpartition("hands.py")[0] + "build")
from step2 import split                                                 # noqa: E402


def one_hand(a, lo, hi):
    """The same promise as split(): a[lo] moves to its final place, and that place is returned."""
    pivot, border = a[lo], lo             # a[lo + 1] to a[border] are smaller than the pivot
    for i in range(lo + 1, hi + 1):
        if a[i] < pivot:
            border += 1
            a[border], a[i] = a[i], a[border]
    a[lo], a[border] = a[border], a[lo]
    return border


def border(a, lo, hi, pivot):
    """Hoare's own form: the pivot isn't put in its place. Everything up to j is not larger, everything behind j not smaller."""
    i, j = lo - 1, hi + 1
    while True:
        i += 1
        while a[i] < pivot:
            i += 1
        j -= 1
        while pivot < a[j]:
            j -= 1
        if i >= j:
            return j
        a[i], a[j] = a[j], a[i]


class NeverEnds(Exception):
    pass


def sort(a, lo, hi, pivot_at, left_end):
    if lo < hi:
        j = border(a, lo, hi, a[pivot_at(lo, hi)])
        if j == hi:                       # the left part is the whole part again
            raise NeverEnds
        sort(a, lo, j + left_end, pivot_at, left_end)
        sort(a, j + 1, hi, pivot_at, left_end)


def exchanges(way, a):
    class Row(list):
        writes = 0

        def __setitem__(self, i, x):
            Row.writes += 1
            list.__setitem__(self, i, x)
    row = Row(a)
    way(row, 0, len(a) - 1)
    return Row.writes // 2


if __name__ == "__main__":
    short = [t for n in range(1, 8) for t in product(range(4), repeat=n)]
    for t in short:
        a, b = list(t), list(t)
        m = one_hand(a, 0, len(a) - 1)
        assert a[m] == t[0] and sorted(a) == sorted(t) and all(x < a[m] for x in a[:m]) and all(x >= a[m] for x in a[m:])
    print(f"Hoare's own form, {len(short):,} lists of 1 to 7 values    right  wrong  never ends")
    first, last, mid = (lambda lo, hi: lo), (lambda lo, hi: hi), (lambda lo, hi: (lo + hi) // 2)
    for name, at, end in (("pivot a[lo],  sort lo..j   and j+1..hi", first, 0), ("pivot a[mid], sort lo..j   and j+1..hi", mid, 0),
                          ("pivot a[hi],  sort lo..j   and j+1..hi", last, 0), ("pivot a[lo],  sort lo..j-1 and j+1..hi", first, -1)):
        got = {"right": 0, "wrong": 0, "never": 0}
        for t in short:
            a = list(t)
            try:
                sort(a, 0, len(a) - 1, at, end)
                got["right" if a == sorted(t) else "wrong"] += 1
            except NeverEnds:
                got["never"] += 1
        print(f"{name:52} {got['right']:9,} {got['wrong']:6,} {got['never']:11,}")
    random.seed(36)
    for name, way in (("one hand", one_hand), ("two hands", split)):
        shares = [exchanges(way, [random.random() for _ in range(10_000)]) / 10_000 for _ in range(300)]
        print(f"{name:10} {sum(shares) / 300:.3f} exchanges per value in a split of 10,000 mixed ones, mean of 300")
