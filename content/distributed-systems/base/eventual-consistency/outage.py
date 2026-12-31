# The same chance when copy D is cut off from the others, but not from its readers. Run: python3 outage.py
import math

MS, MIN, HOUR, DAY = 1, 60_000, 3_600_000, 86_400_000
MEAN = 40                                                          # ms, as in stale.py
HINTS, REPAIR = 3 * HOUR, 6 * DAY                                  # Cassandra's default; next weekly repair is 6 days off (set)

def share_old(t, d_gets_it):
    others = 2 / 4 * math.exp(-t / MEAN)                           # B and C, in 2 of 4 reads
    d = 1 / 4 * (math.exp(-t / MEAN) if d_gets_it is None else t < d_gets_it)
    return others + d

CASES = {"healthy": None,                                          # nothing is cut
         "2 h cut": 2 * HOUR,                                      # a change made as the cut begins: a hint waits for D
         "5 h cut": REPAIR}                                        # a change made 4 h into the cut: no hint any more

if __name__ == "__main__":
    print(f"{'after':>7}" + "".join(f"{c:>10}" for c in CASES))
    for name, t in [("1 ms", 1), ("10 ms", 10), ("100 ms", 100), ("1 s", 1000), ("1 min", MIN), ("1 h", HOUR),
                    ("3 h", 3 * HOUR), ("1 day", DAY), ("5 days", 5 * DAY), ("7 days", 7 * DAY)]:
        print(f"{name:>7}" + "".join(f"{share_old(t, d):>10.1%}" for d in CASES.values()))
    writes, size, nodes = 50, 2000, 4                              # per second, bytes, servers (set)
    limit = 1024 * 1024 / (nodes - 1)                              # bytes per second and sender: the more servers, the less for each
    hinted = 2 * 3600 * writes
    for senders in (3, 1):
        print(f"2 h cut: {hinted:,} hints of 2 KB, noted by {senders} of the servers: {hinted * size / senders / limit / 60:4.1f} min to send")
    print(f"5 h cut: {3 * 3600 * writes:,} changes with a hint, {(5 - 3) * 3600 * writes:,} without")
