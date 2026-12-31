"""Three ways to find a doubled guest, timed. No name is doubled, so each way has to finish. Run: python3 dup.py"""
import gc, math, random, sys, time, tracemalloc


def every_pair(names):
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if names[i] == names[j]:
                return True
    return False


def sort_first(names):
    ordered = sorted(names)
    for i in range(1, len(ordered)):
        if ordered[i - 1] == ordered[i]:
            return True
    return False


def with_a_set(names):
    seen = set()
    for name in names:
        if name in seen:
            return True
        seen.add(name)
    return False


WAYS = (every_pair, sort_first, with_a_set)
dice = random.Random(41)


def guests(n):                       # new strings each time, because Python remembers the hash of a string
    return [f"{number:010x}" for number in dice.sample(range(16 ** 10), n)]


def seconds(way, n):
    repeat = max(1, 20_000 // n)
    lists = [guests(n) for _ in range(repeat)]
    start = time.perf_counter()
    for names in lists:
        found = way(names)
    spent = (time.perf_counter() - start) / repeat
    assert found is False
    return spent


def show(s):
    return f"{s:.1f} s" if s >= 1 else f"{s * 1e3:.1f} ms" if s >= 1e-3 else f"{s * 1e6:.1f} µs"


if __name__ == "__main__":
    for way in WAYS:
        assert way(["Mei", "Karim", "Zelda", "Karim"]) and not way(["Mei"]) and not way([])
    gc.disable()
    print(f"Python {sys.version.split()[0]}, best of 3, the three ways take turns")
    print(f"{'n':>9} {'every pair':>11} {'x':>5} {'sort first':>11} {'x':>5} {'set':>9} {'x':>5}")
    last = [None] * 3
    for n in [8] + [500 * 2 ** k for k in range(12)]:
        cells, best = [], [9e9] * 3
        for _ in range(3):
            for w, way in enumerate(WAYS):
                if way is not every_pair or n <= 16_000:
                    best[w] = min(best[w], seconds(way, n))
        for w, way in enumerate(WAYS):
            if way is every_pair and n > 16_000:
                cells.append(f"{'':>11} {'':>5}")
                continue
            spent = best[w]
            ratio = f"{spent / last[w]:.2f}" if last[w] and n > 500 else ""
            cells.append(f"{show(spent):>{9 if w == 2 else 11}} {ratio:>5}")
            if way is every_pair and n == 16_000:
                hours = spent * (1_024_000 / 16_000) ** 2 / 3600
            last[w] = spent
        print(f"{n:>9,} " + " ".join(cells))
    print(f"every pair at 1,024,000, calculated from 16,000: x 64^2 = {hours:.1f} hours")
    for way in WAYS:
        names = guests(1000 if way is every_pair else 1_000_000)
        tracemalloc.start()
        way(names)
        print(f"extra memory of {way.__name__} at {len(names):,}: {tracemalloc.get_traced_memory()[1] / 1e6:.3f} MB")
        tracemalloc.stop()
