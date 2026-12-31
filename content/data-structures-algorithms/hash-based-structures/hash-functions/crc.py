# CRC: a remainder that finds accidents and stops nobody. Run: python3 crc.py
import random
from zlib import crc32
def remainder(bits, divisor):                      # long division without borrowing: xor instead of minus
    row = [int(b) for b in bits + "0" * (len(divisor) - 1)]
    for i in range(len(bits)):
        if row[i]:
            for j, d in enumerate(divisor): row[i + j] ^= int(d)
    return "".join(map(str, row[len(bits):]))
print("1101 divided by 1011 leaves", remainder("1101", "1011"))
print(f"CRC-32 of IEND, the last piece of every PNG image: {crc32(b'IEND'):08x}")
random.seed(1); packet = random.randbytes(1500); good = crc32(packet); n = int.from_bytes(packet, "little")
def damaged(mask, at): return crc32((n ^ mask << at).to_bytes(1500, "little")) != good
print("one flipped bit, all 12,000 places:   found", sum(damaged(1, i) for i in range(12_000)))
burst = [damaged(1 | random.getrandbits(30) << 1 | 1 << 31, random.randrange(12_000 - 32)) for _ in range(100_000)]
print("32 bits in a row damaged, 100,000 x:  found", sum(burst))

def forge(message, target):                        # 4 bytes behind the message that give any CRC you like
    base = crc32(message + bytes(4)); need = base ^ target; basis = []
    for i in range(32):
        effect, choice = crc32(message + (1 << i).to_bytes(4, "little")) ^ base, 1 << i
        for e, c in basis:
            if effect ^ e < effect: effect ^= e; choice ^= c
        basis.append((effect, choice)); basis.sort(reverse=True)
    tail = 0
    for e, c in basis:
        if need ^ e < need: need ^= e; tail ^= c
    return message + tail.to_bytes(4, "little")
real = b"pay Anna 10"; false = forge(b"pay Pipa 99", crc32(real))
assert crc32(false) == crc32(real)
print(real, f"{crc32(real):08x}"); print(false, f"{crc32(false):08x}")
