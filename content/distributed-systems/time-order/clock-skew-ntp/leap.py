# The leap second at the end of 2016, as a server's clock shows it, and a query of 6 ms that lies across it.
# Run: python3 leap.py     (simulated, seconds after 23:59:58 UTC)
MIDNIGHT = 1_483_228_800                             # Unix time of 2017-01-01 00:00:00 UTC
def unix(t):                                         # t = real seconds since 23:59:58. Linux sets the clock back when 23:59:60 begins
    return MIDNIGHT - 2 + (t if t < 2 else t - 1)
def utc(t): return ["23:59:58", "23:59:59", "23:59:60", "00:00:00", "00:00:01"][int(t)] + f"{t % 1:.1f}"[1:]
def apart(hour):                                     # hours from midnight. The smear runs from noon to noon, the other clock steps at midnight
    return -(hour + 12) / 24 if hour < 0 else (12 - hour) / 24
if __name__ == "__main__":
    print("real time      UTC    Unix time of the server")
    for i in range(0, 10):
        t = i / 2
        print(f"{t:6.1f} s  {utc(t)}   {unix(t):,.1f}" + ("   shown for the second time" if 2 <= t < 3 else ""))
    start, end = 1.997, 2.003
    print(f"\nquery of 6 ms across the step: end - start = {1000 * (unix(end) - unix(start)):.0f} ms")
    smear = 1 / 86_400
    print(f"smeared over 24 h: each second is longer by {smear*1e6:.1f} us")
    print("\nclock on the wall   smeared clock minus stepping clock")
    for name, hour in [("12:00", -12), ("18:00", -6), ("just before 00:00", -1e-9), ("just after 00:00", 1e-9), ("06:00", 6), ("12:00", 12)]:
        print(f"{name:18s} {apart(hour):+8.2f} s")
    print(f"two smeared and two plain servers, each +-1.8 ms, stop overlapping {3.6e-3 / smear:.0f} s after 12:00")
    assert round(1000 * (unix(end) - unix(start))) == -994
