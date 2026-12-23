# The bytes of the SYN from checkout to the orders database, with real checksums. Run: python3 packet.py
import struct
from ipaddress import ip_address

def checksum(data):
    total = sum(struct.unpack(f">{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF

src, dst = ip_address("10.40.12.7").packed, ip_address("10.40.96.15").packed
options = bytes.fromhex("020405b4 0402 080a 000f4240 00000000 01 030307")   # MSS 1,460, SACK, time stamp, window scale 7
tcp = struct.pack(">HHIIBBHHH", 41822, 5432, 1000, 0, 10 << 4, 2, 64240, 0, 0) + options
tcp = tcp[:16] + struct.pack(">H", checksum(src + dst + struct.pack(">HH", 6, len(tcp)) + tcp)) + tcp[18:]
ip = struct.pack(">BBHHHBBH", 0x45, 0, 20 + len(tcp), 0x1C46, 0x4000, 64, 6, 0) + src + dst
ip = ip[:10] + struct.pack(">H", checksum(ip)) + ip[12:]
packet = ip + tcp
assert checksum(ip) == 0 and checksum(src + dst + struct.pack(">HH", 6, len(tcp)) + tcp) == 0
for at in range(0, len(packet), 16):
    print(f"{at:04x}  {packet[at:at + 16].hex(' ')}")
print(f"{len(packet)} bytes")
for name, at, size in (("protocol", 9, 1), ("source address", 12, 4), ("target address", 16, 4),
                       ("source port", 20, 2), ("target port", 22, 2), ("flags", 33, 1)):
    print(f"byte {at:>2}  {name:<15}{packet[at:at + size].hex(' '):<12}{int.from_bytes(packet[at:at + size], 'big') if size < 4 else ip_address(packet[at:at + size])}")
