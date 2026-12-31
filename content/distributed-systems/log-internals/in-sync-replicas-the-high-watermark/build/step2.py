# Step 2: a clock and a list. Whoever hasn't been level with Ragnar for 30 seconds is crossed off.
from step1 import Clerk, Partition

class Timed(Partition):
    max_lag = 30
    def __init__(self, leader, followers):
        super().__init__(leader, followers)
        self.now = 0
        self.level = {f: 0 for f in followers}        # when each one last had everything
    def fetch(self, f):
        super().fetch(f)
        if self.asked[f] >= self.leader.end():
            self.level[f] = self.now
            if f not in self.in_sync:
                self.in_sync.append(f)                # back on the list
    def check(self):
        for f in self.followers:
            if f in self.in_sync and self.now - self.level[f] > self.max_lag:
                self.in_sync.remove(f)
        self.move_board()                             # a shorter list can move the board at once

def clock(second):
    return f"5:{second // 60:02d}:{second % 60:02d}"

def morning(p, thora_stops=10**9, isidor_stops=100, until=626):
    """A lot every 6 s from 5:00:00. Isidor needs 1 s for a line, Thora 4. Yields after each event."""
    thora, isidor = p.followers
    for f in p.followers:
        p.fetch(f)
    for p.now in range(until + 1):
        lot, rest = p.now // 6 + 1, p.now % 6
        if rest == 0:
            p.sell(f"lot {lot}")
            yield f"lot {lot} sold"
        if rest == 1 and lot <= isidor_stops:
            p.fetch(isidor)
            yield f"Isidor has {lot}"
        if rest == 4 and lot <= thora_stops:
            p.fetch(thora)
            yield f"Thora has {lot}"
        if p.now % 15 == 11:                          # the auction master looks up every 15 s
            before = len(p.in_sync)
            p.check()
            if len(p.in_sync) < before:
                yield "the list gets shorter"

if __name__ == "__main__":
    ragnar, thora, isidor = Clerk("Ragnar"), Clerk("Thora"), Clerk("Isidor")
    p = Timed(ragnar, [thora, isidor])
    print("time     what happens             R    T    I  board  list")
    for what in morning(p):
        if p.now >= 594:                              # from lot 100 on
            print(f"{clock(p.now)}  {what:<22}{ragnar.end() - 1:>4}{thora.end() - 1:>5}{isidor.end() - 1:>5}"
                  f"{ragnar.board - 1:>7}  {', '.join(c.name for c in p.in_sync)}")
