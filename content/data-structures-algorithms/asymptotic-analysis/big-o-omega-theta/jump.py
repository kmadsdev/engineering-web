"""Why comparing every pair costs more per comparison in a longer list: two suspects, each tried alone. Run: python3 jump.py"""
import random, sys, time


def every_pair(names, first):              # the names start at index `first`, before them lies padding that is never read
    for i in range(first, len(names)):
        for j in range(i + 1, len(names)):
            if names[i] == names[j]:
                return True
    return False


def count(first):                          # the counting alone
    for j in range(first, first + 1000):
        pass


def guests(n, gap=0):                      # gap: unused texts between two names, so that they lie farther apart
    names, unused = [], []
    for number in random.Random(41).sample(range(16 ** 10), n):
        names.append(f"{number:010x}")
        unused += [f"{number + k:010x}" for k in range(gap)]
    return names, unused


TRIES = [(f"{n:,} names", n, 0, 0) for n in (500, 1000, 2000, 4000)]
TRIES += [("1,000 names, 4 times as far apart", 1000, 0, 3), ("1,000 names, indices from 2,000 on", 1000, 2000, 0)]
ready = [([None] * first + guests(n, gap)[0], first) for _, n, first, gap in TRIES]
best = [9e9] * len(TRIES)
for _ in range(7):                         # all tries take turns in each round
    for t, (names, first) in enumerate(ready):
        repeat = max(1, (4000 // (len(names) - first)) ** 2 // 4)
        start = time.perf_counter()
        for _ in range(repeat):
            assert not every_pair(names, first)
        best[t] = min(best[t], (time.perf_counter() - start) / repeat)
loop = [9e9] * 2
for _ in range(7):
    for t, first in enumerate((0, 2000)):
        start = time.perf_counter()
        for _ in range(1000):
            count(first)
        loop[t] = min(loop[t], (time.perf_counter() - start) / 1e6)
print(f"Python {sys.version.split()[0]}, best of 7, ns per comparison")
for (title, n, _, _), spent in zip(TRIES, best):
    print(f"{title:<36} {spent * 1e9 / (n * (n - 1) / 2):>5.1f}")
print(f"{'only counting, j below 1,000':<36} {loop[0] * 1e9:>5.1f}")
print(f"{'only counting, j from 2,000 on':<36} {loop[1] * 1e9:>5.1f}")
