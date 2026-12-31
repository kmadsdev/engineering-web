"""Can everybody sleep at once? Walks through all states of a bounded queue with one or two conditions.
Run: python3 states.py"""

def hangs(slots, producers, consumers, conditions=1, everyone=False):
    start = (0, producers, consumers)                      # items, awake producers, awake consumers
    seen, todo = {start}, [start]
    while todo:
        items, p, c = todo.pop()
        if p == c == 0: return True                        # nobody is left to wake anybody
        following = []
        for kind, awake in (("p", p), ("c", c)):
            if not awake: continue
            if items == (slots if kind == "p" else 0):     # must wait: one thread less awake
                following.append((items, p - (kind == "p"), c - (kind == "c")))
                continue
            left = items + (1 if kind == "p" else -1)
            sleeping_p, sleeping_c = producers - p, consumers - c
            if everyone: following.append((left, producers, consumers)); continue
            wakes_p = sleeping_p and (conditions == 1 or kind == "c")
            wakes_c = sleeping_c and (conditions == 1 or kind == "p")
            if wakes_p: following.append((left, p + 1, c))
            if wakes_c: following.append((left, p, c + 1))
            if not wakes_p and not wakes_c: following.append((left, p, c))
        for state in following:
            if state not in seen: seen.add(state); todo.append(state)
    return False

print("places   one condition, signal: fewest threads that can hang    two conditions    one condition, broadcast")
for slots in (1, 2, 3, 5, 10):
    total = 2
    while True:
        split = [(p, total - p) for p in range(1, total) if hangs(slots, p, total - p)]
        if split: break
        total += 1
    assert total == 2 * slots + 1
    assert not hangs(slots, 2 * total, 2 * total, 2) and not hangs(slots, 2 * total, 2 * total, 1, True)
    ways = " or ".join(f"{p} + {c}" for p, c in (split[0], split[-1]))
    print(f"{slots:6}   {total:3}, producers + consumers: {ways:24}    no hang           no hang   (tried with {2 * total} + {2 * total})")
