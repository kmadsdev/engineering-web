# Step 1: ours or the gate? One AND and one comparison.
# Run: python3 step1.py 10.20.6.192/26 10.20.6.200 10.20.7.200
import sys

FULL = 0xFFFFFFFF                                    # 32 ones


def number(text):
    """'10.20.6.200' -> 169084616. Four numbers from 0 to 255, or a ValueError."""
    parts = text.split(".")
    if len(parts) != 4 or not all(p in map(str, range(256)) for p in parts):
        raise ValueError(f"not an address: {text!r}")
    a, b, c, d = map(int, parts)
    return a << 24 | b << 16 | c << 8 | d


def text(n):
    return ".".join(str(n >> s & 255) for s in (24, 16, 8, 0))


def bits(n):
    return " ".join(f"{n >> s & 255:08b}" for s in (24, 16, 8, 0))


def mask(length):
    return FULL << (32 - length) & FULL              # length ones, then zeros


def prefix(words):
    """'10.20.6.192/26' -> (169084608, 26)"""
    address, slash, length = words.partition("/")
    if length not in map(str, range(33)):
        raise ValueError(f"a prefix ends in /0 to /32: {words!r}")
    base, length = number(address), int(length)
    if base & ~mask(length):
        raise ValueError(f"{words} isn't the start of a block, {text(base & mask(length))}/{length} is")
    return base, length


def contains(net, address):
    base, length = net
    return address & mask(length) == base


if __name__ == "__main__":
    net = prefix(sys.argv[1])
    print("mask    ", bits(mask(net[1])), "", text(mask(net[1])))
    print("network ", bits(net[0]), "", text(net[0]))
    for a in map(number, sys.argv[2:]):
        print("\naddress ", bits(a), "", text(a))
        print("AND mask", bits(a & mask(net[1])), "", text(a & mask(net[1])), "-> ours" if contains(net, a) else "-> to the gate")
