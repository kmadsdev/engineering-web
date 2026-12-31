# Five ways to give keys to servers: 100,000 keys, five servers, a sixth joins, then the second of five leaves.
# python3 compare.py
from collections import Counter
import hashlib
import sys
sys.path.insert(0, "build")
from step3 import PointRing

KEYS = 100_000
FIVE = ["agnes", "birch", "cobalt", "dahlia", "ember"]
SIX, REST = FIVE + ["fjord"], [s for s in FIVE if s != "birch"]


def h(text):
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big")


HASH = [h(f"farm:{n}") for n in range(1, KEYS + 1)]


def modulo(servers):
    return [servers[x % len(servers)] for x in HASH]


def ring(servers):
    r = PointRing(servers)
    return [r.owner(f"farm:{n}") for n in range(1, KEYS + 1)]


def jump(key, buckets):                      # Lamping and Veach, 2014
    b, j = -1, 0
    while j < buckets:
        b = j
        key = (key * 2862933555777941757 + 1) % 2 ** 64
        j = int((b + 1) * (2 ** 31 / ((key >> 33) + 1)))
    return b


def jump_all(servers):
    return [servers[jump(x, len(servers))] for x in HASH]


def rendezvous(servers):                     # the highest score wins
    seeds = [(s, h(s)) for s in servers]

    def score(x, seed):
        z = (x ^ seed) * 0xBF58476D1CE4E5B9 % 2 ** 64
        z = (z ^ z >> 27) * 0x94D049BB133111EB % 2 ** 64
        return z ^ z >> 31
    return [max(seeds, key=lambda s: score(x, s[1]))[0] for x in HASH]


def maglev(servers, size=65537):             # Eisenbud and others, 2016: each server fills free places in its own order
    table, state = [None] * size, [[h(s) % size, h(s + "/skip") % (size - 1) + 1] for s in servers]
    filled = 0
    while filled < size:
        for s, st in zip(servers, state):
            while table[st[0]] is not None:
                st[0] = (st[0] + st[1]) % size
            table[st[0]] = s
            filled += 1
            if filled == size:
                break
    return [table[x % size] for x in HASH]


def slot_maps():                             # 16,384 fixed slots: a plan moves only what it must
    five = [FIVE[i % 5] for i in range(16384)]
    six, rest, take = five[:], five[:], 16384 // 6
    count = Counter(five)
    for i, s in enumerate(five):
        if take and count[s] > 16384 // 6:
            six[i], count[s], take = "fjord", count[s] - 1, take - 1
    free = [i for i, s in enumerate(five) if s == "birch"]
    for n, i in enumerate(free):
        rest[i] = REST[n % 4]
    return five, six, rest


def report(name, five, six, rest):
    top = max(Counter(five).values()) / (KEYS / 5)
    joined = sum(a != b for a, b in zip(five, six)) / KEYS
    left = sum(a != b for a, b in zip(five, rest)) / KEYS
    print(f"{name:12} {top:8.2f}x {joined:12.1%} {left:14.1%}")


if __name__ == "__main__":
    print("             fullest   6th joins   birch leaves   (least possible: 16.7 % and what birch had, about 20 %)")
    for name, method in (("modulo", modulo), ("ring, 160", ring), ("jump", jump_all),
                         ("rendezvous", rendezvous), ("maglev", maglev)):
        report(name, method(FIVE), method(SIX), method(REST))
    five, six, rest = slot_maps()
    report("fixed slots", *[[m[x % 16384] for x in HASH] for m in (five, six, rest)])
    swap = ["agnes", "ember", "cobalt", "dahlia"]          # jump: the last server takes the number of the lost one
    a, b = jump_all(FIVE), jump_all(swap)
    print(f"jump, ember gets birch's number: {sum(x != y for x, y in zip(a, b)) / KEYS:.1%} move")
