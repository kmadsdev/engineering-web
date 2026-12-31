# The third card as a real packet: the client confirms everything up to segment 6, and also has 8 to 10.
# Run: python3 sack.py          python3 sack.py 3      (the longest list that fits next to timestamps)
import struct
import sys

CLIENT, SERVER, MSS, FIRST = bytes([192, 0, 2, 10]), bytes([198, 51, 100, 80]), 1448, 0xC1E60B53
start = lambda n: (FIRST + (n - 1) * MSS) % 2 ** 32   # number of the first byte of segment n


def checksum(data):
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def card(next_segment, blocks, tsval, tsecr):
    options = struct.pack("!BBBBII", 1, 1, 8, 10, tsval, tsecr)
    options += struct.pack("!BBBB", 1, 1, 5, 2 + 8 * len(blocks))
    options += b"".join(struct.pack("!II", start(a), start(b + 1)) for a, b in blocks)
    size = 20 + len(options)
    assert len(options) <= 40 and size % 4 == 0
    tcp = struct.pack("!HHIIBBHHH", 51000, 443, 0x3A7F10C5, start(next_segment), size // 4 << 4, 0x10, 0x01F6, 0, 0) + options
    pseudo = CLIENT + SERVER + struct.pack("!BBH", 0, 6, size)
    tcp = tcp[:16] + struct.pack("!H", checksum(pseudo + tcp)) + tcp[18:]
    ip = struct.pack("!BBHHHBBH", 0x45, 0, 20 + size, 0x5B31, 0x4000, 64, 6, 0) + CLIENT + SERVER
    ip = ip[:10] + struct.pack("!H", checksum(ip)) + ip[12:]
    assert checksum(ip) == 0 and checksum(pseudo + tcp) == 0
    return ip + tcp


three = sys.argv[1:] == ["3"]
blocks = [(14, 14), (11, 12), (8, 9)] if three else [(8, 10)]
packet = card(7, blocks, 0x0A3C5E10 + 1300, 0x7B20F4A8 + 1020)
for i in range(0, len(packet), 16):
    print(f"{i:4}  " + " ".join(packet[j:j + 2].hex() for j in range(i, min(i + 16, len(packet)), 2)))
print(f"\n{len(packet)} bytes, {len(packet) - 40} of them options. Confirms up to byte {start(7):08x}, the first of segment 7")
for a, b in blocks:
    print(f"also has {start(a):08x} to {start(b + 1) - 1:08x}: segments {a} to {b}, {start(b + 1) - start(a):,} bytes")
