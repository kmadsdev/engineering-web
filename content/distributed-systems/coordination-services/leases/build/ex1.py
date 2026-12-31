# ex1.py: a lease of 30 s with clocks that may be off by 1 %
from step2 import Clock, Holder, one_lease

s1 = Holder("S1", Clock(0.99), 0.01)
stops, free = one_lease(30, 0.0003, 0.0003, s1, Clock(1.01))
print(f"S1 may use {30 * s1.share:.3f} s of its own clock, S1 stops {stops:.4f}, giver free {free:.4f}")
