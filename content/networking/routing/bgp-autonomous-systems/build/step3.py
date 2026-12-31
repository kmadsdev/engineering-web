# Step 3: the real bytes. Build an UPDATE, take it apart, and refuse what's broken.
# Run: python3 step3.py, or with your own bytes: python3 step3.py ffff...
import struct, sys

NAMES = {1: "ORIGIN", 2: "AS_PATH", 3: "NEXT_HOP", 4: "MED", 5: "LOCAL_PREF", 8: "COMMUNITIES"}
FLAGS = {1: 0x40, 2: 0x40, 3: 0x40, 4: 0x80, 5: 0x40, 8: 0xC0}  # 0x80 optional, 0x40 passed on
SIZE = {1: 1, 3: 4, 4: 4, 5: 4}

def dotted(raw):
    return ".".join(map(str, raw))

def pack_prefix(prefix):                                    # 203.0.113.0/24 -> 18 cb 00 71
    address, length = prefix.split("/")
    return bytes([int(length)]) + bytes(map(int, address.split(".")))[:(int(length) + 7) // 8]

def attribute(kind, value):
    return bytes([FLAGS[kind], kind, len(value)]) + value

def build(prefix, path, next_hop, community):
    attributes = (attribute(1, b"\0")
                  + attribute(2, struct.pack(f">BB{len(path)}I", 2, len(path), *path))
                  + attribute(3, bytes(map(int, next_hop.split("."))))
                  + attribute(8, struct.pack(">HH", *community)))
    body = struct.pack(">HH", 0, len(attributes)) + attributes + pack_prefix(prefix)
    return b"\xff" * 16 + struct.pack(">HB", 19 + len(body), 2) + body

class Broken(Exception):
    pass

class Reader:                                               # never reads past its end
    def __init__(self, raw):
        self.raw = raw
    def take(self, n):
        if n > len(self.raw):
            raise Broken(f"{n} bytes announced, {len(self.raw)} left")
        part, self.raw = self.raw[:n], self.raw[n:]
        return part
    def number(self, n):
        return int.from_bytes(self.take(n), "big")

def prefixes(raw):
    reader, found = Reader(raw), []
    while reader.raw:
        length = reader.number(1)
        if length > 32:
            raise Broken(f"a prefix of {length} bits")
        address = reader.take((length + 7) // 8).ljust(4, b"\0")
        found.append(f"{dotted(address)}/{length}")
    return found

def value_of(kind, raw):
    if kind in SIZE and len(raw) != SIZE[kind]:
        raise Broken(f"{NAMES[kind]} with {len(raw)} bytes")
    if kind == 1 and raw[0] > 2:
        raise Broken(f"origin {raw[0]}")
    if kind == 1:
        return ("IGP", "EGP", "INCOMPLETE")[raw[0]]
    if kind == 2:
        reader, path = Reader(raw), []
        while reader.raw:
            segment, count = reader.number(1), reader.number(1)
            if segment != 2 or count == 0:
                raise Broken(f"path segment of type {segment} with {count} names")
            path += [reader.number(4) for _ in range(count)]
        return path
    if kind == 3:
        return dotted(raw)
    if kind in (4, 5):
        return int.from_bytes(raw, "big")
    if len(raw) % 4 or not raw:
        raise Broken(f"COMMUNITIES with {len(raw)} bytes")
    return ["%d:%d" % struct.unpack(">HH", raw[i:i + 4]) for i in range(0, len(raw), 4)]

def parse(message):
    reader = Reader(message)
    if reader.take(16) != b"\xff" * 16:
        raise Broken("no marker")
    length, kind = reader.number(2), reader.number(1)
    if not 19 <= length <= 4096:
        raise Broken(f"length {length}, allowed are 19 to 4096")
    if length != len(message):
        raise Broken(f"length says {length}, there are {len(message)}")
    if kind != 2:
        raise Broken(f"type {kind} isn't UPDATE")
    withdrawn = prefixes(reader.take(reader.number(2)))
    block, attributes = Reader(reader.take(reader.number(2))), {}
    while block.raw:
        flags, code = block.number(1), block.number(1)
        raw = block.take(block.number(2 if flags & 0x10 else 1))
        name = NAMES.get(code, f"attribute {code}")
        if name in attributes:
            raise Broken(f"{name} twice")
        if code in NAMES and flags & 0xC0 != FLAGS[code]:
            raise Broken(f"{name} with the flags {flags:02x}")
        if code in NAMES:
            attributes[name] = value_of(code, raw)
        elif flags & 0x80:                                  # optional: I don't have to know it
            attributes[name] = raw.hex() + (", passed on" if flags & 0x40 else ", dropped here")
        else:
            raise Broken(f"unknown {name} that everybody has to know")
    announced = prefixes(reader.raw)
    if announced and not {"ORIGIN", "AS_PATH", "NEXT_HOP"} <= set(attributes):
        raise Broken("an announcement without origin, path or next hop")
    return withdrawn, attributes, announced

if __name__ == "__main__":
    try:
        message = (bytes.fromhex("".join(sys.argv[1:])) if sys.argv[1:] else
                   build("203.0.113.0/24", [64501, 64500], "192.0.2.17", (64501, 100)))
        withdrawn, attributes, announced = parse(message)
    except Broken as why:
        print(f"broken: {why}")
        sys.exit()
    except ValueError:
        sys.exit("Give me hexadecimal digits, two per byte")
    print(len(message), "bytes")
    for i in range(0, len(message), 16):
        print(f"  {i:2}  {message[i:i + 16].hex(' ')}")
    print("withdrawn", withdrawn)
    for name, value in attributes.items():
        print(f"{name:12} {value}")
    print("announced", announced)
