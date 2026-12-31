# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import math, sys
from step2 import build, STATIONS, EVERYBODY
from step4 import Switch, LAPTOP, PRINTER, GATEWAY
from step5 import passes

def one():
    head = bytes.fromhex("33 33 00 00 00 01 00 00 5e 00 53 20 86 dd")
    first = head[0]
    print(f"to {head[:6].hex(':')}: first byte {first:08b}, group {bool(first & 1)}, set locally {bool(first & 2)}")
    print(f"from {head[6:12].hex(':')}: the printer {head[6:12].hex(':') == PRINTER}, type {head[12:].hex()}: IPv6")

def two():
    n = 1
    while -math.expm1(-n * (n - 1) / 2 / 2 ** 24) < 0.5:
        n += 1
    print(f"1,000 machines: {-math.expm1(-1000 * 999 / 2 / 2 ** 24):.1%}. One chance in two from {n:,} machines on")

def three():
    copies = [c for _, c, _ in passes(3, limit=10)]
    print(f"three cables, pass 10: {copies[-1]:,} copies, by formula 3 x 2^9 = {3 * 2 ** 9:,}")
    assert copies[-1] == 1536

def four():
    for name, speaks in (("silent", None), ("one frame every 60 s", 60)):
        s, flooded = Switch(range(1, 11)), 0
        s.receive(8, build(EVERYBODY, PRINTER, 0x88B5, b""), 0)            # the log server starts and says hello
        for second in range(1, 3601):
            if speaks and second % speaks == 0:
                s.receive(8, build(GATEWAY, PRINTER, 0x88B5, b""), second)
            flooded += len(s.receive(3, build(PRINTER, LAPTOP, 0x88B5, b"log"), second)) > 1
        print(f"log server {name}: {flooded:,} of 3,600 seconds flooded to all ports")

class Guarded(Switch):
    """At most `limit` senders per port. More of them are dropped, not learned."""
    limit = 3
    def receive(self, port, frame, now=0):
        sender = frame[6:12].hex(":")
        known = [m for m, (p, seen) in self.table.items() if p == port and now - seen < self.life]
        if sender not in known and len(known) >= self.limit:
            return []
        return super().receive(port, frame, now)

def five():
    for kind in (Switch, Guarded):
        s = kind(range(1, 11))
        for n in range(5000):
            s.receive(5, build(EVERYBODY, "02:00:00:00:" + n.to_bytes(2, "big").hex(":"), 0x88B5, b""), 2)
        s.receive(1, build(EVERYBODY, GATEWAY, 0x88B5, b""), 3)
        out = s.receive(8, build(GATEWAY, PRINTER, 0x88B5, b""), 4)
        print(f"{kind.__name__:8} {len(s.table):5} entries, printer to gateway goes to {out}")

if __name__ == "__main__":
    todo = {"1": one, "2": two, "3": three, "4": four, "5": five}
    if len(sys.argv) != 2 or sys.argv[1] not in todo:
        sys.exit("a number from 1 to 5")
    todo[sys.argv[1]]()
