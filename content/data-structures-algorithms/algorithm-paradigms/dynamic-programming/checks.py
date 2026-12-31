# Every table of the page against a plain program that tries all possibilities. python3 checks.py
import random
import sys
from itertools import combinations, combinations_with_replacement as heaps, permutations, product
sys.path.insert(0, __file__.rpartition("/")[0] + "/build" if "/" in __file__ else "build")
from classics import brackets, edits, endings, grid, rising, stalls, tour
from count import maps, ways
from ex1 import heaps as count_heaps, rows as count_rows
from ex2 import pay as pay_till
from ex3 import distance
from ex4 import stroll
from forgot import fewest as till_with_one_four
from step1 import fewest
from step2 import noted, plain
from step3 import strip
from step4 import fill as fill_strip, pay
from step5 import fill, packed
from step6 import one_row
from tricks import bag_bits, limited, limited_slow, sums

def coins():
    tested = 0
    for size in range(8):
        for some in combinations(range(1, 8), size):
            fewest_of, heaps_of, rows_of = {0: 0}, {0: 1}, {0: 1}
            for k in range(1, 13):
                for heap in heaps(some, k):
                    total = sum(heap)
                    if total <= 12:
                        fewest_of.setdefault(total, k)
                        heaps_of[total] = heaps_of.get(total, 0) + 1
            best = strip(12, some)
            for a in range(13):
                given = pay(a, some)
                tested += 1
                assert best[a] == fewest_of.get(a, float("inf"))
                assert (given is None) == (a not in fewest_of)
                assert given is None or (sum(given) == a and len(given) == fewest_of[a] and set(given) <= set(some))
                assert count_heaps(a, some) == heaps_of.get(a, 0)
    for a in range(21):
        assert fewest(a) == plain(a)[0] == noted(a, {})[0] == fill_strip(a, (1, 4, 6))[0][a]
    for a in range(9):
        assert count_rows(a, (1, 4, 6)) == sum(sum(row) == a for k in range(a + 1) for row in product((1, 4, 6), repeat=k))
    return f"coins: {tested:,} questions, all coin sets out of 1 to 7, amounts 0 to 12"

def tills():
    tested = 0
    for many in product(range(3), repeat=5):
        till = dict(zip(range(1, 6), many))
        fewest_of = {}
        for taken in product(*(range(m + 1) for m in many)):
            total = sum(c * n for c, n in zip(till, taken))
            fewest_of[total] = min(fewest_of.get(total, 99), sum(taken))
        for a in range(13):
            given, right = pay_till(a, till), fewest_of.get(a)
            tested += 1
            assert limited(a, till)[0] == limited_slow(a, till)[0] == right
            assert (given is None) == (right is None)
            assert given is None or (sum(given) == a and len(given) == right and all(given.count(c) <= till[c] for c in till))
    for a in range(31):
        assert till_with_one_four(a, 1, (1, 4, 6), {}, False) == len(pay_till(a, {1: 30, 4: 1, 6: 30}))
    return f"tills: {tested:,} questions, 0 to 2 of each coin from 1 to 5"

