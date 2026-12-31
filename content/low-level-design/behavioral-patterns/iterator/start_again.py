# How often does somebody start who begins again at every change?
# Run: python3 start_again.py
import random
from math import exp


def tries(length, gap, rng):
    """Changes come at random, on average one every `gap` seconds."""
    count, total = 1, 0
    while (change := rng.expovariate(1 / gap)) < length:
        count, total = count + 1, total + change
    return count, total + length


rng = random.Random(28)
print("one walk   a change every   tries by formula   simulated   time until done")
for length, gap in ((28, 100), (28, 28), (28, 10), (28, 5)):
    runs = [tries(length, gap, rng) for _ in range(20000)]
    count, total = (sum(column) / len(runs) for column in zip(*runs))
    formula, time = exp(length / gap), gap * (exp(length / gap) - 1)
    print(f"{length:6} s{gap:13} s{formula:19.1f}{count:12.1f}{time:14.0f} s")
    assert abs(count / formula - 1) < 0.05 and abs(total / time - 1) < 0.05
