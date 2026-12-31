"""Time to put N keys into a map when none, half or all of them have the same hash.
Run: python3 speed.py (about 14 seconds), or: python3 speed.py count (counts the comparisons, needs no clock).
Rows take turns, the smallest of each row counts. The Java half is Speed.java."""
import platform
import subprocess
import sys
from pathlib import Path
from time import perf_counter

from java import find_java

COUNTS, SHARES = [1000, 2000, 4000, 8000], [0, 50, 100]


class Key:
    __slots__ = ("n", "h")
    asked = 0

    def __init__(self, n, h):
        self.n, self.h = n, h

    def __hash__(self):
        return self.h

    def __eq__(self, other):
        return self.n == other.n


class Counted(Key):
    __slots__ = ()
    __hash__ = Key.__hash__

    def __eq__(self, other):
        Key.asked += 1
        return self.n == other.n


def fill(kind, share, count):
    keys = [kind(i, 42 if i % 100 < share else (i + 1) * 0x9E3779B1 % 2**32) for i in range(count)]
    start = perf_counter()
    table = {}
    for key in keys:
        table[key] = key.n
    spent = (perf_counter() - start) * 1000
    assert len(table) == count
    return spent


def show(name, best):
    slower[name] = best[100, COUNTS[-1]] / best[0, COUNTS[-1]], best[50, COUNTS[-1]] / best[100, COUNTS[-1]]
    for share in SHARES:
        print(f"{name:<24}{share:>4} %" + "".join(f"{best[share, c]:>11.2f}" for c in COUNTS))


if sys.argv[1:] == ["count"]:
    print("same hash        keys   comparisons   by hand")
    for share in SHARES:
        for count in (4000, 8000):
            Key.asked = 0
            fill(Counted, share, count)
            alike = count * share // 100
            print(f"{share:>7} %     {count:>7}{Key.asked:>14,}   {alike * (alike - 1) // 2:>10,}")
    sys.exit()

best, slower = {}, {}
for turn in range(2):
    for share in SHARES:
        for count in COUNTS:
            spent = min(fill(Key, share, count) for _ in range(1 if share else 5))
            best[share, count] = min(spent, best.get((share, count), 1e9))
print(f"{'ms to put N keys':<24}{'same':>6}" + "".join(f"{c:>11,}" for c in COUNTS))
show(f"Python {platform.python_version()}", best)
if find_java():
    lines = subprocess.run([find_java(), "Speed.java"], cwd=Path(__file__).resolve().parent,
                           capture_output=True, text=True, check=True, timeout=50).stdout.split("\n")
    rows = [line.split() for line in lines if line]
    java = subprocess.run([find_java(), "-version"], capture_output=True, text=True, timeout=20).stderr.split('"')[1].split(".")[0]
    for kind, name in (("plain", f"Java {java}, no order"), ("ordered", f"Java {java}, keys in order")):
        show(name, {(int(s), int(c)): float(t) for k, s, c, t in rows if k == kind})
for name, (times, half) in slower.items():
    print(f"{COUNTS[-1]:,} keys, {name}: all alike take {times:,.0f} times as long as none, half alike {half:.0%} of all alike")
