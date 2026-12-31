# Cassandra's two answers from a side without a majority, byte by byte (native protocol v5). Run: python3 wire.py
import struct

QUORUM, ERROR, UNAVAILABLE, WRITE_TIMEOUT = 0x0004, 0x00, 0x1000, 0x1100


def string(s):
    return struct.pack(">H", len(s)) + s.encode()


def envelope(stream, body):                     # version, flags, stream, opcode, length
    return struct.pack(">BBhBi", 0x85, 0, stream, ERROR, len(body)) + body


def dump(title, data):
    print(f"{title}, {len(data)} bytes")
    for i in range(0, len(data), 16):
        part = data[i:i + 16]
        print(f"{i:04x}  {part.hex(' '):47}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in part)}")


def read(data):
    version, flags, stream, opcode, length = struct.unpack_from(">BBhBi", data)
    assert version == 0x85 and opcode == ERROR and length == len(data) - 9
    code, n = struct.unpack_from(">iH", data, 9)
    text, at = data[15:15 + n].decode(), 15 + n
    level, a, b = struct.unpack_from(">Hii", data, at)
    rest = data[at + 10:]
    return code, text, level, a, b, rest[2:].decode() if rest else ""


gone = envelope(7, struct.pack(">i", UNAVAILABLE) + string("Cannot achieve consistency level QUORUM")
                + struct.pack(">Hii", QUORUM, 3, 2))
late = envelope(7, struct.pack(">i", WRITE_TIMEOUT) + string("Operation timed out - received only 2 responses.")
                + struct.pack(">Hii", QUORUM, 2, 3) + string("SIMPLE"))
dump("Unavailable", gone)
print("read back: code 0x%04x, '%s', level %d, required %d, alive %d%s\n" % read(gone))
dump("Write timeout", late)
print("read back: code 0x%04x, '%s', level %d, received %d, block for %d, %s" % read(late))
assert len(gone) == 9 + 4 + 2 + 39 + 2 + 4 + 4 == 64
