# Two payloads byte by byte: python3 payload.py roaring | id
import datetime, struct, sys
def roaring(blocks):                                      # RoaringFormatSpec, lists only, no runs
    out = struct.pack("<II", 12346, len(blocks))          # cookie, number of blocks
    for key, low in blocks: out += struct.pack("<HH", key, len(low) - 1)
    at = len(out) + 4 * len(blocks)
    for key, low in blocks: out += struct.pack("<I", at); at += 2 * len(low)
    for key, low in blocks: out += struct.pack(f"<{len(low)}H", *low)
    return out
def date(ms): return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).isoformat(timespec="milliseconds")
if sys.argv[1] == "roaring":
    data = roaring([(0, [2, 4, 5, 7]), (1, [9])])
    for i in range(0, len(data), 8): print(f"{i:02x}  {data[i:i + 8].hex(' ')}")
    assert len(data) == 34
else:
    EPOCH = 1288834974657
    ms = int(datetime.datetime(2026, 12, 22, 12, tzinfo=datetime.timezone.utc).timestamp() * 1000)
    i = (ms - EPOCH) << 22 | 37 << 12 | 5
    for what, n in [("sent", i), ("as a double", int(float(i)))]:
        print(f"{what:12}{n}  {n:#018x}")
        print(f"            time {(n >> 22) + EPOCH} = {date((n >> 22) + EPOCH)}  machine {n >> 12 & 1023}  number {n & 4095}")
    print("doubles lie", (1 << i.bit_length() - 53), "apart here;", "2^53 was passed on", date(EPOCH + 2**31), "and 41 bits end on", date(EPOCH + 2**41))
    assert i == 2135344599659597829
