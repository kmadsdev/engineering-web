# What the check value of a frame of 1,518 bytes sees and what it misses. Run: python3 crc.py (about 5 seconds)
import os, random, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import build, crc32
POLY, BITS = 0x04C11DB7, 1518 * 8

def powers(count):
    """x^0, x^1, x^2 ... divided by the polynomial: the remainder that a single wrong bit leaves."""
    r = 1
    for _ in range(count):
        yield r
        r = (r << 1 ^ (POLY if r >> 31 else 0)) & 0xFFFFFFFF

def first_unseen(wrong, limit):
    """Moving an error along the frame doesn't change whether it's seen, so one wrong bit can stay at place 0."""
    seen, order = {}, []
    for a, r in enumerate(powers(limit)):
        if wrong == 2 and a and r == 1:
            return (0, a)
        if wrong == 3 and r ^ 1 in seen:
            return (0, seen[r ^ 1], a)
        if wrong == 4:
            for b, q in enumerate(order):
                c = seen.get(r ^ q ^ 1)
                if c is not None and 0 < c < b:
                    return (0, c, b, a)
        seen[r] = a
        order.append(r)

def flip(frame, places):
    out = bytearray(frame)
    for p in places:
        out[p // 8] ^= 1 << p % 8                 # bit 0 of a byte travels first
    return bytes(out)

def good(frame):
    return zlib.crc32(frame[:-4]).to_bytes(4, "little") == frame[-4:]

if __name__ == "__main__":
    frame = build("00:00:5e:00:53:20", "00:00:5e:00:53:10", 0x88B5, random.Random(1).randbytes(1500))
    assert crc32(b"123456789") == zlib.crc32(b"123456789") == 0xCBF43926 and good(frame)
    print("1 wrong bit :", sum(good(flip(frame, [p])) for p in range(BITS)), f"of {BITS:,} places missed")
    print("2 wrong bits:", "none missed" if first_unseen(2, BITS) is None else "missed")
    print("3 wrong bits:", "none missed" if first_unseen(3, BITS) is None else "missed", "in this frame, the first at a distance of", f"{first_unseen(3, 100_000)[-1]:,} bits")
    dice, missed = random.Random(2), 0
    for _ in range(20_000):
        start, length = dice.randrange(BITS - 32), dice.randrange(2, 33)
        inner = [start + i for i in range(1, length - 1) if dice.random() < 0.5]
        missed += good(flip(frame, [start, *inner, start + length - 1]))
    print("burst of up to 32 bits:", missed, "of 20,000 missed")
    four = first_unseen(4, 4000)
    print("4 wrong bits: the closest that are missed lie at", four)
    places = sorted(BITS - 801 - p for p in four)       # x^0 is the last bit of the frame, places count from the first
    bad = flip(frame, places)
    print(f"   flipped in the frame: bytes {[p // 8 for p in places]}, frame changed: {bad != frame}, check value fits: {good(bad)}")
    assert good(bad) and bad != frame
