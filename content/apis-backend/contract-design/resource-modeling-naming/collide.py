"""How often random ids collide, by length. Run: python3 collide.py"""
import math, random
A, DAY = 32, 2_000_000                               # characters in the alphabet, new orders a day
YEAR10 = DAY * 3650

def expected(n, space):                              # pairs that can collide, divided by the ids there are
    return n * (n - 1) / 2 / space

def draws_until_twice(space, dice):
    seen = set()
    while (x := dice.randrange(space)) not in seen:
        seen.add(x)
    return len(seen) + 1

if __name__ == "__main__":
    dice = random.Random(31)
    mean = sum(draws_until_twice(A**4, dice) for _ in range(4000)) / 4000
    formula = math.sqrt(math.pi * A**4 / 2)
    assert abs(mean / formula - 1) < 0.03
    print(f"4 characters, tried out 4,000 times: first collision after {mean:,.0f} ids, formula {formula:,.0f}")
    print(f"8 characters: {A**8:,} ids, after one day the chance of a collision is {1 - math.exp(-expected(DAY, A**8)):.0%}")
    print("length   ids there are   expected collisions: 1 day    1 year   10 years   a guess hits an order after 10 years")
    for length in (8, 10, 12, 14, 16, 20):
        s = A**length
        print(f"{length:>6}   {s:13.2e}   {expected(DAY, s):26.1e}  {expected(DAY * 365, s):8.1e}   {expected(YEAR10, s):8.1e}   1 in {s / YEAR10:,.0f}")
    s = 2**122
    print(f"UUIDv4   {s:13.2e}   {expected(DAY, s):26.1e}  {expected(DAY * 365, s):8.1e}   {expected(YEAR10, s):8.1e}   1 in {s / YEAR10:.1e}")
    assert round(expected(DAY, A**8), 2) == round(2e6 * 2e6 / 2 / 1.0995e12, 2) == 1.82
    print(f"8 characters after 10 years: {YEAR10 / A**8:.2%} of the new ids are taken = {DAY * YEAR10 / A**8:,.0f} second draws a day")
