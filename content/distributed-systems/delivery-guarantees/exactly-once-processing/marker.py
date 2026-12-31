"""The bytes at the end of a Kafka transaction, built by the rules of the 4.4 format, and two readers of the same log.
Run: python3 marker.py. Nothing here was captured from a broker. The checksum is CRC-32C, tested with its known value."""
import struct

def crc32c(data):
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = crc >> 1 ^ (0x82F63B78 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF
assert crc32c(b"123456789") == 0xE3069283

def varint(n):
    n, out = (n << 1) ^ (n >> 63), b""
    while n > 127:
        out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])

def record(delta, key, value):
    body = b"\0" + varint(0) + varint(delta) + varint(len(key)) + key + varint(len(value)) + value + varint(0)
    return varint(len(body)) + body

def batch(offset, attributes, producer, epoch, sequence, records, leader_epoch=5, ms=1_798_624_811_600):
    body = b"".join(record(i, k, v) for i, (k, v) in enumerate(records))
    tail = struct.pack(">hiqqqhii", attributes, len(records) - 1, ms, ms, producer, epoch, sequence, len(records)) + body
    return struct.pack(">qiib", offset, 4 + 1 + 4 + len(tail), leader_epoch, 2) + struct.pack(">I", crc32c(tail)) + tail

TX, CONTROL, ABORT, COMMIT = 0x10, 0x20, 0, 1
def marker(offset, kind, producer, epoch):
    return batch(offset, TX | CONTROL, producer, epoch, -1, [(struct.pack(">hh", 0, kind), struct.pack(">hi", 0, 12))])

def read(log, committed_only):
    """What poll() returns. A real broker sends the list of aborted transactions along, here it's found by looking ahead."""
    end = lambda at, producer: next((kind for o, p, _, kind, _ in log if o > at and p == producer and kind is not None), None)
    stable = next((o for o, p, _, kind, _ in log if kind is None and end(o, p) is None), len(log))   # first open transaction
    return [text for o, p, _, kind, text in log if kind is None and
            (not committed_only or o < stable and end(o, p) == COMMIT)], stable

if __name__ == "__main__":
    m = marker(4, COMMIT, producer=233, epoch=8)
    assert len(m) == 78
    fields = [("baseOffset", 8), ("batchLength", 4), ("partitionLeaderEpoch", 4), ("magic", 1), ("crc", 4), ("attributes", 2),
              ("lastOffsetDelta", 4), ("baseTimestamp", 8), ("maxTimestamp", 8), ("producerId", 8), ("producerEpoch", 2),
              ("baseSequence", 4), ("recordsCount", 4), ("record: length, attributes, deltas", 4), ("key length", 1),
              ("key: version 0, type 1 = COMMIT", 4), ("value length", 1), ("value: version 0, coordinatorEpoch", 6), ("headers", 1)]
    assert sum(n for _, n in fields) == len(m)
    at = 0
    for name, n in fields:
        print(f"{at:3}  {m[at:at + n].hex(' '):24} {name}")
        at += n
    # offset, producer, epoch, marker or None, text. Producer 233 commits, 234 aborts, 235 is still open
    log = [(0, 233, 7, None, "Alder 50.10"), (1, 234, 3, None, "Birch 0.90"), (2, 233, 7, None, "Cedar 12.40"), (3, 234, 4, ABORT, ""),
           (4, 233, 8, COMMIT, ""), (5, 235, 1, None, "Dale 3.20"), (6, 233, 8, None, "Elm 7.00"), (7, 233, 9, COMMIT, "")]
    for only in (False, True):
        got, stable = read(log, only)
        print(f"{'read_committed' if only else 'read_uncommitted'}: {got}" + (f", stops before offset {stable}" if only else ""))
