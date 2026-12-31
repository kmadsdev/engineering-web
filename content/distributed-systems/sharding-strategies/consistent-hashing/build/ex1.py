# Exercise 1: the old rule from N to M servers. How many keys stay?
import math

for n, m in ((4, 5), (6, 7), (4, 6), (4, 8), (4, 12), (100, 101)):
    round_ = math.lcm(n, m)                                    # after so many numbers the two rests repeat
    stay = sum(r % n == r % m for r in range(round_))
    assert stay == min(n, m)
    print(f"{n} to {m}: {stay} of {round_} rests stay = {stay / round_:.1%}, so {1 - stay / round_:.1%} move")
