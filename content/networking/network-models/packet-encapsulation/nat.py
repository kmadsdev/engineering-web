# The checksum bug of the 63 seconds: what the kernel wrote into a checksum field that was switched off.
# Follows __udp_manip_pkt and inet_proto_csum_replace4 of Linux 5.6. Run: python3 nat.py
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step5 import *


def change_port(packet, new_port, fixed):
    check = int.from_bytes(packet[26:28], "big")
    inner_left_to_card = True                       # ip_summed == CHECKSUM_PARTIAL, about the INNER packet
    if check or (inner_left_to_card and not fixed):
        old = new = packet[12:16]                   # masquerading: the node's own address, before and after
        without_old = bytes(b ^ 0xFF for b in old)
        check = ones_sum(struct.pack("!H", check) + without_old + new) or 0xFFFF
    return fill(put(put(packet, 20, new_port), 26, check))


def receive(packet):
    check = packet[26:28].hex()
    if check == "0000":
        return check, "not used, accepted"
    good = ones_sum(pseudo(packet) + packet[20:]) == 0xFFFF
    right = ones_sum(pseudo(packet) + put(packet[20:], 6, 0)) ^ 0xFFFF
    return check, "right" if good else f"WRONG, {right:04x} would be right, dropped"


tunneled = vxlan(FRAME)
print("before NAT          ", *receive(tunneled))
print("after NAT, old code ", *receive(change_port(tunneled, 40999, fixed=False)))
print("after NAT, new code ", *receive(change_port(tunneled, 40999, fixed=True)))
waits = [1, 2, 4, 8, 16, 32]
print("waits before the seventh SYN:", " + ".join(map(str, waits)), "=", sum(waits), "s")
