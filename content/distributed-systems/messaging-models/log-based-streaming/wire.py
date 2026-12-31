# Click 5,000,000 as bytes in the log, and the request that saves a bookmark behind it. Run: python3 wire.py
# Formats: Kafka 4.4, record batch version 2, OffsetCommitRequest version 9. Every byte is made here, none was recorded.
import struct

def varint(n):                                             # small numbers get one byte. Zigzag: 0, -1, 1, -2 become 0, 1, 2, 3
    n = (n << 1) ^ (n >> 63)
    out = bytearray()
    while n > 127:
        out.append(n & 127 | 128)
        n >>= 7
    return bytes(out + bytes([n]))

def crc32c(data):
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = crc >> 1 ^ (0x82F63B78 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF

def record(offset_delta, ms, key, value):
    body = bytes([0]) + varint(ms) + varint(offset_delta) + varint(len(key)) + key + varint(len(value)) + value + varint(0)
    return varint(len(body)) + body

def batch(base, first_ms, clicks):                         # clicks: (ms after the first, key, value)
    records = b"".join(record(i, *c) for i, c in enumerate(clicks))
    tail = struct.pack(">hiqqqhii", 0, len(clicks) - 1, first_ms, first_ms + clicks[-1][0], -1, -1, -1, len(clicks)) + records
    return struct.pack(">qiib", base, 4 + 1 + 4 + len(tail), 3, 2) + struct.pack(">I", crc32c(tail)) + tail

def compact(text):                                         # length + 1 in front of the text
    return bytes([len(text) + 1]) + text.encode()

def commit(group, member, epoch, topic, partition, offset, leader_epoch, number):
    head = struct.pack(">hhi", 8, 9, number) + struct.pack(">h", len("fraud-1")) + b"fraud-1" + b"\0"
    part = struct.pack(">iqi", partition, offset, leader_epoch) + compact("") + b"\0"
    body = compact(group) + struct.pack(">i", epoch) + compact(member) + b"\0" + bytes([2]) + compact(topic) + bytes([2]) + part + b"\0" + b"\0"
    return struct.pack(">i", len(head + body)) + head + body

def show(name, data, width=20):
    print(name, "(%d bytes)" % len(data))
    for i in range(0, len(data), width):
        print("  %3d  %s" % (i, data[i:i + width].hex(" ")))

if __name__ == "__main__":
    assert crc32c(b"123456789") == 0xE3069283               # the check value of CRC-32C
    monday = 1_798_416_000_000                              # Monday, 28 December 2026, 00:00:00 UTC, in ms
    clicks = [(0, b"c42", b"/cart"), (6, b"c17", b"/lamp"), (11, b"c42", b"/checkout")]
    data = batch(4_999_998, monday + 27_648_000 - 11, clicks)
    show("batch with the clicks 4,999,998 to 5,000,000", data)
    last = record(2, *clicks[2])
    show("its last record, click 5,000,000", last)
    assert data.endswith(last)
    request = commit("fraud", "m1", 7, "clicks", 12, 5_000_001, 3, 41)
    show("the bookmark of fraud: next is 5,000,001", request)
    print("the bookmark itself:", struct.pack(">q", 5_000_001).hex(" "), "at byte", request.index(struct.pack(">q", 5_000_001)))
