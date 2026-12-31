# Good news and bad news, measured: a test prefix of RIPE NCC, withdrawn at 14:00 and announced at 16:00 UTC.
# Run: python3 beacon.py, or for the values of the graph: python3 beacon.py curve. Reads beacon.txt next to it.
import sys
from pathlib import Path

parts, routers = {}, None
for line in Path(__file__).with_name("beacon.txt").read_text().splitlines():
    if line.startswith("["):
        routers = parts.setdefault(line[1:].split()[0], [])
    elif line[:1].isdigit():
        steps = [(step + ":").split(":") for step in line.split()[1:]]
        routers.append([(-1 if t == "start" else int(t), int(n), path) for t, n, path, *_ in steps])

def holding(routers, second):                           # how many have a way at this moment
    return sum(([n for t, n, _ in r if t <= second] or [0])[-1] > 0 for r in routers)

down, up = parts["withdrawn"], parts["announced"]
if sys.argv[1:] == ["curve"]:
    for t in range(0, 361):
        print(t, holding(up, t), holding(down, t))
elif sys.argv[1:]:
    sys.exit("Say nothing, or: curve")
else:
    final, first = holding(up, 1200), holding(down, 0)
    print(f"announced: {final} routers have the way in the end")
    for share in (0.5, 0.9, 0.99):
        print(f"  {share:4.0%} of them after {next(t for t in range(1200) if holding(up, t) >= share * final):3} s")
    print(f"withdrawn: {first} routers had a way before")
    most = max(holding(down, t) for t in range(1200))
    print(f"  {most} at the most, while old ways are passed around")
    for share in (0.5, 0.1, 0.01):
        print(f"  at most {share:3.0%} of {first} left after {next(t for t in range(1200) if all(holding(down, u) <= share * first for u in range(t, 1200))):3} s")
    median = lambda values: sorted(values)[len(down) // 2]
    news = [[path for t, n, path in r if n and t >= 0] for r in down]
    print(f"  after the end of the prefix a router sent (medians) {median(map(len, news))} announcements,",
          f"{median(sum('=' not in p for p in r) for r in news)} with something new,",
          f"with {median(len({p.strip('=') for p in r}) for r in news)} different paths")
    longest = lambda r: max((n for t, n, _ in r if t >= 0), default=0)
    had = [r[0][1] for r in down if r[0][0] == -1]
    held = [longest(r) for r in down if longest(r)]
    print(f"  names in the way: {sum(had) / len(had):.1f} before, {sum(held) / len(held):.1f} in the longest one after it (means)")
    print("the router in Tokyo:", ", ".join(f"{t} s: {n or 'none'}" for t, n, _ in down[106] if t >= 0))
