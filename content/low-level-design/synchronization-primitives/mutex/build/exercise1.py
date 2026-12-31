"""Exercise 1: does one lock carry the load? Run: python3 exercise1.py"""
def share(per_second, section_us): return per_second * section_us / 1_000_000
for rate in (30_000, 60_000):
    busy = share(rate, 20)
    print(f"{rate:,} a second, 20 us each: the lock is wanted {busy:.0%} of the time" + (": it can't keep up" if busy >= 1 else ""))
print(f"the most it can carry: {1_000_000 // 20:,} a second, however many cores there are")
