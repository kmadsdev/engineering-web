# What the processor does for 0.1 + 0.2, and the bytes of 129.90. Run: python3 bits.py
from decimal import Decimal
from fractions import Fraction
import struct

def parts(x):                                           # x = m * 2**e with a whole m of 53 bits
    raw = struct.unpack(">Q", struct.pack(">d", x))[0]
    return (raw & (1 << 52) - 1) | 1 << 52, (raw >> 52 & 0x7FF) - 1075

def last(m, n=8):                                       # the last bits, in groups of four
    b = f"{m:b}"[-n:]
    return " ".join(b[i:i + 4] for i in range(0, n, 4))

(a, ea), (b, eb) = parts(0.1), parts(0.2)
print(f"0.1 is stored as  {a:014x} x 2^{ea}   last bits {last(a)}   {Decimal(0.1)}")
print(f"0.2 is stored as  {b:014x} x 2^{eb}   last bits {last(b)}   {Decimal(0.2)}")
shifted, lost = a >> eb - ea, a & (1 << eb - ea) - 1
print(f"0.1 shifted       {shifted:014x} x 2^{eb}   last bits {last(shifted)}   bits lost: {lost}")
total = shifted + b
print(f"sum               {total:014x} x 2^{eb}   last bits {last(total)}   {total.bit_length()} bits, one too many")
half, rest = total >> 1, total & 1
kept = half + (rest and half & 1)                       # a tie goes to the even neighbor
print(f"rounded           {kept:014x} x 2^{eb + 1}   last bits {last(kept)}   {Decimal(0.1 + 0.2)}")
c, ec = parts(0.3)
print(f"0.3 is stored as  {c:014x} x 2^{ec}   last bits {last(c)}   {Decimal(0.3)}")
assert (kept, eb + 1) == parts(0.1 + 0.2) and kept - c == 1 and lost == 0
assert Fraction(total, 2**55) - Fraction(3, 10) == Fraction(0.1) - Fraction(1, 10) + Fraction(0.2) - Fraction(1, 5)
print(f"printed: {0.1 + 0.2} and {0.3}, one step of 2^{ec} = {2.0**ec:.3g} apart")
m, e = parts(129.90)
print()
print("129.90 as bytes:", struct.pack(">d", 129.90).hex(" "))
print(f"  sign 0, exponent field {e + 1075} - 1023 = {e + 52}, so between 2^7 = 128 and 256")
print(f"  exact value {Decimal(129.90)}")
print("12990 as bytes: ", struct.pack(">q", 12990).hex(" "))
