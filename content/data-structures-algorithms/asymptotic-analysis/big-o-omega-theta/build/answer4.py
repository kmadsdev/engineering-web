"""Exercise 4: the names that stand on both lists, before and after the repair."""
from step2 import guests
from step3 import meter

def both_slow(names):
    left, right = names[::2], names[1::2]
    return [name for name in left if name in right]

def both_fast(names):
    left, right = names[::2], set(names[1::2])
    return [name for name in left if name in right]

sample = ["Mei", "Lena", "Karim", "Mei", "Lena", "Oskar"]    # left: Mei, Karim, Lena   right: Lena, Mei, Oskar
assert both_slow(sample) == both_fast(sample) == ["Mei", "Lena"]
meter(both_slow)
meter(both_fast)

