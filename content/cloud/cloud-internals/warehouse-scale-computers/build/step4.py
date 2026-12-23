"""Step 4: one search asks 100 servers and waits for the last. Then: ask twice."""
import random
import sys

SLOW = 0.01                                  # 1 answer in 100 is slow


def answer(rng):
    """One server answers: 4 to 10 ms, and now and then 100 ms more."""
    return 4 + 6 * rng.random() + (100 if rng.random() < SLOW else 0)


def search(rng, leaves, patience=None):
    """Time until the last answer is there, and the number of questions sent."""
    last, sent = 0.0, leaves
    for _ in range(leaves):
        t = answer(rng)
        if patience is not None and t > patience:
            t = min(t, patience + answer(rng))       # ask the copy, take the first answer
            sent += 1
        last = max(last, t)
    return last, sent


def p(values, share):
    return sorted(values)[int(len(values) * share)]


if __name__ == "__main__":
    rng = random.Random(11)
    p95 = p([answer(rng) for _ in range(100_000)], 0.95)
    print(f"one server: 95 of 100 answers within {p95:.1f} ms")
    print("servers  second question    p50    p95   p99.9   over 100 ms   questions")
    for leaves in [int(a) for a in sys.argv[1:]] or [1, 100]:
        for patience in (None, p95):
            runs = [search(rng, leaves, patience) for _ in range(10_000)]
            times = [t for t, _ in runs]
            slow = sum(t > 100 for t in times) / len(times)
            extra = sum(s for _, s in runs) / len(runs) / leaves - 1
            print(f"{leaves:>7}  {'after ' + format(p95, '.1f') + ' ms' if patience else 'never':<15}"
                  f"{p(times, .5):>7.1f}{p(times, .95):>7.1f}{p(times, .999):>8.1f}{slow:>14.1%}{extra:>+12.1%}")
            q = SLOW if patience is None else SLOW ** 2
            assert abs(slow - (1 - (1 - q) ** leaves)) < 0.02      # the formula agrees
