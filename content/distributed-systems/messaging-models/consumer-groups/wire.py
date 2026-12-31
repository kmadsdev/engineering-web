# The bytes of three messages and one record, built from Kafka's schema files (tag 4.4.0). Run: python3 wire.py
import struct
GROUP, TOPIC = "billing", "orders"
LORCAN = "billing-3-9b1c0c5e-6f0e-4a53-8d0e-2f6d1a7c4e10"           # client.id and a UUID: the member's name

def varint(n):
    out = b""
    while n > 127: out += bytes([n & 127 | 128]); n >>= 7
    return out + bytes([n])
compact = lambda s: b"\0" if s is None else varint(len(s) + 1) + s.encode()    # length + 1, 0 means null
i16, i32, i64 = (lambda n: struct.pack(">h", n)), (lambda n: struct.pack(">i", n)), (lambda n: struct.pack(">q", n))
short = lambda s: i16(len(s)) + s.encode()
END = b"\0"                                                          # no tagged fields

def dump(title, parts):
    data = b"".join(b for _, b in parts)
    print(f"{title}, {len(data)} bytes")
    for name, b in parts:
        h = b.hex(" ")
        print(f"  {h if len(b) <= 16 else h[:29] + ' .. ' + h[-11:]:<48} {name}")
    return data

header = lambda key, version, number: [("api key", i16(key)), ("version", i16(version)), ("correlation id", i32(number)),
                                       ("client id", short("billing-3")), ("no tags", END)]
beat = dump("Heartbeat request", header(12, 4, 977) + [("group", compact(GROUP)), ("generation 6", i32(6)),
            ("member id", compact(LORCAN)), ("no group.instance.id", compact(None)), ("no tags", END)])
answer = lambda number, code: [("correlation id", i32(number)), ("no tags", END), ("throttle time", i32(0)),
                               (f"error {code}", i16(code)), ("no tags", END)]
dump("its answer", answer(977, 25))
commit = dump("OffsetCommit request", header(8, 9, 978) + [("group", compact(GROUP)), ("generation 6", i32(6)),
     ("member id", compact(LORCAN)), ("no group.instance.id", compact(None)), ("1 topic", varint(2)), ("topic", compact(TOPIC)),
     ("1 partition", varint(2)), ("partition 8", i32(8)), ("next offset 8,025", i64(8_025)), ("leader epoch 3", i32(3)),
     ("metadata, empty", compact("")), ("no tags, three times", END * 3)])
dump("its answer", [("correlation id", i32(978)), ("no tags", END), ("throttle time", i32(0)), ("1 topic", varint(2)),
     ("topic", compact(TOPIC)), ("1 partition", varint(2)), ("partition 8", i32(8)), ("error 25", i16(25)), ("no tags, three times", END * 3)])

java_hash = 0
for c in GROUP: java_hash = (31 * java_hash + ord(c)) & 0xFFFFFFFF
if java_hash >= 1 << 31: java_hash -= 1 << 32
print(f'"{GROUP}".hashCode() = {java_hash:,}, so the group lives in partition {abs(java_hash) % 50} of __consumer_offsets')
key = dump("record key", [("type 1: a commit", i16(1)), ("group", short(GROUP)), ("topic", short(TOPIC)), ("partition 8", i32(8))])
topic_id = bytes.fromhex("5d1f0a3c7e2b4c68912fd4a1b07c3e55")
value = dump("record value", [("version 4", i16(4)), ("next offset 8,015", i64(8_015)), ("leader epoch 3", i32(3)),
     ("metadata, empty", compact("")), ("commit time, Unix ms", i64(1_798_052_399_400)), ("1 tag: number 0, 16 bytes", b"\1\0\x10"), ("topic id", topic_id)])
