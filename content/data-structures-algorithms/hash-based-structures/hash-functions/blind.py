# Keys that collide although the seed is secret, and what stops them. Run: python3 blind.py
import random
from hashes import SECRET, java, siphash, wyhash
random.seed(16)
seeds = [random.getrandbits(64) for _ in range(5)]

def java_seeded(text, seed):                       # Java's rule with a secret start instead of 0
    h = seed & 0xffffffff
    for letter in text: h = (31 * h + ord(letter)) & 0xffffffff
    return h
names = ["".join(p) for p in __import__("itertools").product(("Aa", "BB"), repeat=10)]
print(f"times 31, secret start      {len(names):,} names, different hashes:", [len({java_seeded(n, s) for n in names}) for s in seeds])

# wyhash multiplies (bytes 0-7 xor secret 1) by (bytes 8-15 xor seed). The first factor can be made 0.
keys = [SECRET[1].to_bytes(8, "little") + random.randbytes(8) + b"0123456789abcdef" for _ in range(1024)]
print(f"wyhash, secret seed only    {len(keys):,} keys,  different hashes:", [len({wyhash(k, s) for k in keys}) for s in seeds])
own = [[random.getrandbits(64) | 1 for _ in range(4)] for _ in seeds]
print(f"wyhash, secret constants    {len(keys):,} keys,  different hashes:", [len({wyhash(k, s, c) for k in keys}) for s, c in zip(seeds, own)])
print(f"wyhash, CONDOM 2            {len(keys):,} keys,  different hashes:", [len({wyhash(k, s, condom=2) for k in keys}) for s in seeds])
sip = [random.randbytes(16) for _ in seeds]
print(f"SipHash-1-3, secret key     {len(keys):,} keys,  different hashes:", [len({siphash(k, c) for k in keys}) for c in sip])
print("one of the keys:", keys[0].hex())
