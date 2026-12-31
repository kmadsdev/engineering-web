# Break it: a byte above 127 as an index, and an answer cut to one byte
import hashlib

def signed_char(n):                            # what a C "signed char" keeps of n
    n &= 0xFF
    return n - 256 if n > 127 else n

memory = bytes([0xAA] * 128) + bytes(range(256))      # a neighbor's 128 bytes, then our table
TABLE = 128                                    # here the table starts
for name, index in [("signed", signed_char(0xC3)), ("masked", signed_char(0xC3) & 0xFF)]:
    print(f"{name}: index {index:4}, reads {memory[TABLE + index]:#04x}")

def memcmp(a, b):                              # may return any whole number, as C allows
    return int.from_bytes(a[:4], "big") - int.from_bytes(b[:4], "big")

def token(password, attempt):                  # another random string per attempt
    return hashlib.sha1(password + attempt.to_bytes(4, "big")).digest()

def let_in(attempt, cut):
    answer = memcmp(token(b"wrong", attempt), token(b"right", attempt))
    return (signed_char(answer) if cut else answer) == 0

TRIES = 100_000
for name, cut in [("cut to a byte", True), ("whole answer", False)]:
    inside = [a for a in range(TRIES) if let_in(a, cut)]
    print(f"{name}: {len(inside)} of {TRIES:,} wrong passwords got in, the first at attempt {inside[0] + 1 if inside else '-'}")
assert 330 < len([a for a in range(TRIES) if let_in(a, True)]) < 450      # expected: 100,000 / 256 = 391
