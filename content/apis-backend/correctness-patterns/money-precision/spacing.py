# How far apart two neighboring floats are, by amount. Run: python3 spacing.py
import math, struct
f32 = lambda x: struct.unpack("f", struct.pack("f", x))[0]
step64 = math.ulp
step32 = lambda x: 2.0 ** (math.frexp(x)[1] - 24)

if __name__ == "__main__":
    print("       amount   step, 32 bits   step, 64 bits")
    for x in (129.90, 10_000, 131_072, 262_144, 1e6, 259_800_000, 1e12):
        print(f"{x:13,.0f} {step32(x):15.6g} {step64(x):15.3g}")
    x = 2.0                                               # first power of two at which one more cent changes nothing
    while f32(x + 0.01) != x: x *= 2
    print(f"32 bits: a cent added to {x:,.0f} disappears ({f32(x + 0.01):,.2f})")
    assert x == 2**18
    y = 2.0
    while y + 0.01 != y: y *= 2
    print(f"64 bits: a cent added to {y:,.0f} disappears")
    assert y == 2**47
    total = 0.0
    for n in range(1, 2_000_001):
        total = f32(total + f32(129.90))
        if n in (1, 1000, 100_000, 500_000, 2_000_000):
            print(f"{n:9,} payments of 129.90 in 32 bits: {total:14,.2f}, correct {n * 12990 // 100:11,}.{n * 12990 % 100:02}, off {total - n * 129.90:13,.2f}")
