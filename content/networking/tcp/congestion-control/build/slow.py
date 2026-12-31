# The first second of a download on the home line, event by event (the slow motion of the page).
# Run: python3 slow.py            python3 slow.py mill
import math, sys
from step1 import Line, HOME, MILL
from step2 import Reno

class Watched(Line):
    first_lost = None
    def arrive(self, sender, number):
        before = self.dropped
        super().arrive(sender, number)
        if self.dropped > before and self.first_lost is None:
            self.first_lost = (self.now, number)

class Told(Reno):
    def cut(self):
        before, lost = self.window, self.line.dropped
        super().cut()
        self.told = getattr(self, "told", []) + [(self.line.now, before, self.window, lost)]

if __name__ == "__main__":
    mill = sys.argv[1:] == ["mill"]
    if sys.argv[1:] and not mill:
        sys.exit("python3 slow.py   or   python3 slow.py mill")
    line, unit, name = Watched(**(MILL if mill else HOME)), 1 if mill else 1000, "s" if mill else "ms"
    carmen = Told(line, 2 if mill else 10)
    print("  time   window   waiting   lost so far")
    for t in (0, 10, 20, 34, 60, 80, 100, 112, 130, 160, 180) if mill else (0, 40, 80, 120, 160, 200, 240, 280, 320, 360, 400, 480, 560, 601, 700, 801, 961, 1100):
        line.run((t + 0.5) / unit)
        print(f"{t:4} {name:2} {carmen.window:7.0f} {max(0, math.ceil(line.waiting()) - 1):9} {line.dropped:13,}")
    line.run(1400 if mill else 130)
    t, number = line.first_lost
    print(f"the first loss: number {number:,} finds the queue full at {t * unit:.0f} {name}")
    for t, before, after, lost in carmen.told:
        print(f"cut at {t * unit:,.0f} {name}: window {before:,.0f} becomes {after:,.0f}, {lost:,} lost by then")
