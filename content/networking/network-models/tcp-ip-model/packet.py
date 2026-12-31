# Packet 17 of the novel as the server's network card delivers it. Run: python3 packet.py
import struct
import sys
sys.path.insert(0, "build")
from step1 import CARD, novel
from step2 import checksum

page = novel()[16 * CARD:17 * CARD]
source, target = bytes([192, 0, 2, 10]), bytes([198, 51, 100, 80])
first = 1_000_000_001                               # number of the first byte, chosen in the handshake (set)
tcp = struct.pack("!HHIIBBHHH", 51000, 80, first + 16 * CARD, 500_000_001, 8 << 4, 0x10, 501, 0, 0)
tcp += bytes([1, 1, 8, 10]) + struct.pack("!II", 200_000, 100_000)              # two fillers, timestamps
pseudo = source + target + struct.pack("!BBH", 0, 6, len(tcp) + len(page))
tcp = tcp[:16] + struct.pack("!H", checksum(pseudo + tcp + page)) + tcp[18:]
ip = struct.pack("!BBHHHBBH", 0x45, 0, 20 + len(tcp) + len(page), 0x1111, 0x4000, 50, 6, 0) + source + target
ip = ip[:10] + struct.pack("!H", checksum(ip)) + ip[12:]
ethernet = bytes.fromhex("00005e005380 00005e005314 0800")
frame = ethernet + ip + tcp + page
assert len(ip + tcp + page) == 1500 and checksum(ip) == 0 and checksum(pseudo + tcp + page) == 0


def show(name, start, end, words):
    print(f"{name:12}{start:4}-{end - 1:<4} {frame[start:end].hex(' '):24} {words}")


print("layer       bytes     value                    what it decides")
show("link", 0, 6, "is this frame for my card?")
show("link", 12, 14, "0800: hand it to the IPv4 code")
show("internet", 30, 34, "198.51.100.80: that's me, don't pass it on")
show("internet", 23, 24, "6: hand it to the TCP code")
show("internet", 26, 30, "192.0.2.10, the sender. TCP uses it too:")
show("transport", 34, 36, "from there, port 51000 ...")
show("transport", 36, 38, "... to port 80: this one connection")
show("transport", 38, 42, f"byte {16 * CARD + 1:,} of the stream: page 17")
print(f"application 66-1513  {page[:24].decode()}...")
