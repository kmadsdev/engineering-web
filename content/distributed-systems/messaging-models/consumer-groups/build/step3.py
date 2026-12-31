# Step 3: the children ride. In each street one more house is due every 100 ms. Lorcan falls silent.
import sys
from collections import Counter
from step1 import NAMES, STREETS
from step2 import Kiosk
FIRST_CALL = {"Frida": 400, "Matteo": 1_900, "Lorcan": 1_100, "Uma": 2_600, "Nadia": 0}

class Child:
    def __init__(self, name, kiosk):
        self.name, self.kiosk, self.silent, self.streets = name, kiosk, False, {}
        self.read_list()

    def read_list(self):
        k = self.kiosk
        mine = [s for s in k.owner if k.owner[s] == self.name]
        self.streets = {s: self.streets.get(s, k.notebook[s]) for s in mine}   # new street: ask the notebook
        self.number = k.number

    def step(self, now, papers):
        if self.silent: return
        if now % 3_000 == FIRST_CALL[self.name] and self.kiosk.call(self.name, self.number, now) == "NEW_LIST":
            self.report(now)
            self.read_list()
        self.deliver(now, papers)
        if now % 1_500 == 0: self.report(now)

    def deliver(self, now, papers):
        for street in self.streets:
            for _ in range(3):                                # three times as fast as houses come due
                if self.streets[street] * 100 < now:
                    papers[street, self.streets[street]] += 1
                    self.streets[street] += 1

    def report(self, now):
        for street, house in self.streets.items():
            answer = self.kiosk.note(self.name, self.number, street, house, now)
            if answer != "OK": return self.refused(answer, street, house, now)

def morning(kiosk, event, end=60_000, child=Child):
    team, papers = {n: child(n, kiosk) for n in NAMES}, Counter()
    for now in range(0, end + 1, 100):
        for c in list(team.values()): c.step(now, papers)
        event(now, team)
        kiosk.look_at_the_clock(now)
    return team, papers

def twice(papers):
    for street in range(STREETS):
        houses = sorted(h for (s, h), n in papers.items() if s == street and n > 1)
        if houses: print(f"street {street}: two papers for houses {houses[0]} to {houses[-1]}, {len(houses)} in all")
    for street in range(STREETS):                             # and is anybody left without one?
        last = max(h for s, h in papers if s == street)
        assert all(papers[street, h] for h in range(last)), "a house was left out"

if __name__ == "__main__":
    kiosk = Kiosk(NAMES)
    def silent(now, team):
        if now == 2_100:
            team["Lorcan"].silent = True
            print(f"{now:>7,}  Lorcan falls silent. In street 8 the next house is {team['Lorcan'].streets[8]}, "
                  f"the notebook says {kiosk.notebook[8]}")
    def joins(now, team):
        if now == 10_000: kiosk.join("Nadia", now); team["Nadia"] = Child("Nadia", kiosk)
    twice(morning(kiosk, joins if "join" in sys.argv else silent)[1])
