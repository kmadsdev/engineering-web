# The partition of the same cart in two Kafka clients, both with their defaults. Run: python3 two_clients.py
import zlib

def murmur2(data):                          # Utils.murmur2 of Apache Kafka, used by the Java producer
    M, mask = 0x5BD1E995, 0xFFFFFFFF
    h, whole = 0x9747B28C ^ len(data), len(data) // 4 * 4
    for i in range(0, whole, 4):
        k = int.from_bytes(data[i:i + 4], "little") * M & mask
        h = (h * M & mask) ^ ((k ^ k >> 24) * M & mask)
    if len(data) > whole:
        h = (h ^ int.from_bytes(data[whole:], "little")) * M & mask
    h = (h ^ h >> 13) * M & mask
    return h ^ h >> 15

assert murmur2(b"foobar") == -790332482 & 0xFFFFFFFF
java = lambda key: (murmur2(key) & 0x7FFFFFFF) % 64
librdkafka = lambda key: zlib.crc32(key) % 64
for key in b"cart:42", b"cart:43", b"cart:44":
    print(f"{key.decode()}: Java partition {java(key):2}, librdkafka partition {librdkafka(key):2}")
keys = [b"cart:%d" % i for i in range(100_000)]
same = sum(java(k) == librdkafka(k) for k in keys)
print(f"the same partition in both: {same} of 100,000. By pure chance: {100_000 / 64:.0f}")
signed = lambda key: murmur2(key) - (murmur2(key) >> 31 << 32)     # as Java sees it: the first bit is the sign
other = sum(abs(signed(k)) % 64 != java(k) for k in keys)
print(f"absolute value instead of a cleared sign bit: another partition for {other} of 100,000")
