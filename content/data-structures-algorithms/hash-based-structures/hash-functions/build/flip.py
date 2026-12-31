# Step 4: flip one bit of the key and count how many bits of the hash change. Run: python3 flip.py
import random
from fnv import fnv1a, finish

def test(rule, size=8, keys=2000):
    random.seed(1)                      # the same keys at every run
    changed = [0] * (8 * size)          # one counter for each bit of the key
    for _ in range(keys):
        key = random.randbytes(size)
        before = rule(key)
        for bit in range(8 * size):
            other = bytearray(key)
            other[bit // 8] ^= 1 << bit % 8
            changed[bit] += bin(before ^ rule(bytes(other))).count("1")
    return [c / keys for c in changed]

if __name__ == "__main__":
    for title, rule in (("fnv1a", fnv1a), ("fnv1a + finish", lambda key: finish(fnv1a(key)))):
        mean = test(rule)
        print(f"{title:15} of 64 bits change: first byte {min(mean[:8]):4.1f} to {max(mean[:8]):4.1f}"
              f"   last byte {min(mean[-8:]):4.1f} to {max(mean[-8:]):4.1f}")
