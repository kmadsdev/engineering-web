# Step 5: two safe ways to change the list. "whistle": all come back first. "hand": street by street.
import sys
from step1 import NAMES
from step3 import FIRST_CALL, morning, twice
from step4 import PoliteChild, StrictKiosk

class Whistle(StrictKiosk):
    here = None                                               # who has come back, while a whistle is on
    def new_list(self, now, why):
        print(f"{now:>7,}  whistle, {why}")
        self.here = set()
    def call(self, name, number, now):
        answer = super().call(name, number, now)
        if answer == "UNKNOWN_MEMBER_ID" or self.here is None or name in self.here: return answer
        return "COME_BACK"
    def arrive(self, name, now):
        self.here.add(name)
        if self.here >= set(self.last_call):                  # the last one is here: only now a new list
            self.here = None
            super().new_list(now, f"{name} came last")

class HandOver(StrictKiosk):
    def __init__(self, names):
        super().__init__(names)
        self.holder = dict(self.owner)                        # who really has the street in hand
    def free(self, street):
        return self.holder[street] not in self.last_call      # given back, or its child is out
    def note(self, name, number, street, house, now):
        if name not in self.last_call: return "UNKNOWN_MEMBER_ID"
        if self.holder[street] != name: return "STALE_MEMBER_EPOCH"
        self.notebook[street] = house                         # an old list will do, for a street still in hand
        return "OK"

class Rider(PoliteChild):
    late, told, busy = {}, None, (0, 0)                       # longest wait per street; last answer; a slow house

    def step(self, now, papers):
        k = self.kiosk
        if self.silent: return
        if now % 3_000 == FIRST_CALL[self.name]: self.told = k.call(self.name, self.number, now)
        if self.busy[0] <= now < self.busy[1]: return         # she calls, but her hands are full
        if self.told == "COME_BACK":
            self.report(now)
            self.streets, self.told = {}, None
            k.arrive(self.name, now)
        elif isinstance(k, Whistle):
            if k.here is None and self.number != k.number: self.read_list()
        elif self.told == "NEW_LIST": self.hand_over(now)
        for s, house in self.streets.items():
            if house * 100 < now: self.late[s] = max(self.late.get(s, 0), now - house * 100)
        self.deliver(now, papers)
        if now % 1_500 == 0: self.report(now)

    def hand_over(self, now):
        k, self.number = self.kiosk, self.kiosk.number
        for s in [s for s in self.streets if k.owner[s] != self.name]:
            k.note(self.name, self.number, s, self.streets.pop(s), now)          # first the notebook
            k.holder[s] = None                                                   # then let go
        new = [s for s in k.owner if k.owner[s] == self.name and s not in self.streets]
        for s in filter(k.free, new):
            k.holder[s], self.streets[s] = self.name, k.notebook[s]
        if all(s in self.streets for s in new): self.told = None                 # or look again in a moment

def run(way, joins, slow):
    kiosk = Whistle(NAMES) if way == "whistle" else HandOver(NAMES)
    Rider.late = {}
    def event(now, team):
        if now == 0 and slow: team["Matteo"].busy = (45_000, 54_000)
        if now == 2_100 and not joins: team["Lorcan"].silent = True
        if now == 46_000 and joins:
            kiosk.join("Nadia", now)
            team["Nadia"] = Rider("Nadia", kiosk)
            team["Nadia"].streets, team["Nadia"].told = {}, kiosk.call("Nadia", 0, now)
    twice(morning(kiosk, event, 75_000, Rider)[1])
    return Rider.late

if __name__ == "__main__":
    late = run("whistle" if "whistle" in sys.argv else "hand", "join" in sys.argv, "slow" in sys.argv)
    for i, name in enumerate(NAMES):
        print(f"{name + ',':<8} streets of list 6, longest wait:", *(f"{late[s] / 1000:.1f} s" for s in range(3 * i, 3 * i + 3)))
