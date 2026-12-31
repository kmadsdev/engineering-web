# Step 3: CUBIC. After a loss keep 70 %, then follow a curve that is flat where it broke last time.
# Run: python3 step3.py        (Reno and CUBIC, 120 s each on the home line)
from step1 import Line, HOME
from step2 import Reno, show

class Cubic(Reno):
    keep, C = 0.7, 0.4
    top = last_top = start = 0.0
    def cut(self):
        before = self.window
        self.top = before * 0.85 if before < self.last_top else before    # below the last top: make room for others
        self.last_top, self.start = before, self.line.now
        super().cut()
        self.K = (max(0.0, self.top - self.window) / self.C) ** (1 / 3)   # seconds until the old top
        self.reno = self.window                                           # what Reno would have by now
    def grow(self):
        t = self.line.now - self.start + self.trip
        curve = self.C * (t - self.K) ** 3 + self.top
        self.reno += 3 * (1 - self.keep) / (1 + self.keep) / self.window
        goal = min(max(curve, self.reno), 1.5 * self.window)
        self.window += max(0.0, goal - self.window) / self.window

if __name__ == "__main__":
    runs = {}
    for kind in (Reno, Cubic):
        line = Line(**HOME)
        runs[kind] = (kind(line), line)
        line.run(120)
    print("   time   Reno's window   CUBIC's window")
    times = (1, 5, 10, 15, 20, 30, 60, 100)
    for a, b in zip(show(runs[Reno][0], times), show(runs[Cubic][0], times)):
        print(f"{a[0]:5} s {a[1]:15.0f} {b[1]:16.0f}")
    for kind, (sender, line) in runs.items():
        trips = [trip for _, _, trip in sender.log]
        print(f"{kind.__name__:6} {len(sender.cuts):2} cuts, {line.dropped:5,} lost, "
              f"{sender.done * 1448 * 8 / 120 / 1e6:.1f} Mbit/s, round trip {1000 * sum(trips) / len(trips):.0f} ms on average")
