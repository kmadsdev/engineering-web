# How long does one change take while closed windows are still on the sheet? The rows take turns, the smallest of 40 rounds counts.
# Run: python3 leak_time.py
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import SafeIce

class Window:
    def __init__(self): self.measured = list(range(1000))
    def show(self, news): self.text = f"{news}: {sum(self.measured) / len(self.measured):.1f} cm"   # a mean of 1,000 values

COUNTS = [0, 100, 200, 300, 400, 500]
def subject(closed):
    ice = SafeIce(); keep = [Window() for _ in range(closed + 1)]        # one of them is still open
    for w in keep: ice.subscribe(w.show)
    return ice

def main():
    left, stayed = {n: subject(0) for n in COUNTS}, {n: subject(n) for n in COUNTS}
    best = {}
    for _ in range(40):
        for n in COUNTS:
            for name, ice in (("left", left[n]), ("stayed", stayed[n])):
                times = 50 if name == "left" else 1                       # a short one is repeated, or the clock is too coarse
                t0 = time.perf_counter()
                for _ in range(times): ice.set("carries")
                t = (time.perf_counter() - t0) / times
                best[name, n] = min(best.get((name, n), 1), t)
    print(f"Python {sys.version_info[0]}.{sys.version_info[1]}")
    print("closed windows   each one left   nobody left")
    for n in COUNTS:
        print(f"{n:14}{best['left', n] * 1e6:13.1f} us{best['stayed', n] * 1e6:11.0f} us")
    print(f"each forgotten window adds {(best['stayed', 500] - best['stayed', 0]) / 500 * 1e6:.1f} us to every change")
main()
