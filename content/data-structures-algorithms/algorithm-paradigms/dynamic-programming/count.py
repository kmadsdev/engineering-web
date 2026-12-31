# The counts of the page. python3 count.py calls, or greedy, parts, size, tour
import sys
from itertools import combinations, permutations
from math import factorial
sys.path.insert(0, __file__.rpartition("/")[0] + "/build" if "/" in __file__ else "build")
from step2 import noted, plain
from step4 import fill

def largest_first(amount, coins):               # Enno's rule
    count = 0
    for coin in sorted(coins, reverse=True):
        count, amount = count + amount // coin, amount % coin
    return count

def first_wrong(coins):                         # Kozen and Zaks: the smallest one lies below the two largest together
    best = fill(sum(sorted(coins)[-2:]), coins)[0]
    return next((a for a in range(len(best)) if largest_first(a, coins) != best[a]), None)

def ways(roads, start, end, been=()):           # all ways that enter no place twice
    if start == end:
        return [been + (end,)]
    return [w for t in roads[start] if t not in been + (start,) for w in ways(roads, t, end, been + (start,))]

def broken(roads, pick):                        # a best way with a first part that isn't a best way itself
    for start, end in permutations(roads, 2):
        for way in ways(roads, start, end):
            if len(way) == pick(map(len, ways(roads, start, end))):
                for cut in range(1, len(way) - 1):
                    if cut + 1 != pick(map(len, ways(roads, start, way[cut]))):
                        return way, way[:cut + 1], pick(ways(roads, start, way[cut]), key=len)
    return None

def maps(n):                                    # every map with n places
    pairs = list(combinations(range(n), 2))
    for bits in range(1 << len(pairs)):
        chosen = [p for i, p in enumerate(pairs) if bits >> i & 1]
        yield {v: [a + b - v for a, b in chosen if v in (a, b)] for v in range(n)}

def calls():
    count = [1]                                 # calls without a notebook, from the rule itself
    for a in range(1, 101):
        count.append(1 + sum(count[a - c] for c in (1, 4, 6) if c <= a))
    for a in (8, 30):
        assert plain(a)[1] == count[a]
    for a in (8, 20, 30, 40, 50, 100):
        print(f"{a:4}: {count[a]:26,} calls, with a notebook {noted(a, {})[1]:4}")
    print(f"each step to a larger amount: {count[100] / count[99]:.3f} times as many")

def greedy():
    for name, coins in (("island", (1, 4, 6)), ("euro cents", (1, 2, 5, 10, 20, 50, 100, 200)),
                        ("US cents", (1, 5, 10, 25, 50, 100)), ("old British pence", (1, 3, 6, 12, 24, 30))):
        wrong = first_wrong(coins)
        says = "always right" if wrong is None else \
            f"first wrong at {wrong}: {largest_first(wrong, coins)} coins instead of {fill(wrong, coins)[0][wrong]}"
        print(f"{name:18} {says}")
    best = fill(30, (1, 4, 6))[0]
    print("island, wrong up to 30:", *(a for a in range(31) if largest_first(a, (1, 4, 6)) != best[a]))

def parts():
    for word, pick in (("shortest", min), ("longest", max)):
        tried = 0
        for roads in (m for n in range(2, 6) for m in maps(n)):
            tried += 1
            found = broken(roads, pick)
            if found:
                print(f"{word}: map {tried} breaks the rule, {len(roads)} places with roads {roads}")
                print("  best way %s, its part %s, but better is %s" % found)
                break
        else:
            print(f"{word}: {tried} maps with 2 to 5 places, and every part of a best way is a best way")

def size():
    print("100 things, a cell of 8 bytes")
    for digits in range(2, 11, 2):
        limit = 10 ** digits
        print(f"limit {limit:14,}: {100 * limit:17,} cells, one row {8 * limit / 1e6:13,.4f} MB")

def tour():
    print("places     orders to try      cells of the table")
    for n in (5, 10, 15, 20, 25):
        print(f"{n:6} {factorial(n - 1):17.3g} {(n - 1) * 2 ** (n - 2):23,}")

if __name__ == "__main__":
    parts_of = {f.__name__: f for f in (calls, greedy, parts, size, tour)}
    if len(sys.argv) != 2 or sys.argv[1] not in parts_of:
        sys.exit("python3 count.py " + ", or ".join(parts_of))
    parts_of[sys.argv[1]]()
