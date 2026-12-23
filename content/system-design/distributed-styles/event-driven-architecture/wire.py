# OrderPlaced as Kafka stores it: one record in a batch, format 2, built by hand. Run: python3 wire.py
import struct
from shop_math import event, pack

def varint(n):                             # zigzag, then 7 bits per byte: small numbers are short
    n, out = (n << 1) ^ (n >> 63), b""
    while n > 127:
        out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])

def crc32c(data):
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = crc >> 1 ^ (0x82F63B78 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF
assert crc32c(b"123456789") == 0xE3069283  # the known test value of this checksum

field = lambda b: varint(len(b)) + b
key, value = b"8412907", pack(event)
header = (b"content-type", b"application/cloudevents+json")
body = [("attributes, time and number inside the batch", b"\0" + varint(0) + varint(0)), ("length and key", field(key)),
        ("length and event", field(value)), ("one header: content-type", varint(1) + field(header[0]) + field(header[1]))]
record = b"".join(b for _, b in body)
length = varint(len(record))
OFFSET, MS = 525310, 1797452043200         # number in this part of the log, 2026-12-16 20:14:03.2 UTC
after_crc = struct.pack(">hiqqqhii", 0, 0, MS, MS, -1, -1, -1, 1) + length + record
crc = struct.pack(">I", crc32c(after_crc))
batch = struct.pack(">qiib", OFFSET, 4 + 1 + 4 + len(after_crc), 0, 2) + crc + after_crc

def show(name, b, most=8):
    print(f"{len(b):>4}  {name:<48}{b[:most].hex(' ')}{' ...' if len(b) > most else ''}")

print("bytes what")
show("number of the event (offset)", batch[:8])
show("length, epoch, format 2", batch[8:17], 9)
show("checksum of all that follows", crc)
show("flags, times, producer, count", after_crc[:40])
show("length of the record", length)
for name, b in body:
    show(name, b)
print(f"{len(batch):>4}  in all, {len(batch) - len(value)} more than the event")
assert len(batch) == 61 + len(length) + len(record)

text = lambda s: struct.pack(">h", len(s)) + s
mark_key = struct.pack(">h", 1) + text(b"warehouse") + text(b"orders") + struct.pack(">i", 5)
TOPIC_ID = bytes.fromhex("5f0c7be2914d4c38a6d17be40f92c35a")               # Kafka gives each topic such a number, this one is invented
mark = struct.pack(">hqi", 4, OFFSET + 1, 0) + b"\x01" + struct.pack(">q", MS) + b"\x01\x00\x10" + TOPIC_ID      # empty note, then one extra field: tag 0, 16 bytes
assert (len(mark_key), len(mark)) == (25, 42)
print("\nthe bookmark of warehouse in part 5 of the log")
show("key: kind of entry, reader, topic, part", mark_key)
show("value: version, next, epoch, note, time, topic", mark, 10)
