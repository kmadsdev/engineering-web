# Step 2: Carmen. Two for each bell at first, half after a missing one, then one more per round (Reno).
# Run: python3 step2.py            (the home line, 120 s)
#      python3 step2.py mill       (the olive mill, 30 minutes)
import sys
from step1 import Line, Sender, HOME, MILL

class Reno(Sender):
    keep = 0.5                                                  # what's left of the window after a loss
    def __init__(self, line, window=10):
        super().__init__(line, window)
        self.limit, self.cut_at, self.log = float("inf"), 0, []
        self.heard = -1
        self.watch()
    def news(self, number, lost):
        self.heard = self.line.now
        if lost and number - 1 > self.cut_at:                   # the last lost one was sent after the cut
            self.cut()
        elif self.window < self.limit:
            self.window += 1                                    # slow start: every bell allows one more
        else:
            self.grow()
        self.log.append((self.line.now, self.window, self.trip))
    def cut(self):
        self.window = self.limit = max(2, self.window * self.keep)
        self.cut_at = self.sent                                 # losses of older packets are the same news
        self.log.append((self.line.now, self.window, self.trip))
        self.cuts = getattr(self, "cuts", []) + [self.line.now]
    def grow(self):
        self.window += 1 / self.window                          # one more per round
    def watch(self):                                            # the last resort: nothing heard for 25 round trips
        pause = 25 * self.line.trip
        if self.under_way and self.line.now - self.heard >= pause:
            self.under_way.clear()
            self.limit, self.window, self.cut_at = max(2, self.window / 2), 1, self.sent
        self.fill()
        self.line.at(self.line.now + pause, self.watch)

def show(sender, times, unit=1.0):
    log, i = sender.log, 0
    for t in times:
        while i + 1 < len(log) and log[i + 1][0] <= t:
            i += 1
        yield t, log[i][1], log[i][2] * unit

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["mill"]):
        sys.exit("python3 step2.py   or   python3 step2.py mill")
    mill = sys.argv[1:] == ["mill"]
    line = Line(**(MILL if mill else HOME))
    carmen = Reno(line, 2 if mill else 10)
    line.run(1800 if mill else 120)
    print("   time   under way   bell after" if mill else "   time      window   round trip")
    for t, window, trip in show(carmen, (12, 26, 54, 80, 112, 130, 300, 600, 900) if mill else
                                (0.05, 0.1, 0.2, 0.3, 0.5, 1, 20, 60, 100), 1 if mill else 1000):
        print(f"{t:5} s {window:11.0f} {trip:10.0f} {'s' if mill else 'ms'}")
    print("cuts at", ", ".join(f"{t:.4g}" for t in carmen.cuts[:8]), "s")
    print(f"{carmen.done:,} arrived, {line.dropped:,} lost, the line was busy {carmen.done * line.serve / line.now:.1%} of the time")
