# The tables of Level 2 and 3. Run: python3 tables.py sizes, or odds, nodes, order, holes, wrong
import os
import random
import sys
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import contains, mask, number, prefix
from step2 import size


def sizes():
    for k in (8, 12, 16, 20, 22, 24, 26, 28, 30, 31, 32):
        inside = 1 << (k - 16) if k >= 16 else 0
        print(f"/{k:<2} {size(k):>12,} addresses   {f'{inside:,}' if inside else '-':>6} in a /16")


def odds():
    """Companies that each draw one /16 of the 256 in 10.0.0.0/8 by chance."""
    free = 1.0
    for n in range(1, 41):
        free *= (256 - n + 1) / 256
        if n in (2, 10, 19, 20, 40):
            print(f"{n:2} companies: {1 - free:6.1%} that two have the same")


def block_for(pods):
    """GKE: the smallest block with at least twice as many addresses as pods."""
    return next(k for k in range(32, 0, -1) if size(k) >= 2 * pods)


def nodes():
    for pods in (8, 16, 32, 64, 65, 110, 128, 129, 256):
        k = block_for(pods)
        print(f"{pods:3} pods per node: /{k} = {size(k):3} addresses each, {size(16) // size(k):5,} nodes in a /16, {size(16) // size(k) * pods:6,} pods")


def place(sizes, look_back, room=1024):
    """Each size goes to a border of its own size. Does everything fit?"""
    free, behind = [True] * (room // 16), 0
    for n in (s // 16 for s in sizes):
        start = 0 if look_back else (behind + n - 1) // n * n
        spot = next((i for i in range(start, len(free), n) if all(free[i:i + n])), None)
        if spot is None:
            return False
        free[spot:spot + n] = [False] * n
        behind = spot + n
    return True


def order(rounds=5000):
    """Random lists of blocks that fill 1,024 addresses exactly."""
    rng, end_to_end, first_hole = random.Random(1), 0, 0
    for _ in range(rounds):
        sizes = [1024]
        for _ in range(rng.randint(3, 12)):
            big = rng.choice([i for i, s in enumerate(sizes) if s > 16])
            sizes[big:big + 1] = [sizes[big] // 2] * 2
        assert place(sorted(sizes, reverse=True), look_back=False)
        rng.shuffle(sizes)
        end_to_end += place(sizes, look_back=False)
        first_hole += place(sizes, look_back=True)
    assert first_hole == rounds
    print(f"{rounds:,} plans that need all 1,024 addresses. How many fit?")
    print("largest first, end to end          100%")
    print(f"any order, end to end              {end_to_end / rounds:4.0%}")
    print(f"any order, first hole that fits    {first_hole / rounds:4.0%}")


def holes():
    """The beach as 16 pieces of 64. Eight are given back: every one of the 12,870 ways."""
    ways, found = list(combinations(range(16), 8)), {}
    for want in (1, 2, 4, 8):
        found[want] = sum(any(all(i + k in w for k in range(want)) for i in range(0, 16, want)) for w in map(set, ways))
        print(f"room for one block of {want * 64:3}: {found[want]:6,} of {len(ways):,} = {found[want] / len(ways):8.3%}")
    assert found[8] == 2


def wrong():
    """Two machines of the room 10.20.6.192/26. What if somebody types another length?"""
    gate, truth = number("10.20.6.193"), prefix("10.20.6.192/26")
    places = ["10.20.6.210", "10.20.6.240", "10.20.6.140", "10.20.7.200", "198.51.100.80"]
    print("machine       typed  " + "".join(f"{p:15}" for p in places))
    for own, k in [("10.20.6.200", 26), ("10.20.6.200", 24), ("10.20.6.200", 16), ("10.20.6.200", 27), ("10.20.6.230", 27)]:
        net, cells = (number(own) & mask(k), k), []
        for there in map(number, places):
            if contains(net, there):
                cells.append("direct" if contains(truth, there) else "LOST: direct")
            else:
                cells.append("gate" if contains(net, gate) else "LOST: no gate")
        print(f"{own}   /{k}    " + "".join(f"{c:15}" for c in cells))


if __name__ == "__main__":
    assert block_for(110) == 24 and size(16) // size(24) == 256
    {"sizes": sizes, "odds": odds, "nodes": nodes, "order": order, "holes": holes, "wrong": wrong}[sys.argv[1]]()
