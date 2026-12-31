"""Every number on the page that is counted or calculated. Run: python3 growth.py wedding | table | bounds | cases | sort | limits"""
import math, random, sys

pairs = lambda n: n * (n - 1) // 2
halvings = lambda n: n.bit_length()          # looks until a sorted list of n names is used up, at worst


def nice(seconds):
    for size, name in ((86400 * 365.25, "years"), (86400, "days"), (3600, "h"), (60, "min"), (1, "s"), (1e-3, "ms"), (1e-6, "µs")):
        if seconds >= size:
            value = seconds / size
            return f"{value:.3g} {name}" if value < 1000 else f"{value:,.0f} {name}" if value < 1e6 else f"{value:.0e} {name}"
    return f"{seconds * 1e9:.3g} ns"


def wedding():
    print(f"{'guests':>6} {'bell':>5} {'looks':>6} {'plates at 20 s':>15} {'pairs':>8} {'at 10 s':>10} {'at 1 s':>10}")
    for n in (10, 20, 100, 200, 1000, 2000):
        print(f"{n:>6} {1:>5} {halvings(n):>6} {nice(20 * n):>15} {pairs(n):>8,} {nice(10 * pairs(n)):>10} {nice(pairs(n)):>10}")
    tie = next(n for n in range(2, 1000) if pairs(n) >= 20 * n)
    assert tie == 41 and pairs(41) == 820 == 20 * 41
    print(f"a picture takes 1 s, a plate 20 s: both take {pairs(tie)} s at {tie} guests")
    print(f"tables of ten: 100 guests {10 * pairs(10):,} pictures, 1,000 guests {100 * pairs(10):,}")
    for n in (1000, 2000):
        print(f"{n:,} cards in 366 compartments: about {pairs(n) / 366:,.0f} comparisons, in {n:,} compartments {pairs(n) / n:,.0f}")
    print(f"orders in one row: 10 guests {math.factorial(10):,}, 20 guests {math.factorial(20):,}")


def table():
    rows = [("1", lambda n: 1), ("log2 n", math.log2), ("n", lambda n: n), ("n log2 n", lambda n: n * math.log2(n)),
            ("n^2", lambda n: n * n), ("n^3", lambda n: n ** 3), ("2^n", lambda n: 2 ** n), ("n!", math.factorial)]
    sizes = (10, 20, 100, 1000, 1_000_000)
    print(f"{'steps':<9}" + "".join(f"{n:>13,}" for n in sizes))
    for name, steps in rows:
        cells = [nice(steps(n) * 1e-9) if name not in ("2^n", "n!") or n <= 100 else "-" for n in sizes]
        print(f"{name:<9}" + "".join(f"{c:>13}" for c in cells))


def bounds():
    work = lambda n: pairs(n) + 20 * n          # seconds: every pair at 1 s, every plate at 20 s
    first = next(n for n in range(1, 1000) if all(work(k) <= k * k for k in range(n, 2000)))
    assert first == 39 and work(39) == 39 * 39 == 1521 and all(2 * work(n) >= n * n for n in range(1, 2000))
    print(f"{'n':>9} {'n^2 / 2':>15} {'T(n)':>15} {'n^2':>17} {'T(n) / n^2':>11}")
    for n in (10, 38, 39, 100, 1000, 1_000_000):
        print(f"{n:>9,} {n * n / 2:>15,.0f} {work(n):>15,} {n * n:>17,} {work(n) / n ** 2:>11.4f}")
    print(f"T(n) <= n^2 from n = {first} on")


def insertion(names):
    names, compares = list(names), 0
    for i in range(1, len(names)):
        j = i
        while j > 0:
            compares += 1
            if names[j - 1] <= names[j]:
                break
            names[j - 1], names[j] = names[j], names[j - 1]
            j -= 1
    return compares


def cases():
    print(f"{'n':>6} {'sorted':>8} {'mean of 20 random':>18} {'backwards':>10}")
    dice = random.Random(1)
    for n in (250, 500, 1000):
        up = list(range(n))
        mean = sum(insertion(dice.sample(up, n)) for _ in range(20)) / 20
        assert insertion(up) == n - 1 and insertion(up[::-1]) == pairs(n)
        print(f"{n:>6,} {n - 1:>8,} {mean:>18,.0f} {pairs(n):>10,}")


def sort():
    for n in (3, 8, 1_000_000):
        bits = math.lgamma(n + 1) / math.log(2)
        print(f"{n:>9,} names: log2(n!) = {bits:,.1f}, so at least {math.ceil(bits - 1e-9):,} comparisons at worst.  n log2 n = {n * math.log2(n):,.0f}")


    class Name(int):                          # counts how often two names are compared
        compares = 0

        def __lt__(self, other):
            Name.compares += 1
            return int(self) < int(other)
    ordered = sorted(Name(v) for v in random.Random(1).sample(range(10 ** 6), 1000))
    assert all(int(a) < int(b) for a, b in zip(ordered, ordered[1:]))
    print(f"Python's sorted on 1,000 names in random order: {Name.compares:,} comparisons")


def limits():
    print("2^200 / 2^100 =", f"{2 ** 200 // 2 ** 100:.3e}", " 1729^12 =", f"{1729 ** 12:.2e}")
    big = 63000
    print(f"GTA: ({big}^2 + {big}) / 2 = {(big * big + big) // 2:,} checks, in 90 s {90e9 / ((big * big + big) / 2):.0f} ns each")
    print(f"GTA: 10 MB of text, read {big:,} times, half of it on average: {big * 5e6 / 1e9:,.0f} GB")
    print(f"GTA: saved {360 - 270} s and {360 - 170} s alone, {360 - 110} s together")
    crossing = next(n for n in range(2, 10 ** 7) if n > 100 * math.log2(n))
    print(f"n^2 steps against 100 n log2 n: even at n = {crossing}")
    root = next(k for k in range(2, 100) if 2 ** (k / 2) > k * k and k > 4)
    print(f"log2(n)^2 falls below sqrt(n) for good after n = 2^{root - 1} = {2 ** (root - 1):,}")
    print(f"650 cards a minute, 6 digits: 10,000 cards take {6 * 10000 / 650:.0f} min, 20,000 take {6 * 20000 / 650:.0f} min")


if __name__ == "__main__":
    modes = dict(wedding=wedding, table=table, bounds=bounds, cases=cases, sort=sort, limits=limits)
    if sys.argv[2:] or not set(sys.argv[1:]) <= set(modes):
        sys.exit("say one of: " + ", ".join(modes) + ", or nothing for all")
    for name in sys.argv[1:] or modes:
        modes[name]()
