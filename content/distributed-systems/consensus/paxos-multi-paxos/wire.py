# Numbers on the wire and on the disk. The first is from a real trace of Cassandra, the rest is this page's own format. Run: python3 wire.py
import struct, uuid, zlib
from datetime import datetime, timedelta, timezone

u = uuid.UUID("fb282190-685c-11e6-71a2-e0d2d098d5d6")            # "Promising ballot ..." in the trace
start = datetime(1582, 10, 15, tzinfo=timezone.utc)              # a time UUID counts steps of 100 ns from here
print("ballot of Cassandra:", u)
print(f"  time   {u.time:,} x 100 ns = {(start + timedelta(microseconds=u.time // 10)).strftime('%Y-%m-%d %H:%M:%S.%f')} UTC")
print(f"  the other 8 bytes: {u.bytes[8:].hex()}")


def ballot(attempt, server):                                     # the attempt decides, the server only breaks ties
    return attempt << 8 | server


a, b = ballot(1, 1), ballot(1, 2)
print(f"\nballot = attempt x 256 + server: P1's first {a} = {a:#06x}, P2's first {b} = {b:#06x}, P1's second {ballot(2, 1)} = {ballot(2, 1):#06x}")


def record(kind, slot, number, value=b""):
    body = struct.pack(">BQQH", kind, slot, number, len(value)) + value
    return struct.pack(">I", zlib.crc32(body)) + body


for name, r in [("promise ", record(1, 81, b)), ("accepted", record(2, 81, b, b"T1 ana -100.00"))]:
    print(f"\n{name} {len(r)} bytes:  {r[:4].hex(' ')} | {r[4:5].hex()} | {r[5:13].hex(' ')} | {r[13:21].hex(' ')} | {r[21:23].hex(' ')}"
          + (f" | {r[23:].hex(' ')}" if r[23:] else ""))
print("             checksum   kind  slot                      ballot                    length  value")
assert a < b < ballot(2, 1)
