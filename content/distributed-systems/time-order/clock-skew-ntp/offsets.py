# Simulated NTP exchanges: how wrong is the offset, and does the bound (half the round trip) hold?
# Run: python3 offsets.py     (no clock is read or set, all times in ms). "python3 offsets.py points" prints the dots of the graph
import math, random, sys
TRUE, BASE, SERVER = 50.400, 0.150, 0.050            # server ahead of client, empty one-way path, time in server

def exchange(out, back):
    t1 = 0.0                                         # client clock
    t2 = t1 + TRUE + out                             # server clock
    t3 = t2 + SERVER
    t4 = t3 - TRUE + back                            # client clock again
    return ((t2 - t1) + (t3 - t4)) / 2, (t4 - t1) - (t3 - t2)

random.seed(8)
N, MEAN = 100_000, 0.200                             # queueing per direction, exponential
path = lambda: BASE + random.expovariate(1 / MEAN)
if sys.argv[1:] == ["points"]:
    for _ in range(300):
        o, d = exchange(path(), path())
        print(f"{d:.3f} {o - TRUE:.3f}")
    sys.exit()

print("  out   back   offset   delay   error  (out-back)/2   bound")
for out, back in [(.30, .30), (.45, .15), (.15, .45), (.60, .00), (.45, 2.15)]:
    o, d = exchange(out, back)
    print(f"{out:5.2f} {back:6.2f} {o:8.3f} {d:7.3f} {o-TRUE:7.3f} {(out-back)/2:13.3f} {d/2:7.3f}")
one, best, broken = [], [], 0
for _ in range(N):
    eight = [exchange(path(), path()) for _ in range(8)]
    broken += sum(abs(o - TRUE) > d/2 + 1e-9 for o, d in eight)
    one.append(abs(eight[0][0] - TRUE))
    best.append(abs(min(eight, key=lambda x: x[1])[0] - TRUE))
one.sort(); best.sort()
print(f"\n{N:,} rounds of 8 exchanges, errors outside the bound: {broken}")
print("error in ms           median     p99")
print(f"one exchange          {one[N//2]:.3f}   {one[N*99//100]:.3f}")
print(f"same, by formula      {MEAN/2*math.log(2):.3f}   {MEAN/2*math.log(100):.3f}")
print(f"shortest delay of 8   {best[N//2]:.3f}   {best[N*99//100]:.3f}")
