# Step 1: put 44 bytes of text into three wrappers, checksums still empty.
# Run: python3 step1.py
import struct
from socket import inet_aton

DATA = b"GET / HTTP/1.1\r\nHost: www.photos.example\r\n\r\n"
CLIENT, SERVER = "192.0.2.10", "198.51.100.80"
LAPTOP, ROUTER1 = "00005e005310", "00005e005301"          # MAC addresses in hex


def tcp(data):
    ports_and_numbers = struct.pack("!HHII", 51000, 80, 0x3A7F10C5, 0xC1E60B53)
    rest = struct.pack("!BBHHH", 0x80, 0x18, 502, 0, 0)     # length, flags, window, checksum
    clocks = struct.pack("!BBBBII", 1, 1, 8, 10, 0x0A3C5ED8, 0x7B20F4A8)
    return ports_and_numbers + rest + clocks + data


def ip(segment, source=CLIENT, target=SERVER, ttl=64, protocol=6):
    first = struct.pack("!BBHHH", 0x45, 0, 20 + len(segment), 0x5B23, 0x4000)
    return first + struct.pack("!BBH", ttl, protocol, 0) + inet_aton(source) + inet_aton(target) + segment


def ethernet(packet, target=ROUTER1, source=LAPTOP):
    return bytes.fromhex(target + source) + struct.pack("!H", 0x0800) + packet


if __name__ == "__main__":
    segment = tcp(DATA)
    packet = ip(segment)
    frame = ethernet(packet)
    for name, thing in ("data", DATA), ("+ TCP", segment), ("+ IP", packet), ("+ Ethernet", frame):
        print(f"{name:11}{len(thing):4} bytes, starts with {thing[:8].hex(' ')}")
