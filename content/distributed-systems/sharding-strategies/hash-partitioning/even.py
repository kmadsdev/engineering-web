# How even is a hash? 100 million numbered carts on 16,384 slots, and a few heavy keys on 6 nodes. Run: python3 even.py
import random, sys
from math import sqrt
sys.path.insert(0, "build")
sys.dont_write_bytecode = True
from step1 import crc16

def numbered_carts():                       # how many of cart:00000000 to cart:99999999 lie in each slot, exact
    counts = {crc16(b"cart:" + b"\0" * 8): 1}
    for place in range(8):                  # this CRC is linear: each digit is one XOR, so count place by place
        flips = [crc16(b"%d" % d + b"\0" * place) for d in range(10)]
        after = dict.fromkeys(range(65536), 0)
        for crc, n in counts.items():
            for flip in flips:
                after[crc ^ flip] += n
        counts = {c: n for c, n in after.items() if n}
    slots = [0] * 16384
    for crc, n in counts.items():
        slots[crc % 16384] += n
    return slots

def throw(keys, nodes, rng):                # each key falls on a random node. From 1,000 keys on with the normal curve
    if keys < 1000:
        fell = [rng.randrange(nodes) for _ in range(keys)]
        return [fell.count(n) for n in range(nodes)]
    z = [rng.gauss(0, 1) for _ in range(nodes)]
    middle = sum(z) / nodes
    return [keys / nodes + sqrt(keys / nodes) * (x - middle) for x in z]

HEAVY = 20, 100, 1_000, 10_000, 100_000, 1_000_000
def heavy_keys(rounds=20_000):              # {keys: (fullest node over the average, share of throws with an empty node)}
    rng, result = random.Random(58), {}
    for k in HEAVY:
        all_ = [throw(k, 6, rng) for _ in range(rounds)]
        result[k] = sum(map(max, all_)) / rounds / (k / 6), sum(min(n) < 0.5 for n in all_) / rounds
    return result

if __name__ == "__main__":
    carts, dice = numbered_carts(), throw(10**8, 16384, random.Random(58))
    assert sum(carts) == 10**8
    print("100 million keys on 16,384 slots")
    for name, c in ("numbered carts", carts), ("thrown with dice", dice):
        mean = sum(c) / len(c)
        sd = sqrt(sum((x - mean) ** 2 for x in c) / len(c))
        print(f"  {name:17} average {mean:.0f}  standard deviation {sd:4.0f}  emptiest {min(c):.0f}  fullest {max(c):.0f}")
    edge = [round(i * 16384 / 6) for i in range(7)]
    nodes = [sum(carts[a:b]) for a, b in zip(edge, edge[1:])]
    print(f"  numbered carts on 6 nodes: the fullest is {max(nodes) / (10**8 / 6) - 1:.2%} above average")
    print("heavy keys on 6 nodes, 20,000 throws each")
    print("     keys  average   fullest node  above average  by the rule  a node with none")
    for k, (full, none) in heavy_keys().items():
        print(f"{k:9,} {k / 6:8.1f} {full * k / 6:14.1f} {full - 1:14.1%} {1.267 * sqrt(6 / k):12.1%} {none:17.1%}")
