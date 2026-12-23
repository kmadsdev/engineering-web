"""One entry of a list, byte by byte. Run: python3 entry.py"""
from datetime import datetime, timedelta, timezone
START = datetime(2020, 1, 1, tzinfo=timezone.utc)               # Praça counts milliseconds from here (set)

def number(when, machine, nth): return ((when - START) // timedelta(milliseconds=1)) << 22 | machine << 12 | nth

lua = number(datetime(2026, 12, 21, 9, 0, 0, tzinfo=timezone.utc), 17, 3)
ana = number(datetime(2026, 12, 21, 9, 0, 1, tzinfo=timezone.utc), 5, 0)
print("Lua's photo", lua, "=", lua.to_bytes(8, "big").hex(" "))
print("Ana's photo", ana, "=", ana.to_bytes(8, "big").hex(" "))
print("Ana's, taken apart:", START + timedelta(milliseconds=ana >> 22), "| machine", ana >> 12 & 1023, "| post", ana & 4095, "of that millisecond")
entry = ana.to_bytes(8, "big") + (4711).to_bytes(8, "big")
print("entry in Rui's list:", entry.hex(" "), "=", len(entry), "bytes")

post, copies = 2_000, 3                                         # a post with its text and links, and three copies of each list
size = lambda n: next(f"{n / u:,.4g} {s}" for u, s in ((1e9, "GB"), (1e6, "MB"), (1e3, "KB")) if n >= u)
for name, followers in (("Ana", 200), ("Lua", 20_000_000)):
    print(f"{name}: {followers:,} entries x 16 bytes x {copies} copies of each list = {size(followers * 16 * copies)}, as whole posts {size(followers * post * copies)}")
print("one second is", f"{1000 << 22:,}", "in such a number")

key = b"list:rui"                                               # the same as a command for Redis: the score is the time, the member is the entry
parts = [b"ZADD", key, str(ana >> 22).encode(), entry]
print(b"".join([b"*%d\r\n" % len(parts)] + [b"$%d\r\n%s\r\n" % (len(p), p) for p in parts]))
second = ana + 1                                                # the next post on the same machine in the same millisecond
print("as floating point numbers, two posts of one machine and millisecond are the same:", float(ana) == float(second), f"({ana} -> {int(float(ana))})")

tid, letters = "3n5bsz26p2h22", "234567abcdefghijklmnopqrstuvwxyz"   # the end of a real Bluesky post address: 5 bits per letter
value = 0
for c in tid: value = value << 5 | letters.index(c)
print("Bluesky's", tid, "was made at", datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(microseconds=value >> 10))
