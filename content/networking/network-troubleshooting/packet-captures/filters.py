# Tries the capture filters of the page with the real tcpdump, on a file with one packet for each fault.
# Run: python3 filters.py
import os
import subprocess
import sys
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import *


def other(kind, body, source=CLIENT, to=SERVER):                    # an IP packet that isn't TCP
    a, b = (bytes(map(int, e[0].split("."))) for e in (source, to))
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(body), 9, 0, 64, kind, 0, a, b)
    return bytes(12) + b"\x08\x00" + ip[:10] + struct.pack("!H", 0xFFFF - fold(ip)) + ip[12:] + body


def udp(port, body=bytes(20)):
    return other(17, struct.pack("!HHHH", 40000, port, 8 + len(body), 0) + body)


SIX = bytes(12) + b"\x86\xdd" + struct.pack("!IHBB", 6 << 28, len(SYN) - 34, 6, 64) + bytes(32) + SYN[34:]
PACKETS = {"SYN": SYN, "SYN-ACK": packet(SERVER, CLIENT, 7000, 1001, 0x12, window=64240), "RST": packet(SERVER, CLIENT, 0, 1001, 0x14, window=0),
           "data": packet(CLIENT, SERVER, 1001, 7001, 0x18, b"GET / HTTP/1.1\r\n\r\n"), "full window": packet(CLIENT, SERVER, 1001, 7001, 0x10, window=0),
           "too big": other(1, struct.pack("!BBHHH", 3, 4, 0, 0, 1400) + bytes(28)), "DNS": udp(53), "tunnel": udp(4789, bytes(8) + SYN),
           "IPv6 SYN": SIX,
           "IPv6 too big": bytes(12) + b"\x86\xdd" + struct.pack("!IHBB", 6 << 28, 48, 58, 64) + bytes(32) + struct.pack("!BBHI", 2, 0, 0, 1280) + bytes(40),
           "in a VLAN": SYN[:12] + b"\x81\x00\x00\x2a" + SYN[12:]}
FILTERS = {
    "tcp[tcpflags] & tcp-syn != 0": ["SYN", "SYN-ACK"],
    "tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn": ["SYN"],
    "tcp[tcpflags] & tcp-rst != 0": ["RST"],
    "tcp[14:2] = 0 and tcp[tcpflags] & (tcp-syn|tcp-fin|tcp-rst) = 0": ["full window"],
    "icmp[icmptype] = icmp-unreach and icmp[icmpcode] = 4": ["too big"],
    "udp port 53 or tcp port 53": ["DNS"],
    "udp port 4789": ["tunnel"],
    "tcp port 80": ["SYN", "SYN-ACK", "RST", "data", "full window", "IPv6 SYN"],
    "ip6 and tcp port 80": ["IPv6 SYN"],
    "ip6[53] & 2 != 0": ["IPv6 SYN"],
    "icmp6 and ip6[40] = 2": ["IPv6 too big"],
    "vlan and tcp port 80": ["in a VLAN"],
    "tcp port 80 or (vlan and tcp port 80)": ["SYN", "SYN-ACK", "RST", "data", "full window", "IPv6 SYN", "in a VLAN"]}
with tempfile.TemporaryDirectory() as folder:
    for text, expected in FILTERS.items():
        found = []
        for name, frame in PACKETS.items():
            file = os.path.join(folder, "one.pcap")
            write(file, [(START * 10**6, frame)])
            out = subprocess.run(["tcpdump", "-nn", "-t", "-r", file, text], capture_output=True, text=True, check=True).stdout
            found += [name] * bool(out)
        assert found == expected, (text, found)
        print(f"{text:66} {', '.join(found)}")
