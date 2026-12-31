# Step 5: a planned change. L is well, so it can help: it stops first, and F1 takes over when it has every line.
from step4 import FencedNight

class Planned(FencedNight):
    closed = False
    def monitor(self, t): pass                       # nobody is ill tonight
    def others(self, t): pass
    def accepts(self, t, server, who): return super().accepts(t, server, who) and not (self.closed and server is self.L)
    def happens(self, t):
        if t == 0: self.closed = True; self.say(t, f"L takes no more writes. It has {len(self.L.log)} lines, F1 has {len(self.F1.log)}")
    def copy(self, t):
        if not self.closed or self.address is not self.L: return super().copy(t)
        self.F1.log = self.L.log[:len(self.F1.log) + 1]          # the rest arrives, a line a second
        if len(self.F1.log) == len(self.L.log):
            self.say(t, f"F1 has all {len(self.F1.log)} lines"); self.new = self.F1; self.promote(t); self.redirect(t)

if __name__ == "__main__":
    night = Planned().run(end=10); print()
    assert night.check() == [] and night.L.log == night.F1.log[:42]
