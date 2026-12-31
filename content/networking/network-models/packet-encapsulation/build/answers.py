# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
from step5 import *


def one():
    data = 10
    packet = data + 32 + 20
    wire = max(64, packet + 18) + 20
    print(f"packet {packet}, frame {packet + 18}, wire {wire}, useful {data / wire:.0%}")


def two():
    other = crc(ethernet(fill(ip(tcp(DATA.replace(b"GET", b"PET"))))))
    for name, at, size in ("IP checksum", 24, 2), ("TCP checksum", 50, 2), ("CRC", -4, 4):
        old, new = (f[at:][:size].hex() for f in (FRAME, other))
        print(f"{name:13}{old:9} -> {new:9}{'changed' if old != new else 'the same'}")


def three():
    for port in 80, 443, 8080, 257:
        print(port, "arrives as", int.from_bytes(port.to_bytes(2, "little"), "big"))


def four():
    swapped = bytearray(FRAME[:-4])
    swapped[66:68], swapped[68:70] = swapped[68:70], swapped[66:68]
    seen, data = unwrap(crc(bytes(swapped)))               # a router with bad memory computes a new CRC
    print(", ".join(seen))
    print(data[:14])


def five():
    outer_payload = 1500 - 60                              # WireGuard over IPv4
    inner_mtu = outer_payload - 50                         # VXLAN inside it
    data = inner_mtu - 52
    print(f"inner MTU {inner_mtu}, data {data}, useful {data / 1538:.1%}, lost against no tunnel {1448 - data} bytes per packet")


[one, two, three, four, five][int(sys.argv[1]) - 1]()
