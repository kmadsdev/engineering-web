# Six pointers in every order, and two callers in every order. Run: python3 orders.py [alone | two | later | one TICKS]
import itertools
import sys

START = [5, 7, 3, 1]                                # front to end. H is the empty node in front, T the one behind


def new_line():
    row = ["H"] + START + ["T"]
    return ({a: b for a, b in zip(row, row[1:])}, {b: a for a, b in zip(row, row[1:])})   # next, prev


def step(number, node, nxt, prv):
    """One of the six lines of code of move_to_front(node), as they stand in build/step2.py."""
    if number == 1:
        nxt[prv[node]] = nxt[node]
    elif number == 2:
        prv[nxt[node]] = prv[node]
    elif number == 3:
        prv[node] = "H"
    elif number == 4:
        nxt[node] = nxt["H"]
    elif number == 5:
        prv[nxt["H"]] = node
    else:
        nxt["H"] = node


def walk(way, start, end):
    """The dancers on the way, and True if the walk reaches the other end."""
    seen, node = [], way.get(start)
    while node not in (None, end) and len(seen) < 9:
        seen.append(node)
        node = way.get(node)
    return seen, node == end


def verdict(nxt, prv, wanted):
    ahead, arrived = walk(nxt, "H", "T")
    back, returned = walk(prv, "T", "H")
    if ahead in wanted and back == ahead[::-1] and arrived and returned:
        return "right"
    if not arrived or not returned:
        return "a circle: a walk that never ends"
    if len(ahead) < 4 and len(back) < 4:
        return "somebody is missing from both ends"
    return "the two directions tell two stories"


def alone():
    for node in START:
        wanted = [[node] + [n for n in START if n != node]]
        good = 0
        for order in itertools.permutations(range(1, 7)):
            nxt, prv = new_line()
            for number in order:
                step(number, node, nxt, prv)
            good += verdict(nxt, prv, wanted) == "right"
        print(f"moving {node} to the front: {good:3} of 720 orders of the six lines are right")


def two(a=3, b=7):
    wanted = [[b, a, 5, 1], [a, b, 5, 1]]
    results = {}
    for ticks in itertools.combinations(range(12), 6):          # the ticks at which caller A takes a step
        nxt, prv = run(ticks, a, b)
        results.setdefault(verdict(nxt, prv, wanted), []).append(ticks)
    total = sum(map(len, results.values()))
    assert total == 924                                         # 12! / (6! x 6!)
    print(f"{a} and {b} are called at once, {total} orders:")
    for what, orders in sorted(results.items(), key=lambda pair: -len(pair[1])):
        print(f"{len(orders):5}  {what}")
    return results


def run(ticks, a, b, show=False):
    (nxt, prv), at = new_line(), {a: 0, b: 0}
    for tick in range(12):
        who = a if tick in ticks else b
        at[who] += 1
        step(at[who], who, nxt, prv)
        if show:
            print(f"  {'A' if who == a else 'B'}{at[who]}  next: " + " ".join(f"{k}>{v}" for k, v in nxt.items())
                  + "   prev: " + " ".join(f"{k}>{v}" for k, v in prv.items()))
    return nxt, prv


def later():
    """A and B take turns, line by line. Then come ordinary calls, one at a time."""
    nxt, prv = run(range(0, 12, 2), 3, 7)
    print("3 and 7 at once, in turns   from the front", walk(nxt, "H", "T")[0], "  3 still says: in front of me", prv[3], "and behind me", nxt[3])
    for node in (3, 5, 7):
        for number in range(1, 7):
            step(number, node, nxt, prv)
        print(f"then {node} is called, alone    from the front {walk(nxt, 'H', 'T')[0]}")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "alone"):
        alone()
    if what in ("all", "two"):
        two()
    if what == "later":
        later()
    if what == "one" and len(sys.argv) == 3 and len(sys.argv[2]) == 12 and set(sys.argv[2]) <= set("AB"):
        nxt, prv = run([i for i, c in enumerate(sys.argv[2]) if c == "A"], 3, 7, show=True)
        print("from the front", *walk(nxt, "H", "T"), "  from the end", *walk(prv, "T", "H"))
    elif what not in ("all", "alone", "two", "later"):
        sys.exit("say alone, two, later, or one and twelve letters such as AABBAABBAABB")
