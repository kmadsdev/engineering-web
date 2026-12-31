# How many records a second can the group take? The member with the most partitions decides. Run: python3 sizing.py
from math import ceil
PARTITIONS, WORK = 12, 0.010                                  # seconds per record, one after the other
def limit(members): return PARTITIONS / ceil(PARTITIONS / members) / WORK
if __name__ == "__main__":
    for rate, name in ((120, "ordinary evening"), (463, "yearly peak")):
        enough = next(n for n in range(1, 14) if limit(n) >= rate)
        print(f"{name}: {rate}/s, {rate * WORK:.1f} members' worth of work, enough from {enough} members on")
    print("members   partitions of the fullest   records/s   busy at 463/s (the fullest)")
    for n in (3, 4, 5, 6, 11, 12, 13):
        most = ceil(PARTITIONS / n)
        print(f"{n:>7}   {most:>25}   {limit(n):>9,.0f}   {463 / PARTITIONS * most * WORK:>13.0%}")
    assert limit(5) == 400 and limit(6) == 600 and limit(13) == limit(12) == 1200
