# Step 4: Lorcan comes back with list 6 in his pocket. Now the kiosk looks at the number before it writes.
import sys
from step1 import NAMES
from step2 import Kiosk
from step3 import Child, morning, twice

class StrictKiosk(Kiosk):
    def note(self, name, number, street, house, now):
        if name not in self.last_call: return "UNKNOWN_MEMBER_ID"      # not on the list any more
        if number != self.number: return "ILLEGAL_GENERATION"          # on it, but holding an old list
        self.notebook[street] = house
        return "OK"

class OpenKiosk(Kiosk):
    def note(self, name, number, street, house, now):                  # writes whatever anybody says
        if street == 8 and house < self.notebook[8]:
            print(f"{now:>7,}  {name} sets street 8 BACK from {self.notebook[8]} to {house}")
        return super().note(name, number, street, house, now)

class PoliteChild(Child):
    def refused(self, answer, street, house, now):
        print(f"{now:>7,}  {self.name}, list {self.number}, street {street} next {house}: {answer}")
        if answer == "UNKNOWN_MEMBER_ID": self.silent = True           # stop at once
        else:
            if self.number < self.kiosk.number - 1: self.streets = {}  # missed a list: believe only the notebook
            self.read_list()

if __name__ == "__main__":
    kiosk = (OpenKiosk if "open" in sys.argv else StrictKiosk)(NAMES)
    def event(now, team):
        if now == 2_100: team["Lorcan"].silent = True
        if now == 50_000:
            team["Lorcan"].silent = False
            if "again" in sys.argv: kiosk.join("Lorcan", now)          # on the list again, but he rides by list 6
            print(f"{now:>7,}  Lorcan rides on in street 8 at house {team['Lorcan'].streets[8]}, "
                  f"Uma is at house {team['Uma'].streets[8]}")
    twice(morning(kiosk, event, 52_000, PoliteChild)[1])
