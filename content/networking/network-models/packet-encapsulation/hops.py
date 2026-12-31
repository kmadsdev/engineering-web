# What a switch, a router and a home router with NAT change in the frame of the request.
# Run: python3 hops.py
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step4 import *

HOME, PORT = "203.0.113.7", 40001                    # the shared address, and the port the router picked


def switch(frame):
    return frame                                     # reads the first 12 bytes, changes none


def patch(check, old, new):                          # RFC 1624: take the old bytes out, put the new ones in
    return ones_sum(struct.pack("!H", check ^ 0xFFFF) + bytes(b ^ 0xFF for b in old) + new) ^ 0xFFFF


def nat(frame, target, source):
    packet = router(frame, target, source)[14:-4]    # first everything that a router does
    ip_check, tcp_check = (int.from_bytes(packet[at:at + 2], "big") for at in (10, 36))
    old_ip, new_ip, old_port, new_port = packet[12:16], inet_aton(HOME), packet[20:22], struct.pack("!H", PORT)
    packet = packet[:12] + new_ip + packet[16:20] + new_port + packet[22:]
    packet = put(packet, 10, patch(ip_check, old_ip, new_ip))
    packet = put(packet, 36, patch(tcp_check, old_ip + old_port, new_ip + new_port))
    assert packet == fill(packet)                    # as if both checksums were computed from scratch
    return crc(ethernet(packet, target, source))


OUTSIDE = "00005e005322", "00005e005321"             # the next router, and router 1 on that side
FRAMES = FRAME, switch(FRAME), router(FRAME, *OUTSIDE), nat(FRAME, *OUTSIDE)
assert all(unwrap(frame)[1] == DATA for frame in FRAMES)
FIELDS = (("MAC to", 0, 6), ("MAC from", 6, 12), ("TTL", 22, 23), ("IP checksum", 24, 26), ("from address", 26, 30),
          ("to address", 30, 34), ("from port", 34, 36), ("to port", 36, 38), ("TCP checksum", 50, 52),
          ("data, 4 of 44", 66, 70), ("CRC", 110, 114))
print(f"{'':14} {'from laptop':14} {'after switch':14} {'after router':14} after router with NAT")
for name, a, b in FIELDS:
    cells = [frame[a:b].hex() + ("" if frame[a:b] == FRAME[a:b] else " *") for frame in FRAMES]
    print(f"{name:14} " + " ".join(f"{cell:14}" for cell in cells).rstrip())
print("* changed")
