"""A text becomes a number, letter by letter, and what stands in the bits of 0.0, -0.0 and NaN."""
import struct
import sys

if sys.argv[1:] == ["text"]:
    h = 0
    for letter in "db1":
        print(f"{letter}  code {ord(letter):3}   31 x {h:5,} + {ord(letter):3} = {31 * h + ord(letter):6,}")
        h = 31 * h + ord(letter)
    for port in (5432, 5433):
        total = 31 * h + port
        print(f"port {port}   31 x {h:,} + {port} = {total:,} = {total:08x}   last three bits {total % 8:03b} = drawer {total % 8}")
else:
    for name, bits in [("0.0", 0), ("-0.0", 1 << 63), ("NaN", 0x7FF8000000000000), ("NaN", 0x7FF8000000000001),
                       ("1.0", 0x3FF0000000000000)]:
        value, = struct.unpack("<d", struct.pack("<Q", bits))
        text = f"{bits:064b}"
        print(f"{name:>4}  {bits:016x}  sign {text[0]}  exponent {text[1:12]}  rest {bits & (1 << 52) - 1:013x}  equal to itself: {value == value}")
