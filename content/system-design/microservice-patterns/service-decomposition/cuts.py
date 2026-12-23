# The best and the worst way to cut Saleor's ten modules into k services, out of all 115,975 ways. Run: python3 cuts.py
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step3 import SHOP, pairs, quiet, saleor
from step4 import crossing, join

kept = quiet(saleor())
weight = Counter(sum(1 << SHOP.index(m) for m in c) for c in kept)       # the same set of modules counts together
weight = [(bits, n) for bits, n in weight.items() if bits & (bits - 1)]  # changes inside one module never cross

def partitions(i=0, blocks=()):
    if i == len(SHOP):
        yield blocks
        return
    for j in range(len(blocks)):
        yield from partitions(i + 1, blocks[:j] + (blocks[j] | 1 << i,) + blocks[j + 1:])
    yield from partitions(i + 1, blocks + (1 << i,))

best, worst, ways = {}, {}, Counter()
for blocks in partitions():
    inside = sum(n for bits, n in weight if any(bits & b == bits for b in blocks))
    k = len(blocks)
    ways[k] += 1
    if inside > best.get(k, (-1,))[0]:
        best[k] = (inside, blocks)
    if inside < worst.get(k, (10**9,))[0]:
        worst[k] = (inside, blocks)
crossers = sum(n for _, n in weight)
greedy = {len(s): crossing(kept, s) for s in join(kept, SHOP)}
assert sum(ways.values()) == 115_975 and best[10][0] == 0
print(f"{len(kept)} changes, {crossers} touch more than one module, {sum(ways.values()):,} ways to cut")
print("services     ways   best  worst  step4.py")
for k in range(2, 11):
    print(f"{k:8} {ways[k]:8,} {(crossers - best[k][0]) / len(kept):6.1%} {(crossers - worst[k][0]) / len(kept):6.1%} {greedy[k] / len(kept):7.1%}")
even = min((crossers - sum(n for bits, n in weight if any(bits & b == bits for b in bl)), bl)
           for bl in partitions() if len(bl) == 2 and min(bin(b).count("1") for b in bl) >= 3)
names = lambda b: " + ".join(m for i, m in enumerate(SHOP) if b >> i & 1)
print(f"\nTwo services with at least 3 modules each: {even[0]} cross = {even[0] / len(kept):.1%}\n  {' | '.join(map(names, even[1]))}")
alone, _ = pairs(kept)
print("\nmodule     changes  alone")
for m in sorted(SHOP, key=lambda m: -sum(c == {m} for c in kept) / alone[m]):
    n = sum(c == {m} for c in kept)
    print(f"{m:10} {alone[m]:7}  {n / alone[m]:4.0%}")
