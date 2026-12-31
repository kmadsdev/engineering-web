# The sums of Level 2 and 3. Run: python3 sums.py
from math import comb

rate = 5000                                                       # records/s
print(f"a follower hangs: writes stand still for 30 to 45 s = {30 * rate:,} to {45 * rate:,} records")
slow = 0.01                                                       # each follower is in a pause 1 % of the time
isr = 1 - (1 - slow) ** 2
majority3 = slow ** 2
majority5 = sum(comb(4, k) * slow ** k * (1 - slow) ** (4 - k) for k in (3, 4))
assert abs(isr - 0.0199) < 1e-9 and abs(majority3 - 0.0001) < 1e-12 and abs(majority5 - 3.97e-6) < 1e-12
print(f"a write meets a pause: list of 3 {isr:.2%}, majority of 3 {majority3:.2%}, majority of 5 {majority5:.4%}")
back, new, speed = 60, 10e6, 100e6                                # s away, bytes/s written, bytes/s copied
print(f"B1 was away for {back} s: {back * new / 1e6:.0f} MB to copy, level after {back * new / (speed - new):.1f} s")
print(f"three copies of 10 MB/s: {2 * new / 1e6:.0f} MB/s leave the leader for its followers, five copies: {4 * new / 1e6:.0f} MB/s")
