# Exercise 4: remember 4,000 seen posts in less than 5 KB. Run: python3 answer4.py
import hashlib, math
N, WRONG = 4_000, 0.01
BITS = math.ceil(-N * math.log(WRONG) / math.log(2) ** 2)
HASHES = round(BITS / N * math.log(2))
field = bytearray(BITS // 8 + 1)

def places(pid):                                     # seven places for each number, always the same seven
    h = hashlib.blake2b(pid.to_bytes(8, "big"), digest_size=16).digest()
    a, b = int.from_bytes(h[:8], "big"), int.from_bytes(h[8:], "big") | 1
    return [(a + i * b) % BITS for i in range(HASHES)]

def add(pid):
    for p in places(pid): field[p >> 3] |= 1 << (p & 7)
def seen(pid): return all(field[p >> 3] >> (p & 7) & 1 for p in places(pid))

for pid in range(N): add(pid)
assert all(seen(pid) for pid in range(N))            # it never forgets one that was shown
wrong = sum(seen(pid) for pid in range(N, N + 100_000))
print(f"{len(field):,} bytes, {HASHES} places per number")
print(f"of 100,000 new posts {wrong:,} are hidden by mistake")
