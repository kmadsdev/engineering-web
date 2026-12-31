# What does it cost to put one vote where a power cut can't reach it? Run: python3 flushcost.py
# Appends the 24 bytes of a vote to a file, in four ways, and times each. The ways take turns, so that
# whatever else the computer does hits all of them.
import fcntl, os, tempfile, time

RECORD = bytes(24)
ROUNDS = 400
FULL = getattr(fcntl, "F_FULLFSYNC", None)            # macOS only: also empties the cache of the drive

def nothing(fd): pass
def full(fd): fcntl.fcntl(fd, FULL)

def fifty(fd):                                        # fifty votes share one flush
    for _ in range(49):
        os.write(fd, RECORD)
    (full if FULL else os.fsync)(fd)

ways = {"write": nothing, "write + fsync": os.fsync}
if FULL:
    ways["write + F_FULLFSYNC"] = full
ways["50 writes, one flush"] = fifty

with tempfile.TemporaryDirectory() as folder:
    files = {w: os.open(os.path.join(folder, str(i)), os.O_WRONLY | os.O_CREAT | os.O_APPEND)
             for i, w in enumerate(ways)}
    times = {w: [] for w in ways}
    for _ in range(ROUNDS):
        for way, finish in ways.items():
            start = time.perf_counter_ns()
            os.write(files[way], RECORD)
            finish(files[way])
            times[way].append((time.perf_counter_ns() - start) / 1000)

print(f"{ROUNDS} rounds, times in microseconds")
print(f"{'':22}" + "".join(f"{'p' + str(p):>10}" for p in (25, 50, 90, 99)) + "   p50 in each quarter of the run")
for way, t in times.items():
    quarters = [sorted(t[i:i + ROUNDS // 4])[ROUNDS // 8] for i in range(0, ROUNDS, ROUNDS // 4)]
    t = sorted(t)
    print(f"{way:22}" + "".join(f"{t[int(p / 100 * len(t))]:10,.1f}" for p in (25, 50, 90, 99))
          + f"   {min(quarters):,.0f} to {max(quarters):,.0f}")
one, many = (sum(t) / ROUNDS / 1000 for t in list(times.values())[-2:])
print(f"mean of one flush {one:.1f} ms: {1000 / one:,.0f} votes a second one by one, {50 * 1000 / many:,.0f} in groups of fifty")
if FULL:
    ratio = sorted(times["write + F_FULLFSYNC"])[ROUNDS // 2] / sorted(times["write + fsync"])[ROUNDS // 2]
    print(f"emptying the cache of the drive as well takes {ratio:.0f} times as long as fsync")
