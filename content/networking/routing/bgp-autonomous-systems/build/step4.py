# Step 4: a clock. Messages take time, and a village tells the same neighbor something new at most every 30 s.
# Run: python3 step4.py, or with another pause: python3 step4.py 0
import sys
from heapq import heappop, heappush
from step2 import Net

WAY = {("Arden", "Brook"): 5, ("Arden", "Fenn"): 5, ("Brook", "Corrie"): 10, ("Corrie", "Dunmore"): 120,
       ("Corrie", "Elder"): 120, ("Dunmore", "Elder"): 5, ("Dunmore", "Fenn"): 110, ("Elder", "Fenn"): 110}   # ms
WORK = 50                                               # ms until a router has compared and written

class Timed(Net):
    def __init__(self, pause=30_000, **more):
        super().__init__(**more)
        self.now, self.pause, self.events, self.ready, self.waiting = 0, pause, [], {}, {}
        self.log, self.count = [], 0

    def at(self, when, what, *args):
        self.count += 1
        heappush(self.events, (when, self.count, what, args))

    def send(self, me, to, way):
        if (me, to) not in self.waiting:                # nothing waits yet: now, or when the pause is over
            when = max(self.now, self.ready.get((me, to), 0))
            self.at(when, self.leave, me, to)
        self.waiting[me, to] = way                      # only the newest news will travel

    def leave(self, me, to):
        way = self.waiting.pop((me, to))
        self.ready[me, to] = self.now + self.pause
        self.at(self.now + WAY[tuple(sorted((me, to)))] + WORK, self.receive, me, to, way)

    def tell(self, me):
        choice = self.best(me)
        self.log.append((self.now, me, choice and (me,) + choice[1]))
        super().tell(me)

    def play(self, start, change):
        self.now, first = start, len(self.log)
        change()
        while self.events:
            self.now, _, what, args = heappop(self.events)
            what(*args)
        return [(t - start, me, way) for t, me, way in self.log[first:]]

def run(pause):
    net = Timed(pause)
    good = net.play(0, lambda: (net.owners.add("Arden"), net.tell("Arden")))
    bad = net.play(3_600_000, lambda: (net.owners.remove("Arden"), net.tell("Arden")))
    return good, bad

if __name__ == "__main__":
    if len(sys.argv) > 2 or sys.argv[1:] and not (sys.argv[1].isascii() and sys.argv[1].isdigit()):
        sys.exit("Give me the pause in whole seconds, such as 30")
    pause = int(sys.argv[1]) if sys.argv[1:] else 30
    for title, log in zip(("Arden announces Salt Bay", "An hour later Arden takes it back"), run(pause * 1000)):
        print(title)
        for t, me, way in log:
            print(f"  {t / 1000:7.3f} s  {me:8} {', '.join(way) if way else 'no way'}")
