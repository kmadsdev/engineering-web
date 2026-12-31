# A chain of diamonds: how many calculations does one change cost?
# Run: python3 diamond.py     or: python3 diamond.py one
import sys
sys.setrecursionlimit(10_000)

def chain(k):
    """a -> b1, c1 -> d1 -> b2, c2 -> d2 ... Returns who depends on whom, in an order that is already sorted."""
    users, order, top = {"a": []}, [], "a"
    for i in range(1, k + 1):
        b, c, d = f"b{i}", f"c{i}", f"d{i}"
        users[top] += [b, c]; users[b], users[c], users[d] = [d], [d], []
        order += [b, c, d]; top = d
    return users, order

def call_on(users):                          # everybody tells its listeners at once
    count = 0
    def changed(x):
        nonlocal count
        for user in users[x]:
            count += 1
            changed(user)
    changed("a")
    return count

def mark_then_read(users, order):            # first mark what's out of date, then calculate each marked one once, when it's read
    uses = {x: [y for y in users if x in users[y]] for x in order}
    stale, count = set(), 0
    def mark(x):
        for user in users[x]:
            if user not in stale: stale.add(user); mark(user)
    def read(x):
        nonlocal count
        for y in uses.get(x, ()):
            if y in stale: read(y)
        count += 1; stale.discard(x)
    mark("a"); read(order[-1])
    assert not stale
    return count

if __name__ == "__main__":
    if sys.argv[1:] == ["one"]:
        def morning(way, cm):
            v = {"cm": 15, "people": True, "stop": False}            # people: 10 cm and more. stop: less than 10
            sign = lambda: {(True, False): "WELCOME", (False, True): "CLOSED"}.get((v["people"], v["stop"]), "neither open nor closed")
            v["cm"], shown = cm, []
            if way == "call on":
                v["people"] = v["cm"] >= 10; shown.append(sign())
                v["stop"] = v["cm"] < 10; shown.append(sign())
            else:
                v["people"] = v["cm"] >= 10; v["stop"] = v["cm"] < 10; shown.append(sign())
            print(f"{way:8} 15 cm -> {cm} cm   the sign shows: " + ", then ".join(shown))
        morning("call on", 8); morning("sorted", 8)
    elif not sys.argv[1:]:
        print("diamonds   everybody calls on   sorted   marked, then read")
        for k in (1, 2, 3, 5, 10, 15, 20):
            users, order = chain(k)
            n, s, m = call_on(users), len(order), mark_then_read(users, order)
            assert n == 4 * (2 ** k - 1) and s == m == 3 * k
            print(f"{k:8}{n:21,}{s:9}{m:20}")
    else:
        sys.exit("Run: python3 diamond.py     or: python3 diamond.py one")
