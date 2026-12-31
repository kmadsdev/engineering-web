# The CRC of the first letter bit by bit, and what goes over the wire. Built from the specification, no server.
# Run: python3 wire.py
import sys
sys.path.insert(0, "build")
sys.dont_write_bytecode = True
from step1 import SIX, crc16, node_of, slot

def command(*words):                        # Redis' way to write a command: count, then length and text of each word
    return b"*%d\r\n" % len(words) + b"".join(b"$%d\r\n%s\r\n" % (len(w), w) for w in map(str.encode, words))

crc = ord("c") << 8
print(f"'c' = {ord('c'):#x}   {crc:016b}")
for i in range(8):
    top = crc >> 15
    crc = (crc << 1 ^ (0x1021 if top else 0)) & 0xFFFF
    print(f"shift {i + 1}   {crc:016b}  {'a 1 fell out: XOR 0x1021' if top else ''}")
print("after each letter:", *[f"{crc16(b'cart:42'[:i + 1]):04x}" for i in range(7)])
s = slot("cart:42")
full = crc16(b"cart:42")
print(f"{full:#x} = {full:016b}, without the first two bits {full & 16383:014b} = {s}")
print("ask  ", command("CLUSTER", "KEYSLOT", "cart:42"))
print("reply", b":%d\r\n" % s)
print("ask  ", command("GET", "cart:53"), "to node 3")
print("reply", b"-MOVED %d 10.20.7.1:6379\r\n" % slot("cart:53"))
bitmap = bytearray(16384 // 8)              # one bit per slot, as in each heartbeat of node 6
for n in SIX[6]:
    bitmap[n // 8] |= 1 << n % 8
print(f"heartbeat of node 6: {len(bitmap)} bytes of bitmap, {sum(bin(x).count('1') for x in bitmap)} bits set, "
      f"slot {s} is bit {s % 8} of byte {s // 8} ({bitmap[s // 8]:#04x})")
