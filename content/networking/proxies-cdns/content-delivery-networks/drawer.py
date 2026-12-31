# How large does the drawer have to be? A simulation with files of very different popularity and size.
# Run: python3 drawer.py            (about 10 seconds)
# Left out: dates (nothing expires), new files, day and night, neighbors that ask for the same things.
import random
from collections import OrderedDict

FILES, WARM, COUNTED, SLOPE = 400_000, 400_000, 400_000, 0.9
rng = random.Random(66)
size = [int(min(50e6, rng.lognormvariate(10.6, 1.7))) + 200 for _ in range(FILES)]        # bytes
total = 0.0
heights = []
for rank in range(1, FILES + 1):
    total += rank ** -SLOPE                                # the file of rank 10 is asked for 10^0.9 = 8 times less often than the first
    heights.append(total)
trace = rng.choices(range(FILES), cum_weights=heights, k=WARM + COUNTED)
ALL = sum(size)


def play(room, second_time=False, largest=None):
    """Share of requests and of bytes from the drawer, and bytes written into it per byte served."""
    drawer, seen, used = OrderedDict(), set(), 0
    hits = hit_bytes = served = written = 0
    for i, f in enumerate(trace):
        s, counted = size[f], i >= WARM
        served += s * counted
        if f in drawer:
            drawer.move_to_end(f)
            hits, hit_bytes = hits + counted, hit_bytes + s * counted
            continue
        if (second_time and f not in seen) or s > room or (largest and s > largest):
            seen.add(f)
            continue
        drawer[f] = True
        used += s
        written += s * counted
        while used > room:
            used -= size[drawer.popitem(last=False)[0]]
    return hits / COUNTED * 100, hit_bytes / served * 100, written / served * 100


SIZES = (0.1, 0.3, 1, 3, 10, 30)                            # drawer in % of all bytes that exist

if __name__ == "__main__":
    asked = {}
    for f in trace:
        asked[f] = asked.get(f, 0) + 1
    print(f"{FILES:,} files, {ALL / 1e9:.0f} GB, middle one {sorted(size)[FILES // 2] / 1e3:.0f} KB, mean {ALL / FILES / 1e3:.0f} KB")
    print(f"{len(trace):,} requests for {len(asked):,} files, {100 * sum(n == 1 for n in asked.values()) / len(asked):.0f} % of them asked for once")
    print("                  keep everything           only the second time")
    print("drawer      requests   bytes  written    requests   bytes  written")
    for share in SIZES:
        a, b = play(ALL * share / 100), play(ALL * share / 100, second_time=True)
        print(f"{share:5} %     " + "     ".join("{:6.1f}  {:6.1f}  {:6.1f} ".format(*x) for x in (a, b)))
    print("drawer 1 %, nothing above 1 MB:  requests {:.1f}  bytes {:.1f}  written {:.1f}".format(*play(ALL / 100, largest=1_000_000)))
