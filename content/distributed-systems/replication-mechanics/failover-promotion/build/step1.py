# Step 1: a leader, two followers and a monitor, on a clock of our own in seconds. At second 0 the leader's machine dies.
import sys

class Server:
    def __init__(self, name, behind):
        self.name, self.behind = name, behind       # behind: how many lines later than the leader
        self.log, self.epoch, self.on = [f"line {i}" for i in range(1, 41 - behind)], 1, True

class Night:
    asks, misses = 2, 5                              # a question every 2 s, five without an answer
    def __init__(self):
        self.L, self.F1, self.F2 = Server("L", 0), Server("F1", 2), Server("F2", 7)
        self.address, self.missed, self.plan = self.L, 0, {}      # address: where the clients send their writes
        self.yes, self.failed = [], []                            # what the clients remember
    def say(self, t, text): print(f"{t:>4} s  {text}")
    def write(self, t, who, server):
        if not self.accepts(t, server, who): self.failed.append((t, who)); return
        server.log.append(f"{who} at {t}"); self.yes.append((who, len(server.log), server.log[-1], server.name))
    def accepts(self, t, server, who): return server.on
    def reachable(self, server): return server.on    # for the monitor and for the other servers
    def copy(self, t):                               # the followers fetch what their leader has, each with its delay
        lead = self.address
        for f in (self.F1, self.F2):
            if f is not lead and self.reachable(lead): f.log = lead.log[:max(len(f.log), len(lead.log) - f.behind)]
    def monitor(self, t):
        if self.address is not self.L or self.plan or t % self.asks: return
        self.missed = 0 if self.reachable(self.L) else self.missed + 1
        if self.missed == self.misses:               # the last answer is due when the next question would go out
            down = t + self.asks
            self.plan = {down: self.verdict, down + 2: self.fence, down + 3: self.choose, down + 4: self.promote, down + 5: self.redirect}
    def verdict(self, t): self.say(t, f"L hasn't answered {self.misses} question{'s' * (self.misses > 1)}. It counts as dead")
    def fence(self, t): self.say(t, "(nobody looks after the old leader)")
    def choose(self, t):
        self.new = max((self.F1, self.F2), key=lambda s: len(s.log))
        self.say(t, f"F1 has {len(self.F1.log)} lines, F2 has {len(self.F2.log)}: {self.new.name}")
    def promote(self, t): self.new.epoch = 2; self.say(t, f"{self.new.name} becomes the leader, epoch 2")
    def redirect(self, t): self.address = self.new; self.say(t, f"the clients find {self.new.name}")
    def others(self, t): pass                        # step 2 needs it
    def happens(self, t):
        if t == 0: self.L.on = False; self.say(t, f"L dies. It has {len(self.L.log)} lines")
    def run(self, start=-1, end=36):
        for t in range(start, end + 1):
            step = self.plan.get(t)
            if step: step(t)
            self.write(t, "client", self.address)    # one write a second
            self.others(t); self.copy(t); self.happens(t); self.monitor(t)
        return self
    def check(self):                                 # hold every "yes" against the log of the leader that counts now
        lost = [y for y in self.yes if self.address.log[y[1] - 1:y[1]] != [y[2]]]
        print(f"The clients got {len(self.yes)} times yes and {len(self.failed)} times an error.")
        print(f"Yes, but not in {self.address.name}'s log: {len(lost)}")
        for who in sorted({y[0] for y in lost}):
            mine = [y for y in lost if y[0] == who]
            print(f"  {who}: {len(mine)}, from line {mine[0][1]} \"{mine[0][2]}\" to line {mine[-1][1]} \"{mine[-1][2]}\"")
        return lost

if __name__ == "__main__":
    night = Night().run(); print()
    assert len(night.check()) == 2
