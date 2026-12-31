"""Tries every order of steps. Run: python3 orders.py store | loop | count | tickets | blind"""
import sys
from functools import lru_cache

# A player is a function: (shared word, own state) -> (shared word, own state). The state None means: gone home.
def store(mine):                                             # look, then write
    def step(word, me):
        if me == "new": return (word, ("saw", word)) if mine > word else (word, None)
        return mine, None
    return step

def loop(change):                                            # change(seen) is the new value, or None to leave
    def step(word, me):
        seen = word if me == "new" else me[1]
        if me != "new":                                      # the try: compare and write are one step
            if word == seen: return change(seen), None
            seen = word                                      # it failed and brought the truth
        return word, (("try", seen) if change(seen) is not None else None)
    return step

LIMIT = 100
def blind(n):                                                # add first, take it back if it was too much
    def step(word, me):
        if me == "new": return word + n, (None if word + n <= LIMIT else "back")
        return word - n, None
    return step

def explore(word, players):
    """All orders: how many, all last values with their number, the highest value on the way, the most steps."""
    names, steps = list(players), list(players.values())
    @lru_cache(maxsize=None)
    def go(word, states):
        if all(s is None for s in states): return 1, ((word, 1),), word, 0
        orders, ends, highest, longest = 0, {}, word, 0
        for i, s in enumerate(states):
            if s is None: continue
            new, mine = steps[i](word, s)
            n, e, h, l = go(new, states[:i] + (mine,) + states[i + 1:])
            orders += n; highest = max(highest, h); longest = max(longest, l + 1)
            for value, k in e: ends[value] = ends.get(value, 0) + k
        return orders, tuple(sorted(ends.items())), highest, longest
    return go(word, ("new",) * len(names))

def higher(mine): return lambda seen: mine if mine > seen else None
def limited(n): return lambda seen: seen + n if seen <= LIMIT - n else None
def plus_one(seen): return seen + 1

def show(what, result):
    orders, ends, highest, longest = result
    print(f"{what}: {orders:,} orders. The word ends at " + ", ".join(f"{v} ({k:,})" for v, k in ends))
    return result

def main(which):
    two = {"Baran": 75, "Jovan": 90}; three = {**two, "Nahia": 80}
    if which == "store":
        a = show("look, then write, 2 players", explore(70, {n: store(v) for n, v in two.items()}))
        show("look, then write, 3 players", explore(70, {n: store(v) for n, v in three.items()}))
        assert a[0] == 6 and dict(a[1])[75] == 2                         # counted by hand on the page
    elif which == "loop":
        for who in two, three:
            r = show(f"the loop, {len(who)} players", explore(70, {n: loop(higher(v)) for n, v in who.items()}))
            assert dict(r[1]) == {90: r[0]}
    elif which == "count":
        for n in 1, 2, 3, 4:
            r = show(f"adding 1 with the loop, {n} players", explore(412, {i: loop(plus_one) for i in range(n)}))
            tries = r[3] - n                                             # every player looks once, all other steps are tries
            print(f"   at most {tries} tries together"); assert tries == n * (n + 1) // 2 and dict(r[1]) == {412 + n: r[0]}
    elif which in ("tickets", "blind"):
        make = (lambda n: loop(limited(n))) if which == "tickets" else blind
        for wishes in (1, 1, 1), (3, 1):
            r = show(f"98 sold, wishes for {' and '.join(map(str, wishes))}", explore(98, {i: make(n) for i, n in enumerate(wishes)}))
            print(f"   highest number on the way: {r[2]}")
            if which == "tickets": assert r[2] <= LIMIT
    else: sys.exit("Choose one: store, loop, count, tickets or blind")

if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) == 2 else "")
