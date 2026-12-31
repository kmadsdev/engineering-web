# Step 2: fill in the three check values, then print every byte.
# Run: python3 step2.py
import zlib
from step1 import *


def ones_sum(data):
    data += b"\0" * (len(data) % 2)                        # an odd byte gets a zero behind it
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)           # the carry comes back in at the bottom
    return total


def put(data, at, value):
    return data[:at] + struct.pack("!H", value) + data[at + 2:]


def pseudo(packet):                                        # what TCP checks besides its own bytes
    return packet[12:20] + struct.pack("!HH", packet[9], len(packet) - 20)


def fill(packet):
    if packet[9] == 6:                                     # TCP
        packet = put(packet, 36, 0)                        # the field itself counts as zero
        packet = put(packet, 36, ones_sum(pseudo(packet) + packet[20:]) ^ 0xFFFF)
    packet = put(packet, 10, 0)
    return put(packet, 10, ones_sum(packet[:20]) ^ 0xFFFF)


def crc(frame):
    return frame + struct.pack("<I", zlib.crc32(frame))


def dump(data):
    for at in range(0, len(data), 16):
        row = data[at:at + 16]
        print(f"  {at:03d}  {row.hex(' ', 2):39}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in row)}")


REQUEST = fill(ip(tcp(DATA)))
FRAME = crc(ethernet(REQUEST))

if __name__ == "__main__":
    print(f"IP checksum {REQUEST[10:12].hex()}, TCP checksum {REQUEST[36:38].hex()}, CRC {FRAME[-4:].hex()}, {len(FRAME)} bytes")
    dump(FRAME)
