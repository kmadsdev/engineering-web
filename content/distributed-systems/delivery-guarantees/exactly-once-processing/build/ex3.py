# Exercise 3: results in files. Whoever repeats a row writes the same file again. Or doesn't.
import os, tempfile
from step1 import coins

def write_row(folder, start, size, name):
    path = os.path.join(folder, name(start, size))
    with open(path + ".part", "w") as f:             # half a file never gets the final name
        f.write(str(sum(coins[start:start + size])))
    os.replace(path + ".part", path)

def run(name, size_after):
    with tempfile.TemporaryDirectory() as folder:
        write_row(folder, 0, 100, name)
        write_row(folder, 100, 100, name)            # and now a crash: the note still says place 100
        for start in range(100, 1000, size_after):
            write_row(folder, start, size_after, name)
        total = sum(int(open(os.path.join(folder, f)).read()) for f in os.listdir(folder))
        return total - sum(coins[:1000])

ticks = iter(range(10**6))
by_clock = lambda start, size: f"row-{next(ticks):06}"            # a new name each time, as from a clock
by_place = lambda start, size: f"row-{start:06}"
by_range = lambda start, size: f"row-{start:06}-{start + size:06}"
for title, name, size in (("name from the clock", by_clock, 100), ("name from the place", by_place, 100),
                          ("the same, rows of 300", by_place, 300), ("from and to, rows of 300", by_range, 300)):
    print(f"{title:25} sum off by {run(name, size) / 100:+.2f}")
