# Reads the file in which PostgreSQL 17 keeps a prepared transaction (pg_twophase/...), byte by byte.
# Run: python3 state_file.py          t1.txt holds the bytes in hex, written by `python3 prepared.py save`
import datetime, struct, sys

data = bytes.fromhex(open(sys.argv[1] if len(sys.argv) > 1 else "t1.txt").read())

def crc32c(b):
    c = 0xFFFFFFFF
    for x in b:
        c ^= x
        for _ in range(8):
            c = c >> 1 ^ (0x82F63B78 if c & 1 else 0)
    return c ^ 0xFFFFFFFF

pad = lambda n: (n + 7) // 8 * 8
for i in range(0, 80, 16):
    print(f"{i:4}  {data[i:i+16].hex(' ', 4)}")
head = struct.unpack_from("<IIIIqIiiiiii?xHQq", data)
magic, size, xid, database, at, owner, subs, crels, arels, cstats, astats, messages, init, gidlen, *_ = head
gid = data[72:72 + gidlen - 1].decode()
assert magic == 0x57F94534 and size == len(data) and crc32c(data[:-4]) == struct.unpack("<I", data[-4:])[0]
when = datetime.datetime(2000, 1, 1) + datetime.timedelta(microseconds=at)
print(f"magic {magic:#x}, {size} bytes, transaction {xid}, database {database}, prepared {when:%Y-%m-%d %H:%M:%S} UTC")
print(f"identifier {gid!r} ({gidlen} bytes with its zero), checksum {data[-4:].hex()} is right\n")
i = 72 + pad(gidlen)
modes = {3: "RowExclusiveLock", 7: "ExclusiveLock"}
while True:
    length, kind, info = struct.unpack_from("<IBxH", data, i)
    body = data[i + 8:i + 8 + length]
    if kind == 0:
        print(f"{i:4}  end")
        break
    if kind == 1:
        a, b, _, _, what, _, mode = struct.unpack("<IIIHBBI", body)
        print(f"{i:4}  lock on " + (f"relation {b}" if what == 0 else f"transaction {a}" if what == 5 else f"kind {what} {a}") + f": {modes.get(mode, mode)}")
    if kind == 2:
        inserted, updated, deleted = struct.unpack_from("<qqq", body)
        print(f"{i:4}  statistics: {inserted} rows inserted, {updated} updated, {deleted} deleted")
    i += 8 + pad(length)
