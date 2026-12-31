"""How many divisions Euclid needs. Run: python3 euclid.py"""
import math
import random

def divisions(a, b):
    count = 0
    while b:
        a, b, count = b, a % b, count + 1
    return count

random.seed(60)
print("bits  average  formula  most possible")
for bits in (32, 64, 1024, 2048):
    top = 2 ** bits
    mean = sum(divisions(random.randrange(1, top), random.randrange(1, top)) for _ in range(2000)) / 2000
    small, large, worst = 1, 2, 1                    # neighbors in 1, 2, 3, 5, 8, 13 ... are the slowest pairs
    assert divisions(large, small) == 1
    while small + large < top:
        small, large, worst = large, small + large, worst + 1
    assert divisions(large, small) == worst
    print(f"{bits:4}  {mean:7.1f}  {12 * math.log(2) / math.pi ** 2 * bits * math.log(2):7.1f}  {worst:6}")