def bags():
    tested = wrong = 0
    kinds = list(product(range(4), range(1, 4)))
    for size in range(7):
        for bag in heaps(kinds, size):
            things, limit = [(str(i), *kind) for i, kind in enumerate(bag)], 6
            best = [0] * (limit + 1)
            for bits in range(1 << size):
                inside = [bag[i] for i in range(size) if bits >> i & 1]
                kilos, worth = sum(k for k, _ in inside), sum(w for _, w in inside)
                if kilos <= limit:
                    best[kilos] = max(best[kilos], worth)
            for c in range(1, limit + 1):
                best[c] = max(best[c], best[c - 1])
            table, (worth, names, _) = fill(things, limit), bag_bits(things, limit)
            tested += 1
            assert table[-1] == best == one_row(things, limit) and worth == best[-1]
            for chosen in (packed(things, table), names):
                assert len(set(chosen)) == len(chosen) and sum(bag[int(i)][0] for i in chosen) <= limit
                assert sum(bag[int(i)][1] for i in chosen) == best[-1]
            up = one_row(things, limit, up=True)
            wrong += up != best
            if size < 4 and all(k for k, _ in bag):     # upwards means: as many of each thing as you like
                assert up == one_row([t for t in things for _ in range(limit // t[1])], limit)
    return f"bags: {tested:,} with 0 to 6 things, the loop upwards is wrong for {wrong:,} of them"

def words():
    tested = 0
    every = ["".join(w) for n in range(6) for w in product("abc", repeat=n)]
    pairs = {(n, m): [(p, q) for k in range(min(n, m) + 1) for p in combinations(range(n), k)
                      for q in combinations(range(m), k)] for n in range(6) for m in range(6)}
    for a in every:
        for b in every:
            tested += 1
            table = grid(a, b)
            assert distance(a, b) == table[-1][-1]
            if list(dict.fromkeys(a)) != list("abc"[:len(set(a))]):
                continue                                # the same pair with other letters is tried anyway
            right = min(len(a) + len(b) - 2 * len(p) + sum(a[i] != b[j] for i, j in zip(p, q))
                        for p, q in pairs[len(a), len(b)])
            assert table[-1][-1] == right
            steps = edits(a, b)
            assert sum(not s.startswith("keep") for s in steps) == right
            assert "".join(s[-1] for s in steps if not s.startswith("drop")) == b
            assert "".join(s[5] if s[:4] in ("keep", "drop") else s[0] for s in steps if s[:3] != "add") == a
    return f"words: {tested:,} pairs of up to 5 letters out of a, b, c"

def rows():
    tested = strange = 0
    for n in range(7):
        for prices in product(range(1, 6), repeat=n):
            subs = [s for k in range(n + 1) for s in combinations(prices, k) if list(s) == sorted(set(s))]
            way = rising(prices)[1]
            ends = endings(prices)[-1] if prices else []
            tested += 1
            assert len(way) == len(ends) == max(map(len, subs)) and tuple(way) in subs
            strange += tuple(ends) not in subs
    return f"rows: {tested:,} rows of up to 6 prices from 1 to 5, the list of endings is no answer for {strange:,} of them"

def rest():
    def every(sizes):
        n = len(sizes) - 1
        return [0] if n == 1 else [x + y + sizes[0] * sizes[k] * sizes[n] for k in range(1, n)
                                   for x in every(sizes[:k + 1]) for y in every(sizes[k:])]
    def price(text, sizes):                             # what an order in brackets really costs
        tree = eval(text.replace(" ", ","))
        def go(t):
            if isinstance(t, int):
                return 0, sizes[t - 1], sizes[t]
            (x, a, b), (y, c, d) = go(t[0]), go(t[1])
            assert b == c
            return x + y + a * b * d, a, d
        return go(tree)[0]
    chains = trees = tours = strolls = numbers = 0
    for n in range(1, 6):
        for sizes in product((1, 2, 3), repeat=n + 1):
            cost, text = brackets(sizes)
            assert cost == min(every(sizes)) == price(text, sizes)
            chains += 1
    for n in range(1, 6):
        for parent in product(*(range(i) for i in range(1, n))):
            tree = {}
            for child, p in enumerate(parent, 1):
                tree.setdefault(p, []).append(child)
            free = [s for k in range(n + 1) for s in combinations(range(n), k) if not any(c in s and p in s for c, p in enumerate(parent, 1))]
            for worth in product((1, 2, 3), repeat=n):
                assert max(stalls(tree, worth, 0)) == max(sum(worth[v] for v in s) for s in free)
                trees += 1
    chance = random.Random(44)
    for _ in range(400):
        n = chance.randint(1, 6)
        m = [[0 if i == j else chance.randint(1, 9) for j in range(n)] for i in range(n)]
        length = lambda way: sum(m[x][y] for x, y in zip(way, way[1:]))
        total, way = tour(m)
        assert total == min(length((0, *p, 0)) for p in permutations(range(1, n))) == length(way) and set(way) == set(range(n))
        tours += 1
    for n in range(2, 6):
        for roads in maps(n):
            for end in range(1, n):
                way, right = stroll(roads, 0, end), ways(roads, 0, end)
                assert way in right if right else way is None
                assert not right or len(way) == max(map(len, right))
                strolls += 1
    for n in range(6):
        for some in heaps(range(1, 7), n):
            reach = {sum(s) for k in range(n + 1) for s in combinations(some, k)}
            assert sums(some, 15) == sum(1 << s for s in reach if s <= 15)
            numbers += 1
    return f"chains: {chains:,}, trees: {trees:,}, tours: {tours:,} at random, strolls: {strolls:,}, sums: {numbers:,}"

if __name__ == "__main__":
    for test in (coins, tills, bags, words, rows, rest):
        print(test())
