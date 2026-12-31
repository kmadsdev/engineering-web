# Step 5: two senders share one line. Who gets how much?
# Run: python3 step5.py cubic bbr 650        (first sender, second sender, places in the queue)
import sys
from step1 import Line, HOME
from step2 import Reno
from step3 import Cubic
from step4 import Bbr

class Faraway(Cubic):
    way = 0.200                                                  # the same rules, but 200 ms instead of 40

KINDS = {"reno": Reno, "cubic": Cubic, "bbr": Bbr, "faraway": Faraway}

def share(kinds, room, seconds=180, warm=60):           # the first minute isn't counted: shares need time
    line = Line(**{**HOME, "room": room})
    senders = [kind(line) for kind in kinds]
    line.run(warm)
    before = [s.done for s in senders]
    line.run(warm + seconds)
    speeds = [(s.done - b) * 1448 * 8 / seconds / 1e6 for s, b in zip(senders, before)]
    return speeds, line, senders

def jain(speeds):                                                # 1 = all equal, 1/n = one has everything
    return sum(speeds) ** 2 / (len(speeds) * sum(x * x for x in speeds))

if __name__ == "__main__":
    if len(sys.argv) != 4 or not set(sys.argv[1:3]) <= set(KINDS) or not sys.argv[3].isdecimal():
        sys.exit("python3 step5.py cubic bbr 650     senders: " + ", ".join(KINDS))
    a, b, room = sys.argv[1], sys.argv[2], int(sys.argv[3])
    speeds, line, senders = share([KINDS[a], KINDS[b]], room)
    print(f"{a} {speeds[0]:.1f}, {b} {speeds[1]:.1f} Mbit/s, Jain's index {jain(speeds):.2f}, {line.dropped:,} lost")
