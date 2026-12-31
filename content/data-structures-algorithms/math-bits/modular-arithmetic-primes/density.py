"""How many random odd numbers until one is prime. Run: python3 density.py"""
import math
import random

random.seed(60)
SMALL = [p for p in range(3, 2000, 2) if all(p % q for q in range(3, int(p ** .5) + 1, 2))]

def probably_prime(n):
    """Small divisors first, then Miller-Rabin with 4 random bases."""
    for p in SMALL:
        if n % p == 0:
            return n == p
    odd, halvings = n - 1, 0
    while odd % 2 == 0:
        odd, halvings = odd // 2, halvings + 1
    for _ in range(4):
        x = pow(random.randrange(2, n - 1), odd, n)
        if x not in (1, n - 1) and all((x := x * x % n) != n - 1 for _ in range(halvings - 1)):
            return False
    return True

print("bits  tries measured  formula  primes found  left after small divisors")
for bits, wanted in ((32, 1000), (64, 1000), (128, 1000), (256, 300), (384, 150), (512, 100)):
    tries = left = found = 0
    while found < wanted:
        n = random.getrandbits(bits) | 1 | 1 << bits - 1          # odd, and exactly this long
        tries += 1
        left += all(n % p for p in SMALL)
        found += probably_prime(n)
    mean_log = bits * math.log(2) - (1 - math.log(2))
    print(f"{bits:4}  {tries / wanted:6.1f} +- {tries / wanted / wanted ** .5:4.1f}  {mean_log / 2:7.1f}  {wanted:12}  {left / tries:.1%}")
