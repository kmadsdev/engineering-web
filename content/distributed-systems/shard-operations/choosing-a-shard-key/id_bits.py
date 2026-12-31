# Instagram's order of bits: 41 of time, 13 of shard, 10 of sequence. Run: python3 id_bits.py
from datetime import datetime, timedelta


def make(ms, shard, seq):
    return ms << 23 | shard << 10 | seq % 1024


def read(number):
    return number >> 23, number >> 10 & 0x1FFF, number & 0x3FF


ms, user = 1387263000, 31341                       # the example of the post
n = make(ms, user % 2000, 5001)
print("id     ", n)
print("hex    ", f"{n:016x}")
print("binary ", f"{ms:041b} {user % 2000:013b} {5001 % 1024:010b}")
print("back   ", read(n))
assert read(n) == (1387263000, 1341, 905)
epoch, shown = datetime(2011, 1, 1), datetime(2011, 9, 9, 17)
print("ms from January 1 to September 9, 2011, 17:00:", f"{int((shown - epoch).total_seconds() * 1000):,}")
print("1,387,263,000 ms after January 1 is", epoch + timedelta(milliseconds=ms))
print(f"41 bits last {2 ** 41 / 86400e3 / 365.25:.1f} years, a signed 64-bit number turns negative after {2 ** 40 / 86400e3 / 365.25:.1f}")
