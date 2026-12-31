# Do the shares depend on who begins when, or on how simple this page's BBR is?
# Run: python3 starts.py          (queue of 650 packets, minutes 2 to 4, about half a minute)
#      python3 starts.py pair     (two equal CUBICs over 16 minutes)
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Line, HOME
from step2 import Reno
from step3 import Cubic
from step4 import Bbr

class Nearer(Bbr):
    """Nearer to tcp_bbr.c: a cycle begins at a random step, a push lasts until 1.25 times the product is
    under way, a drain ends when the queue is gone, and a look lasts 200 ms after only 4 are left."""
    dice, quiet = random.Random(1), None
    def news(self, number, lost):
        self.hurt = lost > 0
        super().news(number, lost)
    def begin(self, now):
        self.phase, self.phase_at = self.dice.choice((0, 2, 3, 4, 5, 6, 7)), now
    def steer(self, now, new_round, expired):
        fit, under_way = self.best * self.least, len(self.under_way)
        if self.state == "look":
            if self.quiet is None:
                self.quiet = (now, self.rounds) if under_way <= 4 else None
            elif now - self.quiet[0] >= 0.2 and self.rounds > self.quiet[1]:
                self.state, self.quiet, self.least_at = "cruise", None, now
                self.begin(now)
        elif self.state == "cruise" and expired:
            self.state, self.gain = "look", 1
        elif self.state == "cruise":
            over, gain = now - self.phase_at > self.least, self.GAINS[self.phase]
            if gain == 1 and over or gain > 1 and over and (under_way >= 1.25 * fit or self.hurt) \
                    or gain < 1 and (over or under_way <= fit):
                self.phase, self.phase_at = (self.phase + 1) % 8, now
            self.gain = self.GAINS[self.phase]
        else:
            super().steer(now, new_round, expired)
            if self.state == "cruise":
                self.begin(now)

if sys.argv[1:] == []:
    print("first sender     BBR             BBR begins at   the first one's share")
    for first, bbr, start in ((Cubic, Bbr, 0), (Cubic, Bbr, 7.3), (Cubic, Nearer, 0), (Reno, Bbr, 7.3)):
        line = Line(**HOME)
        senders = [first(line)]
        line.at(start, lambda: senders.append(bbr(line)))
        line.run(60)
        before = [s.done for s in senders]
        line.run(240)
        a, b = (s.done - x for s, x in zip(senders, before))
        print(f"{first.__name__:16} {'this page' if bbr is Bbr else 'nearer to Linux':15} {start:12} s {a / (a + b):15.0%}")
elif sys.argv[1:] == ["pair"]:
    line = Line(**HOME)                           # how much do two equal ones swing? The first minute isn't counted
    senders = [Cubic(line)]
    line.at(20.7, lambda: senders.append(Cubic(line)))
    line.run(60)
    shares = []
    for stretch in range(4):
        before = [s.done for s in senders]
        line.run(line.now + 240)
        a, b = (s.done - x for s, x in zip(senders, before))
        shares.append(f"{a / (a + b):.0%}")
    print("two equal CUBICs, the first one's share in four stretches of four minutes:", ", ".join(shares))
else:
    sys.exit("python3 starts.py   or   python3 starts.py pair")
