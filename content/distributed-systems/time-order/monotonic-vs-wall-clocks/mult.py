# How Linux turns ticks into nanoseconds: one multiplication and one shift. A slew changes only `mult`. Run: python3 mult.py
SHIFT = 22                                              # set
mult = round(10**9 / 3_000_000_000 * 2**SHIFT)          # a counter of 3 GHz
slow = round(mult * (1 - 500 / 1e6))                    # ntpd slews by -500 ppm
for name, m in (("normal", mult), ("slewed", slow)):
    print(f"{name}  mult {m:,}   3,000,000 ticks (1 ms) = {3_000_000 * m >> SHIFT:,} ns")
