"""Step 4: is it prime? Proven for every number below 318665857834031151167461."""
from step3 import power

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def is_witness(a, n):
    """True if a proves that the odd number n is composite."""
    odd, halvings = n - 1, 0
    while odd % 2 == 0:
        odd, halvings = odd // 2, halvings + 1
    x = power(a, odd, n)
    if x in (1, n - 1):
        return False
    for _ in range(halvings - 1):
        x = x * x % n
        if x == n - 1:
            return False
    return True

def is_prime(n):
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    if n >= 318665857834031151167461:
        raise ValueError("too large: these 12 bases are proven only below 3.18 * 10^23")
    return not any(is_witness(a, n) for a in BASES)

if __name__ == "__main__":
    print("primes below 1,000,000:", sum(map(is_prime, range(1_000_000))))
    for n in (561, 1_000_000_007, 3825123056546413051, 2**64 - 59, 2**64 - 57):
        found = [a for a in BASES if n % a and is_witness(a, n)]
        print(f"{n}: {'prime' if is_prime(n) else 'composite'}, witnesses {found or 'none'}")
