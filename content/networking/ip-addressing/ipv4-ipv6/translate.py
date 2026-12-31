# NAT64: one packet of a phone without IPv4, before and after the translator.
# Run: python3 translate.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import read4, read6, show
from step2 import header4, header6, checksum, dump

PREFIX, POOL = read6("64:ff9b::"), read4("203.0.113.64")
assert (0x64 + 0xff9b) == 0xffff                # the prefix adds nothing to a checksum

def syn(src, dst, port):                        # the phone's first TCP packet, 24 bytes
    def build(check):
        return (port.to_bytes(2, "big") + bytes.fromhex("01bb 3a7f10c4 00000000 6002faf0") + check.to_bytes(2, "big")
                + bytes.fromhex("0000 020405a0"))
    return build(checksum(src.to_bytes(16, "big") + dst.to_bytes(16, "big") + bytes([0, 6, 0, 24]) + build(0)))

def flip(data):
    return bytes(255 - b for b in data)

class Translator:
    def __init__(self):
        self.table, self.back = {}, {}

    def out(self, p):                           # from IPv6 to IPv4
        if len(p) < 60 or int.from_bytes(p[4:6], "big") != len(p) - 40:
            raise ValueError("cut off")
        src, dst = int.from_bytes(p[8:24], "big"), int.from_bytes(p[24:40], "big")
        if p[0] >> 4 != 6 or dst >> 32 != PREFIX >> 32 or p[6] != 6 or p[7] < 2:
            raise ValueError("not for me")
        inside = (src, int.from_bytes(p[40:42], "big"))
        if inside not in self.table:
            if len(self.table) > 65535 - 40001:
                raise ValueError("no port left")
            self.table[inside] = 40001 + len(self.table)
            self.back[self.table[inside]] = inside
        port, dst = self.table[inside], dst & 0xffffffff
        flags = 0x40 if len(p) - 20 > 1260 else 0       # small packets may be cut further on
        head = header4(POOL, dst, len(p) - 40, ttl=p[7] - 1, ident=0x0001, flags=flags)
        inner, new = bytearray(p[40:]), port.to_bytes(2, "big")
        # the check value of TCP: take the old addresses and the old port out, put the new ones in
        inner[16:18] = checksum(flip(inner[16:18] + p[8:40] + inner[:2]) + head[12:20] + new).to_bytes(2, "big")
        inner[:2] = new
        return head + bytes(inner)

if __name__ == "__main__":
    phone, shop = read6("2001:db8:64::7"), PREFIX | read4("198.51.100.33")
    before = header6(phone, shop, 24, hops=60) + syn(phone, shop, 51000)
    dagmar = Translator()
    after = dagmar.out(before)
    assert checksum(after[12:20] + bytes([0, 6, 0, 24]) + after[20:]) == 0      # computed anew, it's right too
    print("shop 198.51.100.33 is", show(6, shop))
    print("from the phone, %d bytes" % len(before)); dump(before)
    print("to the shop, %d bytes" % len(after)); dump(after)
    for (src, sport), port in dagmar.table.items():
        print("book: %s port %d <-> %s port %d" % (show(6, src), sport, show(4, POOL), port))
