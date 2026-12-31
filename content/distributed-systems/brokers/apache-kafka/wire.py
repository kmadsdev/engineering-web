# A Produce request (version 13) and its answer, byte by byte, built from ProduceRequest.json and ProduceResponse.json of Kafka 4.4.0.
import struct, uuid

TOPIC = uuid.UUID("6b1f0c52-1d5e-4a7b-9c3e-2f8a90d1e417")          # set. A cluster chooses it when the topic is created


def crc32c(data):
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = crc >> 1 ^ (0x82F63B78 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF


def uvarint(n):
    out = b""
    while n > 127:
        out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])


def varint(n):
    return uvarint(n * 2 if n >= 0 else -n * 2 - 1)


def murmur2(data):                                                 # Kafka's hash of a key (Utils.murmur2)
    m, mask, h = 0x5BD1E995, 0xFFFFFFFF, 0x9747B28C ^ len(data)
    for i in range(0, len(data) // 4 * 4, 4):
        k = int.from_bytes(data[i:i + 4], "little") * m & mask
        h = h * m & mask ^ (k ^ k >> 24) * m & mask
    rest = data[len(data) // 4 * 4:]
    if rest:
        h = (h ^ int.from_bytes(rest, "little")) * m & mask
    h = (h ^ h >> 13) * m & mask
    return h ^ h >> 15


def record(delta_ms, i, key, value):
    body = b"\0" + varint(delta_ms) + varint(i) + varint(len(key)) + key + varint(len(value)) + value + varint(0)
    return varint(len(body)) + body


def batch(records, at, producer=4711, epoch=0, sequence=0):
    n = len(records)
    inside = struct.pack(">hiqqqhii", 0, n - 1, at, at + n - 1, producer, epoch, sequence, n) + b"".join(records)
    return struct.pack(">qiibI", 0, 9 + len(inside), -1, 2, crc32c(inside)) + inside


key = next(f"c{i}".encode() for i in range(42, 999) if (murmur2(f"c{i}".encode()) & 0x7FFFFFFF) % 64 == 17)
AT = 1797811230000                                                 # Monday, December 21, 2026, 00:00:30 UTC
data = batch([record(0, 0, key, b'{"page":"/checkout"}')], AT)
fields = [("api key 0 = Produce", b"\0\0"), ("version 13", b"\0\x0d"), ("correlation id 7", struct.pack(">i", 7)),
          ("client id, 11 letters", struct.pack(">h", 11) + b"collector-3"), ("no tags", b"\0"),
          ("no transaction", b"\0"), ("acks -1 = all", struct.pack(">h", -1)), ("timeout 30,000 ms", struct.pack(">i", 30000)),
          ("1 topic (1 + 1)", b"\x02"), ("topic id", TOPIC.bytes), ("1 partition (1 + 1)", b"\x02"),
          ("partition 17", struct.pack(">i", 17)), (f"{len(data)} bytes of records (+ 1)", uvarint(len(data) + 1)),
          ("the batch", data), ("no tags, 3 levels", b"\0\0\0")]
request = b"".join(raw for _, raw in fields)
answer = [("correlation id 7", struct.pack(">i", 7)), ("no tags", b"\0"), ("1 topic (1 + 1)", b"\x02"), ("topic id", TOPIC.bytes),
          ("1 partition (1 + 1)", b"\x02"), ("partition 17", struct.pack(">i", 17)), ("error 0", b"\0\0"),
          ("base offset 5,440", struct.pack(">q", 5440)), ("append time -1: not set", struct.pack(">q", -1)),
          ("log starts at 0", struct.pack(">q", 0)), ("no record errors (0 + 1)", b"\x01"), ("no error message", b"\0"),
          ("no tags, 2 levels", b"\0\0"), ("throttle 0 ms", struct.pack(">i", 0)), ("no tags", b"\0")]


def show(title, parts):
    size = sum(len(raw) for _, raw in parts)
    print(f"{title}: length {struct.pack('>i', size).hex(' ')} = {size} bytes")
    at = 0
    for name, raw in parts:
        text = raw.hex(" ") if len(raw) <= 16 else raw[:12].hex(" ") + f" ... {len(raw)} bytes"
        print(f"  {at:3}  {name:26} {text}")
        at += len(raw)


if __name__ == "__main__":
    assert crc32c(b"123456789") == 0xE3069283                      # the check value of CRC-32C
    print("key", key.decode(), "-> partition", (murmur2(key) & 0x7FFFFFFF) % 64)
    show("request", fields)
    show("answer", answer)
    print("in the file of broker 6 only the first 8 and the 4 bytes of the epoch are new:")
    print("  sent    ", data[:21].hex(" "))
    stored = struct.pack(">q", 5440) + data[8:12] + struct.pack(">i", 7) + data[16:]
    print("  stored  ", stored[:21].hex(" "))
    assert crc32c(stored[21:]) == struct.unpack(">I", stored[17:21])[0]
