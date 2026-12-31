# Step 2: L doesn't die. Only its line is cut, from second 0 to 35. A payout job in L's own building goes on writing there.
from step1 import Night

class CutNight(Night):
    back = 35                                        # when the line works again
    cut = False
    def reachable(self, server): return server.on and not (self.cut and server is self.L)
    def accepts(self, t, server, who): return server.on if who == "job" else self.reachable(server)
    def happens(self, t):
        if t == 0: self.cut = True; self.say(t, f"the line to L is cut. L is well and has {len(self.L.log)} lines")
        if t == self.back - 1: self.cut = False      # works from the next second on
    def others(self, t):
        if t >= 1: self.write(t, "job", self.L)      # its connection never leaves the building
    def compare(self):
        a, b = self.L.log, self.address.log
        same = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        print(f"Both logs are the same up to line {same}. After that L has {len(a) - same} lines, {self.address.name} has {len(b) - same}:")
        for i in (same, same + 1): print(f"  line {i + 1}:  L \"{a[i]}\"   {self.address.name} \"{b[i]}\"")

if __name__ == "__main__":
    night = CutNight().run(); print()
    night.compare(); print()
    assert len(night.check()) == 2 + 36
