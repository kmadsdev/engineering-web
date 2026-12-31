# One packet before and after the NAT, byte by byte, and both checksums patched instead of added up again.
# Run: python3 wire.py, python3 wire.py patch, python3 wire.py udp, or python3 wire.py ftp
import struct
import sys
from socket import inet_aton

DATA = b"GET / HTTP/1.1\r\nHost: www.photos.example\r\n\r\n"
INSIDE, OUTSIDE, SERVER = ("10.20.0.4", 51000), ("203.0.113.7", 40017), ("198.51.100.80", 80)


def ones(data):
    data += b"\0" * (len(data) % 2)
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total


def pseudo(p):
    return p[12:20] + struct.pack("!HH", p[9], len(p) - 20)


def check(p):                                                   # both checksums, added up from nothing
    at = 36 if p[9] == 6 else 26
    p = p[:at] + b"\0\0" + p[at + 2:]
    p = p[:at] + struct.pack("!H", ones(pseudo(p) + p[20:]) ^ 0xFFFF) + p[at + 2:]
    p = p[:10] + b"\0\0" + p[12:]
    return p[:10] + struct.pack("!H", ones(p[:20]) ^ 0xFFFF) + p[12:]


def ip(body, source, target, protocol, ttl=64):
    return struct.pack("!BBHHHBBH", 0x45, 0, 20 + len(body), 0x5B23, 0x4000, ttl, protocol, 0) + inet_aton(source) + inet_aton(target) + body


def tcp_packet():
    head = struct.pack("!HHIIBBHHH", INSIDE[1], SERVER[1], 0x3A7F10C5, 0xC1E60B53, 0x80, 0x18, 502, 0, 0)
    clocks = struct.pack("!BBBBII", 1, 1, 8, 10, 0x0A3C5ED8, 0x7B20F4A8)
    return check(ip(head + clocks + DATA, INSIDE[0], SERVER[0], 6))


def patch(old_check, pairs):                                    # RFC 1624: HC' = ~(~HC + ~m + m')
    total = old_check ^ 0xFFFF
    for old, new in pairs:
        total += (old ^ 0xFFFF) + new
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total ^ 0xFFFF


def words(data):
    return struct.unpack(f"!{len(data) // 2}H", data)


def translate(p):
    at = 36 if p[9] == 6 else 26
    address = list(zip(words(p[12:16]), words(inet_aton(OUTSIDE[0]))))
    port = [(words(p[20:22])[0], OUTSIDE[1])]
    ttl = [(words(p[8:10])[0], words(bytes([p[8] - 1, p[9]]))[0])]
    ip_check = patch(words(p[10:12])[0], ttl + address)
    old = words(p[at:at + 2])[0]
    l4 = patch(old, address + port)
    if p[9] == 17:
        l4 = 0 if old == 0 else (l4 or 0xFFFF)                  # UDP: 0 means "not used" and stays
    p = bytearray(p)
    p[8] -= 1
    p[10:12], p[12:16], p[20:22] = struct.pack("!H", ip_check), inet_aton(OUTSIDE[0]), struct.pack("!H", OUTSIDE[1])
    p[at:at + 2] = struct.pack("!H", l4)
    return bytes(p)


before = tcp_packet()
after = translate(before)
assert after == check(after), "the patched checksums must equal those added up from nothing"

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "":
        for name, p in ("before", before), ("after", after):
            print(name)
            for at in range(0, 64, 16):
                print(f"  {at:02d}  {p[at:at + 16].hex(' ', 2)}")
        print(len(before), "bytes,", sum(x != y for x, y in zip(before, after)), "of them different")
        for name, a, b in ("TTL", 8, 9), ("IP checksum", 10, 12), ("source address", 12, 16), ("source port", 20, 22), ("TCP checksum", 36, 38):
            print(f"  bytes {a:2}-{b - 1:<2}  {name:15} {before[a:b].hex():>8} -> {after[a:b].hex()}")
    elif mode == "patch":
        old = words(before[36:38])[0]
        print(f"~old checksum      ~{old:04x} = {old ^ 0xFFFF:04x}")
        total = old ^ 0xFFFF
        for a, b in list(zip(words(before[12:16]), words(after[12:16]))) + [(INSIDE[1], OUTSIDE[1])]:
            print(f"- {a:04x} + {b:04x}      + {a ^ 0xFFFF:04x} + {b:04x}")
            total += (a ^ 0xFFFF) + b
        folded = (total & 0xFFFF) + (total >> 16)
        print(f"sum                {total:x} -> {folded:04x}")
        print(f"new checksum       ~{folded:04x} = {folded ^ 0xFFFF:04x}")
        assert folded ^ 0xFFFF == words(after[36:38])[0]
    elif mode == "udp":
        p = check(ip(struct.pack("!HHHH", INSIDE[1], 53, 13, 0) + b"hello", INSIDE[0], SERVER[0], 17))
        none = p[:26] + b"\0\0" + p[28:]
        for name, x in ("with checksum", p), ("without", none):
            print(f"{name:14} {x[26:28].hex()} -> {translate(x)[26:28].hex()}")
        assert translate(p) == check(translate(p))
    elif mode == "ftp":
        def port_line(address, port):
            return f"PORT {address.replace('.', ',')},{port // 256},{port % 256}\r\n"
        old, new = port_line("10.20.0.4", 51001), port_line("203.0.113.7", 40019)
        for name, text in ("the client writes", old), ("the helper makes", new):
            print(f"{name:18} {text.strip():26} {len(text)} bytes")
        print(f"all later sequence numbers move by {len(new) - len(old)}")
