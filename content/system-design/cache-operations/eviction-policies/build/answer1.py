# Exercise 1: a shelf that knows the future. It's the bound for every rule, and nobody can build it.
from step1 import WEEKS, Untouched, life, walks
from step5 import Tray

def best(lives=100):
    count = dict.fromkeys(WEEKS, 0)
    for seed in range(lives):
        reads = list(life(seed))
        coming, soon = [0] * len(reads), {}
        for i in range(len(reads) - 1, -1, -1):      # from the end: when is this book read again?
            coming[i] = soon.get(reads[i][1], 10**9)
            soon[reads[i][1]] = i
        shelf = {}
        for i, (day, book) in enumerate(reads):
            hit = book in shelf
            if not hit and len(shelf) == 20:
                del shelf[max(shelf, key=shelf.get)] # out goes the one that's needed last
            shelf[book] = coming[i]
            if not hit and day is not None:
                for name, days in WEEKS.items():
                    count[name] += (day in days) * 7 / len(days) / lives
    return count

a, b, c = walks(Untouched, 20), walks(Tray, 20), best()
print(f"{'walks of 70 look-ups':24}{'untouched':>12}{'tray':>12}{'the future':>12}")
for week in WEEKS:
    print(f"{week:24}{a[week]:12.1f}{b[week]:12.1f}{c[week]:12.1f}")
    assert c[week] < min(a[week], b[week])
