"""How many tries one update needs, in two models, and how rarely a record falls. Run: python3 tries.py"""
import random
from fractions import Fraction

def by_chance(n):
    """Each try comes from a random thread. After a success only the winner holds the new value."""
    total, still_failing = Fraction(1), Fraction(1)
    for fresh in range(1, n):
        still_failing *= Fraction(n - fresh, n)
        total += still_failing
    return total

def simulate(n, wins, rng):
    fresh, tries, done = {0}, 0, 0
    while done < wins:
        thread, tries = rng.randrange(n), tries + 1
        if thread in fresh: fresh, done = {thread}, done + 1     # everybody else now holds an old value
        else: fresh.add(thread)                                  # the failed try brought the new one
    return tries / wins

def records(n): return sum(1 / k for k in range(1, n + 1))       # the k-th score is the best so far with chance 1/k

if __name__ == "__main__":
    rng = random.Random(1)
    assert by_chance(4) == 1 + Fraction(3, 4) + Fraction(3, 4) * Fraction(2, 4) + Fraction(3, 4) * Fraction(2, 4) * Fraction(1, 4)
    print("threads  by chance  simulated  strict turns")
    for n in (1, 2, 4, 6, 8, 10):
        formula, played = float(by_chance(n)), simulate(n, 100_000, rng)
        assert abs(formula - played) < 0.05
        print(f"{n:7} {formula:10.2f} {played:10.2f} {n:13}")
    fallen, rounds, scores = 0, 1000, 10_000
    for _ in range(rounds):
        top = -1.0
        for _ in range(scores):
            score = rng.random()
            if score > top: top, fallen = score, fallen + 1
    assert abs(records(scores) - fallen / rounds) < 0.4
    print(f"records among {scores:,} scores in random order: {records(scores):.1f} by the formula, {fallen / rounds:.1f} played")
    print(f"records among 1,000,000 scores: {records(1_000_000):.1f} by the formula")
