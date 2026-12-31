# Answer 3: a stranger who knows the hash looks for wrong answers at home. The cure is a secret in the hash.
import hashlib
import os

from step2 import Bloom


class Secret(Bloom):
    secret = os.urandom(16)

    def places(self, key):
        d = hashlib.blake2b(key.encode(), digest_size=16, key=self.secret).digest()
        a, b = int.from_bytes(d[:8], "big"), int.from_bytes(d[8:], "big") | 1
        return [(a + i * b) % self.bits for i in range(self.hashes)]


open_filter, closed = Bloom(5_000, 0.01), Secret(5_000, 0.01)
for i in range(5_000):
    open_filter.add(f"record {i}")
    closed.add(f"record {i}")

found, tries = [], 0
while len(found) < 1_000:                    # needs the bits and the hash, but not the server
    tries += 1
    if f"bot {tries}" in open_filter:
        found.append(f"bot {tries}")
passed = sum(k in closed for k in found)
print(f"{tries / 1000:.0f} tries for each wrong yes")
print("the 1,000 found keys pass the open filter:", sum(k in open_filter for k in found))
print("they pass the filter with a secret:       ", "fewer than 40" if passed < 40 else passed)
