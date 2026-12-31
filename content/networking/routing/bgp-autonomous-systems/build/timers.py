# How long a dead neighbor goes unnoticed, and what a full line of 1 Gbit/s loses in that time.
# Run: python3 timers.py
PER_SECOND = 1_000_000_000 / (1538 * 8)             # full packets, as in Routing Tables: 81,274
CASES = [("hold time 180 s (FRR)", 180, 60), ("hold time 90 s (RFC 4271)", 90, 30),
         ("hold time 9 s (FRR in data centers)", 9, 3), ("BFD, 3 x 300 ms", 0.9, 0.3)]
print("detected by                            at the earliest   at the latest   packets lost at the latest")
for name, hold, beat in CASES:                      # the last sign of life was up to one beat old
    print(f"{name:38} {hold - beat:13.1f} s {hold:13.1f} s {hold * PER_SECOND:28,.0f}")
assert round(180 * PER_SECOND) == 14_629_389
