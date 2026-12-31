"""Miller-Rabin in slow motion, and how often a random base is fooled. Run: python3 miller.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step1 import gcd
from step3 import power
from step4 import is_prime, is_witness

for n, a in ((101, 2), (561, 2), (561, 50)):
    odd, halvings = n - 1, 0
    while odd % 2 == 0:
        odd, halvings = odd // 2, halvings + 1
    row = [power(a, odd * 2 ** i, n) for i in range(halvings + 1)]
    print(f"n = {n}, base {a}: n - 1 = {odd} * 2^{halvings}, powers {row}, {'witness' if is_witness(a, n) else 'no witness'}")

fermat = [a for a in range(1, 561) if power(a, 560, 561) == 1]
strong = [a for a in range(1, 561) if not is_witness(a, 561)]
print(f"561: Fermat's test is fooled by {len(fermat)} of 560 bases, Miller-Rabin by {len(strong)}: {strong}")
worst = max((sum(not is_witness(a, n) for a in range(1, n)) / (n - 1), n) for n in range(9, 3000, 2) if not is_prime(n))
print(f"worst odd composite below 3,000: {worst[1]}, fooled by {worst[0]:.1%} of its bases")

limit, primes, fools2, strong2, strong23 = 2_000_000, 0, [], [], []
for n in range(3, limit, 2):
    if is_prime(n):
        primes += 1
    elif pow(2, n - 1, n) == 1:
        fools2.append(n)
        if not is_witness(2, n):
            strong2.append(n)
            if not is_witness(3, n):
                strong23.append(n)
print(f"odd numbers below {limit:,}: {primes:,} primes")
print(f"composite but passing Fermat with base 2: {len(fools2)}, the first {fools2[:3]}")
print(f"composite but passing Miller-Rabin with base 2: {len(strong2)}, the first {strong2[:3]}, with bases 2 and 3: {strong23}")
