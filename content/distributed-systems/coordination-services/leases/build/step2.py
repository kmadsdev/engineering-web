# step2.py: two clocks. Run it with: scene, late or safe
import sys
from step1 import Giver


class Clock:
    """Shows `start` at real time 0 and runs `rate` times as fast as real time."""
    def __init__(self, rate=1.0, start=0.0):
        self.rate, self.start = rate, start

    def read(self, real):
        return self.start + real * self.rate

    def real(self, shown):                        # when will this clock show it?
        return (shown - self.start) / self.rate


class Holder:
    def __init__(self, name, clock, drift=0.0, count_from="question"):
        self.name, self.clock, self.count_from = name, clock, count_from
        self.share = (1 - drift) / (1 + drift)    # what two bad clocks leave of a length
        self.until = float("-inf")                # on my own clock

    def got(self, length, sent, received):        # both are readings of my own clock
        begin = sent if self.count_from == "question" else received
        self.until = max(self.until, begin + length * self.share)


def one_lease(length, there, back, holder, giver_clock):
    """Returns the real times at which the holder stops and the giver is free."""
    giver = Giver()
    answer = giver.ask(holder.name, length, giver_clock.read(there))
    holder.got(answer, holder.clock.read(0), holder.clock.read(there + back))
    return holder.clock.real(holder.until), giver_clock.real(giver.end)


def show(title, stops, free, unit):
    gap = free - stops
    print(f"{title:<34} holder stops {stops:9.4f}, giver free {free:9.4f}: "
          + (f"safe by {gap:.4f} {unit}" if gap >= 0 else f"TWO HOLDERS for {-gap:.4f} {unit}"))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "safe"
    slow, fast = Clock(1 - 200e-6, 5000.0), Clock(1 + 200e-6, 31.0)
    if what == "scene":                           # minutes after 7:00
        # bad: (1 - 1/23) / (1 + 1/23) = 55/60, so the band uses 55 minutes of its hour
        wall, watch, bad = Clock(55 / 60), Clock(), 1 / 23
        show("slow wall clock, counts 60", *one_lease(60, 0, 0, Holder("band", wall), watch), "min")
        show("good clock, from the answer", *one_lease(60, 2, 10, Holder("band", Clock(), 0, "answer"), watch), "min")
        show("slow wall clock, from 7:00, 55", *one_lease(60, 2, 10, Holder("band", wall, bad), watch), "min")
    elif what == "late":                          # the answer needs 0.6 s
        show("from the answer, perfect clocks", *one_lease(10, .0003, .5997, Holder("S1", Clock(), 0, "answer"), Clock()), "s")
        show("from the question, perfect clocks", *one_lease(10, .0003, .5997, Holder("S1", Clock()), Clock()), "s")
    else:                                         # the worst clocks that 200 ppm allow
        show("from the question, no margin", *one_lease(10, .0003, .0003, Holder("S1", slow), fast), "s")
        show("from the question, with margin", *one_lease(10, .0003, .0003, Holder("S1", slow, 200e-6), fast), "s")
