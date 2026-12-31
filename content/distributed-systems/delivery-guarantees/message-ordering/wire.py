# The batch with "paid" as Kafka stores it, and the broker's answer to a number that's too high. Run: python3 wire.py
import json, struct

def crc32c(data):
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = crc >> 1 ^ (0x82F63B78 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF

def varint(n):                                         # zigzag, seven bits per byte
    n, out = n << 1 ^ n >> 63, bytearray()
    while n > 127:
        out.append(n & 127 | 128)
        n >>= 7
    return bytes(out) + bytes([n])

def record(key, value):
    body = b"\0" + varint(0) + varint(0) + varint(len(key)) + key + varint(len(value)) + value + varint(0)
    return varint(len(body)) + body

FIELDS = [("baseOffset", 8), ("batchLength", 4), ("partitionLeaderEpoch", 4), ("magic", 1), ("crc", 4), ("attributes", 2),
          ("lastOffsetDelta", 4), ("baseTimestamp", 8), ("maxTimestamp", 8), ("producerId", 8), ("producerEpoch", 2),
          ("baseSequence", 4), ("recordsCount", 4)]

def batch(offset, sequence, event, when=1795770900000, producer=4000, epoch=0):
    value = json.dumps(event, separators=(",", ":")).encode()
    tail = struct.pack(">hiqqqhii", 0, 0, when, when, producer, epoch, sequence, 1) + record(str(event["order"]).encode(), value)
    return struct.pack(">qiibI", offset, 9 + len(tail), 7, 2, crc32c(tail)) + tail

if __name__ == "__main__":
    assert crc32c(b"123456789") == 0xE3069283          # the test value of this checksum
    paid = batch(4311, 1, {"order": 7001, "version": 2, "status": "paid"})
    at = 0
    for name, size in FIELDS:
        raw = paid[at:at + size]
        print(f"{at:>3}  {name:<21} {raw.hex(' '):<24} {int.from_bytes(raw, 'big'):>13}")
        at += size
    print(f"{at:>3}  the record, {len(paid) - at} bytes")
    print(f"{len(paid)} bytes in all, 14 of them for the order: 8 + 2 + 4")
    answer = struct.pack(">ihqqq", 2, 45, -1, -1, 0)
    print("answer for one partition:", answer[:14].hex(" "), "...")
