# What the hit rate loses when a cache is split into parts, or when reads aren't written down. Run: python3 parts.py
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leak import popular

PLACES = 1000


def part_of(key, parts):
    """The upper bits of a mixed number choose the part, so that similar keys don't stick together."""
    return (key * 0x9E3779B97F4A7C15 & 0xFFFFFFFFFFFFFFFF) * parts >> 64


def hit_rate(reads, parts=1, written_down=1, warm=50_000):
    """written_down=10: only every tenth hit moves its entry to the front."""
    lines = [collections.OrderedDict() for _ in range(parts)]
    sizes = [PLACES // parts + (n < PLACES % parts) for n in range(parts)]
    hits = tick = 0
    for number, key in enumerate(reads):
        n = part_of(key, parts)
        line = lines[n]
        if key in line:
            hits += number >= warm
            tick += 1
            if tick % written_down == 0:
                line.move_to_end(key)
        else:
            line[key] = True
            if len(line) > sizes[n]:
                line.popitem(last=False)
    return hits / (len(reads) - warm) * 100


if __name__ == "__main__":
    reads = popular(20_000, 400_000)
    print("parts   places in each   hits %")
    for parts in (1, 4, 16, 64, 250, 1000):
        print(f"{parts:5}   {PLACES // parts:14}   {hit_rate(reads, parts):6.1f}")
    print("\nhits written down   hits %")
    for share in (1, 2, 10, 100, 10**9):
        print(f"{'none' if share == 10**9 else '1 in ' + str(share):>17}   {hit_rate(reads, 1, share):6.1f}")
    sixteens = collections.Counter(key * 16 % 16 for key in range(1000))
    mixed = collections.Counter(part_of(key * 16, 16) for key in range(1000))
    print(f"\n1,000 keys 0, 16, 32 ... in 16 parts: with key % 16 the fullest part gets {max(sixteens.values()):,}, mixed {max(mixed.values())}")
