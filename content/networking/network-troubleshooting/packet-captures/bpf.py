# Runs the filter program that "tcpdump -d 'tcp port 80'" prints, one instruction at a time, on three packets.
# Run: python3 bpf.py
import os
import re
import struct
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import CLIENT, SERVER, SYN, packet

PROGRAM = """
(000) ldh      [12]
(001) jeq      #0x86dd          jt 2    jf 8
(002) ldb      [20]
(003) jeq      #0x6             jt 4    jf 19
(004) ldh      [54]
(005) jeq      #0x50            jt 18   jf 6
(006) ldh      [56]
(007) jeq      #0x50            jt 18   jf 19
(008) jeq      #0x800           jt 9    jf 19
(009) ldb      [23]
(010) jeq      #0x6             jt 11   jf 19
(011) ldh      [20]
(012) jset     #0x1fff          jt 19   jf 13
(013) ldxb     4*([14]&0xf)
(014) ldh      [x + 14]
(015) jeq      #0x50            jt 18   jf 16
(016) ldh      [x + 16]
(017) jeq      #0x50            jt 18   jf 19
(018) ret      #262144
(019) ret      #0
""".strip().splitlines()


def run(frame):                                                     # returns the bytes to keep, and the lines it passed
    a = x = at = 0
    path = []
    while True:
        path.append(at)
        _, name, rest = PROGRAM[at].split(None, 2)
        n = [int(word, 0) for word in re.findall(r"0x[0-9a-f]+|\d+", rest)]
        if name == "ret":
            return n[0], path
        if name in ("ldh", "ldb"):
            place, size = n[0] + (x if "x +" in rest else 0), 2 if name == "ldh" else 1
            if place + size > len(frame):
                return 0, path                                      # reads behind the end: the kernel says no
            a = int.from_bytes(frame[place:place + size], "big")
        elif name == "ldxb":
            x = 4 * (frame[14] & 15)
        else:
            yes = a == n[0] if name == "jeq" else a & n[0]
            at = n[1] if yes else n[2]
            continue
        at += 1


if __name__ == "__main__":
    dns = SYN[:23] + b"\x11" + SYN[24:36] + struct.pack("!H", 53) + SYN[38:]
    part = SYN[:20] + struct.pack("!H", 185) + SYN[22:]             # a later fragment: it has no ports
    for name, frame in (("SYN to port 80", SYN), ("UDP to port 53", dns), ("a later fragment", part),
                        ("TCP to port 443", packet(CLIENT, (SERVER[0], 443), 1, 1, 0x10)), ("9 bytes", SYN[:9])):
        keep, path = run(frame)
        print(f"{name:17} keep {keep:6}  after {len(path):2} steps: {' '.join(map(str, path))}")
