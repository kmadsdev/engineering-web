"""How wrong does a table get when nobody renews it? Run: python3 age.py
2,000 addresses, each replaced after 24 hours on average, at a random moment. The proxies find
dead addresses themselves and leave them out. New addresses are unknown to them."""
import math, random

BACKENDS, LIFE, BUSY = 2000, 24.0, 0.60
dead = lambda h: 1 - math.exp(-h / LIFE)
load = lambda h: BUSY / (1 - dead(h))

if __name__ == "__main__":
    print(f"{'age':>6}{'addresses dead':>16}{'load on the others':>20}")
    for h in [0, 1, 3, 6, 12, 24]:
        print(f"{h:>4} h{BACKENDS*dead(h):>8.0f} = {dead(h):>4.0%}{load(h):>19.0%}")
    full = -LIFE * math.log(BUSY)
    print(f"\nthe others are full after 24 h x ln(1 / {BUSY}) = {full:.1f} h, when {dead(full):.0%} are dead")
    print(f"half of the table is dead after 24 h x ln(2) = {LIFE*math.log(2):.1f} h")
    rng = random.Random(17)
    lives = [rng.expovariate(1 / LIFE) for _ in range(BACKENDS)]
    print(f"thrown with dice, 6 h: {sum(x < 6 for x in lives)} of {BACKENDS} dead")
    assert abs(dead(6) - (1 - 0.7788)) < 1e-3 and abs(load(full) - 1) < 1e-9
