# Step 2: the kiosk. Who called and when, the list with its number, and the notebook. All times in ms.
from step1 import NAMES, STREETS, divide, show
PATIENCE = 45_000                                             # so long without a call, and a child is out

class Kiosk:
    def __init__(self, names):
        self.last_call = {name: 0 for name in names}
        self.number, self.owner = 6, divide(names, {})        # five lists hung here before
        self.notebook = {s: 0 for s in range(STREETS)}        # the next house of each street

    def new_list(self, now, why):
        self.number += 1
        self.owner = divide(list(self.last_call), self.owner)
        print(f"{now:>7,}  list {self.number}, {why}: {show(self.owner, self.last_call)}")

    def join(self, name, now):
        self.last_call[name] = now
        self.new_list(now, f"{name} is new")

    def call(self, name, number, now):                        # "I'm still here": the heartbeat
        if name not in self.last_call: return "UNKNOWN_MEMBER_ID"
        self.last_call[name] = now
        return "OK" if number == self.number else "NEW_LIST"

    def look_at_the_clock(self, now):
        for name, last in list(self.last_call.items()):
            if now - last >= PATIENCE:
                del self.last_call[name]
                self.new_list(now, f"{name} silent since {last:,}")

    def note(self, name, number, street, house, now):         # the commit. Nobody checks who's calling
        self.notebook[street] = house
        return "OK"

if __name__ == "__main__":
    kiosk = Kiosk(NAMES)
    print("      0  list 6:", show(kiosk.owner, NAMES))
    for now in range(0, 60_001, 100):
        for name, first in zip(NAMES, (400, 1_900, 1_100, 2_600)):
            if now % 3_000 == first % 3_000 and not (name == "Lorcan" and now > 2_100):
                kiosk.call(name, kiosk.number, now)
        kiosk.look_at_the_clock(now)
