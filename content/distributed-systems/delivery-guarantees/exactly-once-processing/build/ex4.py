# Exercise 4: the chip overtakes. Nobody waits, but the coins that it has passed go into the envelope.
from step1 import coins

def run(when_chip_a_comes):
    """Line A's chip is at the adder, line B still has coins on the way: b_way. Returns the sum after a crash and a restore."""
    a, b = coins[:60], coins[5000:5060]
    place = {"A": 40, "B": 40}                       # noted by the readers when the bell rang
    total = sum(a[:40]) + sum(b[:30])                # ten coins of B are still on the way
    b_way = b[30:40]
    if when_chip_a_comes == "wait":                  # aligned: first count what's left of B, then write
        total += sum(b_way)
        envelope = {"place": place, "total": total, "way": []}
    elif when_chip_a_comes == "overtake":            # unaligned: write now, with the coins on the way
        envelope = {"place": place, "total": total, "way": list(b_way)}
    else:                                            # write now, and forget the ten
        envelope = {"place": place, "total": total, "way": []}
    total = envelope["total"] + sum(envelope["way"])                                   # the crash, and the way back
    total += sum(a[envelope["place"]["A"]:]) + sum(b[envelope["place"]["B"]:])
    return total - sum(a) - sum(b), len(envelope["way"])

for way in ("wait", "forget", "overtake"):
    off, extra = run(way)
    print(f"{way:9} sum off by {off / 100:+.2f}, coins in the envelope: {extra}")
