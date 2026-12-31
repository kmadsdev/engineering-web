# Step 2: a filter of any size. You say how many keys will come and which error you accept.
import hashlib
import math


class Bloom:
    def __init__(self, keys, error):
        if keys < 1 or not 0 < error < 1:
            raise ValueError("needs at least one key and an error between 0 and 1")
        self.bits = math.ceil(keys * math.log(1 / error) / math.log(2) ** 2)
        self.hashes = max(1, round(self.bits / keys * math.log(2)))
        self.data = bytearray((self.bits + 7) // 8)

    def places(self, key):
        d = hashlib.blake2b(key.encode(), digest_size=16).digest()
        a, b = int.from_bytes(d[:8], "big"), int.from_bytes(d[8:], "big") | 1
        return [(a + i * b) % self.bits for i in range(self.hashes)]     # two hashes make all places

    def add(self, key):
        for p in self.places(key):
            self.data[p >> 3] |= 1 << (p & 7)

    def __contains__(self, key):
        return all(self.data[p >> 3] >> (p & 7) & 1 for p in self.places(key))


if __name__ == "__main__":
    cellar = Bloom(keys=20_000, error=0.01)
    print(f"{cellar.bits:,} bits = {len(cellar.data):,} bytes, {cellar.hashes} hashes")
    for i in range(20_000):
        cellar.add(f"record {i}")
    denied = sum(f"record {i}" not in cellar for i in range(20_000))
    wrong = sum(f"stranger {i}" in cellar for i in range(200_000))
    print(f"asked for  20,000 records that are there: {denied} denied")
    print(f"asked for 200,000 that aren't:            {wrong:,} wrong yes = {wrong / 2000:.2f} %")
    assert denied == 0
