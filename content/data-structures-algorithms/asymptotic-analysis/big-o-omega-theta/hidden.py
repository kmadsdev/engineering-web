"""One line of Python that hides a loop. Each job does n times the same line. Run: python3 hidden.py"""
import sys, time
from collections import deque
PART = "Mei Aydin, 7 Harbor Street, table 12, no fish, comes with Karim;"


def in_list(n):
    names = list(range(n))
    for k in range(n):
        -1 in names


def in_set(n):
    names = set(range(n))
    for k in range(n):
        -1 in names


def pop_front(n):
    line = list(range(n))
    while line:
        line.pop(0)


def pop_front_deque(n):
    line = deque(range(n))
    while line:
        line.popleft()


def put_before(n):
    text = ""
    for k in range(n):
        text = PART + text


def put_behind(n):
    text = ""
    for k in range(n):
        text += PART


def put_behind_kept(n):
    text = ""
    for k in range(n):
        before = text                 # a second name for the old text
        text += PART


class Same:                           # every value of this kind has the same hash
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 7

    def __eq__(self, other):
        return self.value == other.value


def add_same_hash(n):
    names = set()
    for k in range(n):
        names.add(Same(k))


def join(n):
    "".join([PART for k in range(n)])


JOBS = [("x in list", in_list, 5000), ("x in set", in_set, 100_000), ("set.add(x), equal hashes", add_same_hash, 1000), ("list.pop(0)", pop_front, 50_000), ("deque.popleft()", pop_front_deque, 100_000),
        ("text = part + text", put_before, 10_000), ("text += part", put_behind, 10_000), ("text += part, long text", put_behind, 400_000), ("the same, old text kept", put_behind_kept, 10_000), ('"".join(parts)', join, 10_000)]


def seconds(job, sizes):                 # the sizes take turns
    best = [9e9] * len(sizes)
    for _ in range(3):
        for s, n in enumerate(sizes):
            start = time.perf_counter()
            job(n)
            best[s] = min(best[s], time.perf_counter() - start)
    return best


print(f"Python {sys.version.split()[0]}, best of 3")
print(f"{'line, done n times':<25} {'n':>8} {'ms':>8} {'2n: ms':>8} {'ratio':>6}")
for name, job, n in JOBS:
    one, two = seconds(job, (n, 2 * n))
    print(f"{name:<25} {n:>8,} {one * 1e3:>8.1f} {two * 1e3:>8.1f} {two / one:>6.1f}")
