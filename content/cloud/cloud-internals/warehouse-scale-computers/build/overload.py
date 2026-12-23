"""Exercise 5: 30 of 100 answers are slow, because there's too much work everywhere."""
import random
import step4
from step4 import answer

PATIENCE = 9.8                               # from the good days


def search(rng, leaves, limit):
    """As in step 4, but at most `limit` second questions per search."""
    last, second = 0.0, 0
    for _ in range(leaves):
        t = answer(rng)
        if t > PATIENCE and second < limit:
            t = min(t, PATIENCE + answer(rng))
            second += 1
        last = max(last, t)
    return last, second


if __name__ == "__main__":
    step4.SLOW = 0.30
    rng = random.Random(5)
    print("second questions   slow searches   extra work")
    for name, limit in (("none", 0), ("no limit", 100), ("at most 5", 5)):
        runs = [search(rng, 100, limit) for _ in range(5_000)]
        slow = sum(t > 100 for t, _ in runs) / len(runs)
        print(f"{name:<18}{slow:>14.1%}{sum(s for _, s in runs) / len(runs) / 100:>13.1%}")
