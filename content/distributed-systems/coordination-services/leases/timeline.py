# timeline.py: one lease of 10 s in real milliseconds, with the worst clocks that 200 ppm allow.
import sys
sys.path[:0] = ["build"]
from step2 import Clock, Holder, one_lease

WAY = 0.3
s1, giver = Clock(1 - 200e-6), Clock(1 + 200e-6)
stops, free = (1000 * t for t in one_lease(10, WAY / 1000, WAY / 1000, Holder("S1", s1, 200e-6), giver))
again = [s1.real(n * 3_000) for n in (1, 2, 3)]
rows = [(0.0, "S1 notes its clock and asks"), (WAY, "the giver says yes and starts its clock"),
        (2 * WAY, "S1 has the answer, serves from memory")]
rows += [(t, f"S1 asks again, lost ({n} of 3)") for n, t in enumerate(again, 1)]
rows += [(stops, "S1 stops by itself"), (free, "the giver's 10 s are over, S2 may have it")]
print("  real ms   S1 counts   giver counts   what happens")
for t, what in rows:
    g = f"{giver.read(t) - giver.read(WAY):12.1f}" if t >= WAY else " " * 12
    print(f"{t:9.1f}  {s1.read(t):10.1f}   {g}   {what}")
d = 10_000 * (1 - 200e-6) / (1 + 200e-6)
assert abs(s1.read(stops) - d) < 1e-6 and abs(free - stops - WAY) < 1e-6
print(f"nobody has the lease for {free - stops:.1f} ms")
print("\nbound         ratio of the clocks   safe part of 10 s   margin")
for name, r in [("50 ppm", 50e-6), ("200 ppm", 200e-6), ("500 ppm", 500e-6), ("1 %", .01), ("83,333 ppm", 1 / 12)]:
    safe = 10_000 * (1 - r) / (1 + r)
    print(f"{name:>10} {(1 + r) / (1 - r):18.4f} {safe:17.1f} ms {10_000 - safe:7.1f} ms")
late = 9_996 / (1 - 1 / 12) - (10_000 + WAY)
print(f"S1's clock slowed by 83,333 ppm, margin only 4 ms: two holders for {late:.0f} ms")
