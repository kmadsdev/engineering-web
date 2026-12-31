# How often does output bit j change when input bit i is flipped? 64 x 64 shares. Run: python3 avalanche.py
import random
from hashes import M, PHI, KEY, finish, fnv1a, le, siphash, wyhash
KEYS = 1000
RULES = {"identity": lambda x: x, "times PHI": lambda x: x * PHI & M, "fnv1a": lambda x: fnv1a(le(x)), "finish": finish,
         "wyhash": lambda x: wyhash(le(x)), "siphash-1-3": lambda x: siphash(le(x), KEY)}
def matrix(rule):
    random.seed(1); cell = [[0] * 64 for _ in range(64)]
    for _ in range(KEYS):
        x = random.getrandbits(64); h = rule(x)
        for i in range(64):
            d = h ^ rule(x ^ 1 << i)
            for j in range(64): cell[i][j] += d >> j & 1
    return [[v / KEYS for v in row] for row in cell]
if __name__ == "__main__":
    print("8-byte keys, 64 x 64 = 4,096 pairs of input bit and output bit")
    for name, rule in RULES.items():
        m = matrix(rule); flat = [v for row in m for v in row]
        print(f"{name:12} mean {sum(flat)/64:5.1f} of 64 bits   never moves {flat.count(0):5,}   lowest {min(flat):.2f}   highest {max(flat):.2f}")
