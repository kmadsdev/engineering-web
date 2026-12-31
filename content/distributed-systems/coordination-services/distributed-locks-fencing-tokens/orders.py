# Every order in which the steps of A and B can fall, once each. In how many is a confirmed line missing afterwards?
# A has the lock first. B gets it when A's time is over ("lock"), and A knows nothing about that.
# Run: python3 orders.py
from itertools import combinations
from math import comb

RULES = {
    "no check at all":                      (["read", "write"], ["lock", "read", "write"]),
    "A asks the service, then writes":      (["read", "ask", "write"], ["lock", "read", "write"]),
    "number, compared at the write":        (["read", "write 33"], ["lock", "read", "write 34"]),
    "number, shown before the read":        (["show 33", "read", "write 33"], ["lock", "show 34", "read", "write 34"]),
    "version, compared at the write":       (["read", "write v"], ["lock", "read", "write v"]),
}


def lost(order):
    """Plays one order. True if somebody was told 'stored' and the line isn't in the file."""
    file, version, highest, owner, seen, told, out = [], 0, 32, "A", {}, [], set()
    for who, step in order:
        verb, _, arg = step.partition(" ")
        if who in out:
            continue                                # was refused, and stops
        if verb == "lock":
            owner = "B"
        elif verb == "ask" and owner != who:
            out.add(who)
        elif verb == "read":
            seen[who] = file, version
        elif verb == "show" or arg.isdigit():
            if int(arg) < highest:
                out.add(who)
                continue
            highest = int(arg)
        if verb == "write":
            if arg == "v" and seen[who][1] != version:
                out.add(who)
                continue
            file, version = seen[who][0] + [who], version + 1
            told.append(who)
    return any(who not in file for who in told)


def count(rule):
    a, b = RULES[rule]
    bad = total = 0
    for places in combinations(range(len(a) + len(b)), len(a)):
        steps_a, steps_b = iter(a), iter(b)
        order = [("A", next(steps_a)) if n in places else ("B", next(steps_b)) for n in range(len(a) + len(b))]
        total += 1
        bad += lost(order)
    assert total == comb(len(a) + len(b), len(a))
    return bad, total


if __name__ == "__main__":
    for rule in RULES:
        bad, total = count(rule)
        print(f"{rule:<36} {bad:2} of {total:2} orders lose a line = {100 * bad / total:3.0f} %")
    assert count("number, shown before the read")[0] == count("version, compared at the write")[0] == 0
