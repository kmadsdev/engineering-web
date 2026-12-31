# Python itself: "x in list", bisect and a set, by length. python3 pybench.py
import platform, random, sys, time
from bisect import bisect_left
rnd = random.Random(42)

def ns(ask, questions, rounds=7):
    best = 1e18
    for _ in range(rounds):
        t = time.perf_counter_ns()
        for x in questions: ask(x)
        best = min(best, time.perf_counter_ns() - t)
    return best / len(questions)

print(f"Python {platform.python_version()}, ns for one question, fastest of 7 rounds, one half of the values is in the list")
print("     keys   x in list    bisect  x in set")
for n in (4, 8, 16, 32, 64, 128, 1_000, 10_000, 1_000_000):
    a = [2 * i for i in range(n)]
    s = set(a)
    def search(x):
        i = bisect_left(a, x)
        return i < n and a[i] == x
    walk, hashed = (lambda x: x in a), (lambda x: x in s)
    q = [rnd.randrange(2 * n) for _ in range(20_000 if n < 10_000 else 2_000)]
    assert [search(x) for x in q[:200]] == [walk(x) for x in q[:200]] == [hashed(x) for x in q[:200]]
    few = q if n <= 128 else q[:200] if n <= 10_000 else q[:4]
    print(f"{n:9,}  {ns(walk, few):10,.0f}  {ns(search, q):8,.0f}  {ns(hashed, q):8,.0f}")

n = 1_000_000
raw = [rnd.randrange(10**9) for _ in range(n)]
def once(job):
    best = 1e18
    for _ in range(3):
        t = time.perf_counter_ns(); job(); best = min(best, time.perf_counter_ns() - t)
    return best / 1e6
sort, build = once(lambda: sorted(raw)), once(lambda: set(raw))
a = sorted(raw); missing = -1
walk = once(lambda: missing in raw)
print(f"1,000,000 unsorted numbers: sorting {sort:,.0f} ms, building a set {build:,.0f} ms, one whole walk {walk:.1f} ms")
print(f"sorting is paid back after {sort / walk:.0f} whole walks, the set after {build / walk:.0f}")
print(f"memory: list {sys.getsizeof(a) / 1e6:.0f} MB, set {sys.getsizeof(set(a)) / 1e6:.0f} MB, without the numbers themselves")
