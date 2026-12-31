# Step 6: time instead of counting (RACK), and a probe for the last one (TLP), after RFC 8985.
# Run: python3 step6.py 20     python3 step6.py 18,19,20     python3 step6.py 7,7
import sys
from step1 import play, read
from step3 import LearningSender


class RackSender(LearningSender):
    def __init__(self, *args, **options):
        self.there, self.newest, self.trip = set(), 0, 200
        self.probing = self.asking = self.mixed = False
        self.mending = 0                             # what was out when the repair began
        super().__init__(*args, **options)

    def patience(self):                              # before the timer may ring, a probe asks
        self.asking = bool(self.estimate.srtt) and not (self.probing or self.tries or self.hole())
        return 2 * self.estimate.srtt if self.asking else super().patience()

    def hole(self):                                  # the cards already show what's missing
        return max(self.there, default=0) > self.upto

    def timeout(self):
        if self.asking:
            self.probing = True
            self.send(len(self.sent), "a probe, no news for two round trips")
            self.arm()
        else:
            super().timeout()

    def card(self, upto, also):
        fresh = set(range(self.upto + 1, upto + 1)).union(*(range(a, b + 1) for a, b in also)) - self.there
        for n in fresh:
            if len(self.sent[n]) == 1 and n < max(self.there, default=0):
                self.mixed = True                    # it came late, but it came: this path mixes the order
            left = self.sent[n][-1]
            if self.world.now - left >= 200 and left > self.newest:      # faster than the path: an older copy
                self.newest, self.trip = left, self.world.now - left     # the latest one that has arrived
        self.there |= fresh
        if upto > self.upto:
            self.probing = False
        super().card(upto, also)
        if self.asking and self.hole():              # no need to ask any more
            self.arm()
        self.look()

    def window(self):                                # how long a straggler may take
        sure = sum(1 for m in self.there if m > self.upto) >= 3 or self.mending > self.upto
        return 0 if sure and not self.mixed else 200 / 4

    def look(self):
        for n in range(self.upto + 1, len(self.sent) + 1):
            left = self.sent[n][-1]
            if n not in self.there and left < self.newest:
                due = left + self.trip + self.window()
                if due <= self.world.now:
                    self.mending = self.mending if self.mending > self.upto else len(self.sent)
                    self.send(n, f"sent {self.world.now - left:.0f} ms ago, and later ones are there")
                else:
                    self.world.at(due, self.look)


if __name__ == "__main__":
    play(RackSender, read(sys.argv[1] if len(sys.argv) > 1 else "20"))
