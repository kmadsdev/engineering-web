# Exercise 3: 40 spots are free now, and some are promised for later. How many may the gate still give away?
def still_to_sell(free, promises):
    """promises: (from, to, spots). Only promises whose car hasn't come yet. Every car inside counts as staying."""
    peak = max((sum(n for a, b, n in promises if a <= start < b) for start, _, _ in promises), default=0)
    return max(0, free - peak)


assert still_to_sell(40, []) == 40 and still_to_sell(10, [(18, 21, 25)]) == 0
print("25 from 18 to 21:                  ", still_to_sell(40, [(18, 21, 25)]))
print("15 from 18 to 21, 10 from 20 to 23:", still_to_sell(40, [(18, 21, 15), (20, 23, 10)]))
print("15 from 18 to 20, 10 from 20 to 23:", still_to_sell(40, [(18, 20, 15), (20, 23, 10)]))
print("15 are free, and all 25 have come:  ", still_to_sell(15, []))
