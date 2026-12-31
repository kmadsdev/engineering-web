"""Step 6: RSA with two-digit primes. A TOY: anybody can find 13 and 17."""
from step1 import gcd
from step2 import inverse
from step3 import power

p, q, e = 13, 17, 5
n, phi = p * q, (p - 1) * (q - 1)
assert gcd(e, phi) == 1
d = inverse(e, phi)
print(f"public: n = {n}, e = {e}    private: d = {d}")

for message in (100, 7, 0, 220):
    secret = power(message, e, n)
    print(f"{message:3} -> {secret:3} -> {power(secret, d, n):3}")
assert all(power(power(m, e, n), d, n) == m for m in range(n))
