"""The pattern in the primes of CVE-2017-15361, seen from outside. Run: python3 roca.py"""
import math
import random

PRIMES = [p for p in range(2, 168) if all(p % q for q in range(2, p))]          # 39 primes: the pattern of 512-bit keys
M = 1
for p in PRIMES:
    M *= p
allowed = {p: {pow(65537, i, p) for i in range(p)} for p in PRIMES}

def has_pattern(n):
    return all(n % p in allowed[p] for p in PRIMES)

assert len(PRIMES) == 39 and PRIMES[-1] == 167 and 2 ** 219 < M < 2 ** 220
print("remainders that a power of 65537 can leave:")
for p in (11, 13, 37):
    print(f"  mod {p}: {len(allowed[p])} of {p - 1}   {sorted(allowed[p])}")

def is_probable_prime(n):
    return all(n % p for p in PRIMES) and all(pow(a, n - 1, n) == 1 for a in (2, 3, 5))

random.seed(60)
def weak_prime():
    while True:
        n = random.randrange(2 ** 255 // M, 2 ** 256 // M) * M + pow(65537, random.randrange(2 ** 62), M)
        if is_probable_prime(n):
            return n

def good_prime():
    while True:
        n = random.getrandbits(256) | 1 | 3 << 254
        if is_probable_prime(n):
            return n

p, q = weak_prime(), weak_prime()
print(f"a prime made this way: {p.bit_length()} bits, but only 37 + 62 = 99 of them are chosen")
print("weak keys with the pattern:  ", sum(has_pattern(weak_prime() * weak_prime()) for _ in range(20)), "of 20")
print("random keys with the pattern:", sum(has_pattern(good_prime() * good_prime()) for _ in range(200)), "of 200")
chance = 1.0
for prime in PRIMES[1:]:
    chance *= len(allowed[prime]) / (prime - 1)
print(f"a random key passes this check once in 2^{-math.log2(chance):.0f}")
