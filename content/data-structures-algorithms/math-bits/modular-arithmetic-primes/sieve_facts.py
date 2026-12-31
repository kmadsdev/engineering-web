"""The numbers behind the sieve's memory table. Run: python3 sieve_facts.py"""
import math

limit = 1_000_000_000
root = math.isqrt(limit - 1)
crossed = bytearray(root + 1)
primes = []
for p in range(2, root + 1):
    if not crossed[p]:
        primes.append(p)
        crossed[p * p::p] = b"\1" * len(range(p * p, root + 1, p))
print(f"below {limit:,}: {limit / 1e6:,.0f} MB as bytes, {limit / 8e6:.0f} MB as bits, {limit / 16e6} MB as bits for odd numbers")
print(f"crossing out needs the {len(primes) - 1} odd primes up to {root:,}, one in {limit / 50_847_534:.1f} numbers is prime")
