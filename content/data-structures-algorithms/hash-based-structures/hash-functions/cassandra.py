# MurmurHash3 x64 128 for keys under 16 bytes, right and as Cassandra computes it. Run: python3 cassandra.py
from hashes import M, finish, rot
C1, C2 = 0x87c37b91114253d5, 0x4cf5ad432745937f
def murmur3(key, signed):                          # signed: a byte above 127 becomes a negative number, as in Java
    k1 = k2 = 0
    for i, byte in enumerate(key):
        value = byte - 256 if signed and byte > 127 else byte
        if i < 8: k1 ^= value << 8 * i & M
        else: k2 ^= value << 8 * (i - 8) & M
    h2 = rot(k2 * C2 & M, 33) * C1 & M ^ len(key)
    h1 = rot(k1 * C1 & M, 31) * C2 & M ^ len(key)
    h1 = h1 + h2 & M; h2 = h2 + h1 & M
    h1, h2 = finish(h1), finish(h2)
    return h1 + h2 & M                             # the first 64 of 128 bits: Cassandra's token
if __name__ == "__main__":
    assert murmur3(b"hello", False) == 0xcbd8a7b341bd9b02     # published value
    for name in ("Anna", "Zoë"):
        data = name.encode("utf-8")
        a, b = murmur3(data, False), murmur3(data, True)
        print(f"{name:5} {data.hex(' '):12} MurmurHash3 {a:016x}   Cassandra {b:016x}   {'same' if a == b else 'different'}")
