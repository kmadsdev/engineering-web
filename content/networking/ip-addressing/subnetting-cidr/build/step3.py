# Step 3: one sign for two. Merge prefixes, and write any range as prefixes.
# Run: python3 step3.py 10.20.6.128/26 10.20.6.192/26     or: python3 step3.py test
import ipaddress
import random
import sys
from step1 import mask, prefix
from step2 import last, show, size


def merge(nets):
    """The shortest list that covers exactly the same addresses."""
    out = []
    for net in sorted(set(nets)):
        if out and net[0] <= last(out[-1]):
            continue                                 # lies inside the one before
        out.append(net)
        while len(out) > 1 and out[-1][1] == out[-2][1] and out[-2][0] ^ out[-1][0] == size(out[-1][1]):
            out.pop()                                # two halves of one cut
            out[-1] = (out[-1][0], out[-1][1] - 1)
    return out


def around(nets):
    """The smallest single block that holds all of them."""
    low, high = min(n[0] for n in nets), max(map(last, nets))
    length = next(k for k in range(32, -1, -1) if low & mask(k) == high & mask(k))
    return low & mask(length), length


def pieces(first, end):
    """The range from first to end, both included, as few prefixes as possible."""
    out = []
    while first <= end:
        length = next(k for k in range(33) if first & ~mask(k) == 0 and first + size(k) - 1 <= end)
        out.append((first, length))
        first += size(length)
    return out


def test(rounds=3000):
    rng = random.Random(4)
    std = lambda n: ipaddress.ip_network((n[0], n[1]))
    for _ in range(rounds):
        nets = [(rng.randrange(64) << 4 & mask(k), k) for k in (rng.randint(24, 28) for _ in range(rng.randint(1, 9)))]
        assert [std(n) for n in merge(nets)] == list(ipaddress.collapse_addresses(map(std, nets)))
        low, high = sorted(rng.randrange(1 << 32) for _ in "ab")
        assert [std(n) for n in pieces(low, high)] == list(ipaddress.summarize_address_range(
            ipaddress.ip_address(low), ipaddress.ip_address(high)))
    print(f"{rounds:,} random lists and {rounds:,} random ranges: the same as Python's ipaddress")


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        test()
    elif len(sys.argv) < 2:
        sys.exit("give me at least one prefix")
    else:
        nets = [prefix(a) for a in sys.argv[1:]]
        one = around(nets)
        given = sum(size(n[1]) for n in merge(nets))
        print("merged           ", ", ".join(map(show, merge(nets))))
        print("one block for all", show(one), f"with {size(one[1]) - given:,} addresses that weren't in the list")
