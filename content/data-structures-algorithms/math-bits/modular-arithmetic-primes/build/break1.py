"""Break it, 1: a prime test that believes in Fermat alone."""
from step3 import power
from step4 import is_prime

def looks_prime(n, bases):
    return n > 1 and all(n == a or power(a, n - 1, n) == 1 for a in bases if n % a)

for bases in ((2,), (2, 3, 5, 7), tuple(p for p in range(2, 100) if is_prime(p))):
    wrong = [n for n in range(2, 100_000) if looks_prime(n, bases) and not is_prime(n) and all(n % a for a in bases)]
    print(f"{len(bases):2} bases: {len(wrong):2} composites below 100,000 pass, the first {wrong[:3]}")
print("561 against base 2, 5, 7:", looks_prime(561, (2, 5, 7)), "  561 =", " * ".join(str(p) for p in range(2, 561) if 561 % p == 0 and is_prime(p)))
