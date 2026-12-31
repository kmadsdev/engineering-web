# 50,000 keys into 65,536 buckets: how many buckets are used, and how long is the longest list? Run: python3 spread.py
from collections import Counter
from hashes import M, PHI, KEY, finish, fnv1a, le, siphash, wyhash
N, BITS = 50_000, 16
low = lambda h: h & (1 << BITS) - 1
RULES = {"key itself, low bits": lambda x: low(x), "times PHI, low bits": lambda x: low(x * PHI & M), "times PHI, high bits": lambda x: (x * PHI & M) >> 64 - BITS,
         "fnv1a, low bits": lambda x: low(fnv1a(le(x))), "finish, low bits": lambda x: low(finish(x)), "siphash-1-3, low bits": lambda x: low(siphash(le(x), KEY))}
inverse = pow(PHI, -1, 2**64)
KEYS = {"1, 2, 3 ...": range(1, N + 1), "every 1,024th": range(0, 1024 * N, 1024), "one per ms << 22": [509105825343 + i << 22 for i in range(N)],
        "chosen for PHI": [i * inverse & M for i in range(N)]}
m = 1 << BITS
expected = m * (1 - (1 - 1 / m) ** N)
if __name__ == "__main__":
    print(f"by chance {expected:,.0f} buckets would be used")
    print(f"{'buckets used / longest list':24}" + "".join(f"{k:>19}" for k in KEYS))
    for name, rule in RULES.items():
        print(f"{name:24}" + "".join(f"{len(c):>11,} /{max(c.values()):>6,}" for c in (Counter(map(rule, ks)) for ks in KEYS.values())))
    p = [h for h in map(finish, range(16 * N)) if h & 15 == 3]
    print(f"bits used twice: server 3 of 16 (low 4 bits) got {len(p):,} keys. Low 16 bits fill {len({low(h) for h in p}):,} buckets, high 16 bits {len({h >> 48 for h in p}):,}")
