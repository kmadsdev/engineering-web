# Exercise 2: a lot every 3 seconds. Thora copies all there is in 4 seconds. Is she "level" with Ragnar, and does she stay on the list?
from step1 import Clerk
from step2 import Timed

class Fair(Timed):
    """Kafka's second rule: whoever now has what the leader had at the last question was level at that moment."""
    def __init__(self, leader, followers):
        super().__init__(leader, followers)
        self.last = {f: (0, 1) for f in followers}    # when each one asked last, and where the leader's book ended then
    def fetch(self, f):
        then, end_then = self.last[f]
        super().fetch(f)
        if self.asked[f] >= end_then:
            self.level[f] = max(self.level[f], then)
        self.last[f] = (self.now, self.leader.end())

def run(make):
    ragnar, thora = Clerk("Ragnar"), Clerk("Thora")
    p, worst, left = make(ragnar, [thora]), 0, None
    p.fetch(thora)
    for p.now in range(1, 121):
        if p.now % 3 == 0:
            p.sell("a lot")
        if p.now % 4 == 0:
            p.fetch(thora)
            worst = max(worst, ragnar.end() - thora.end())
        p.check()
        if thora not in p.in_sync and left is None:
            left = p.now
    return worst, left

for make in (Timed, Fair):
    worst, left = run(make)
    print(f"{make.__name__:<6} at most {worst} lines behind,", f"crossed off after {left} s" if left else "never crossed off")
