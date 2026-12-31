# Exercise 2: Lorcan says goodbye. He notes his houses and leaves the list himself.
from step1 import NAMES
from step3 import morning, twice
from step5 import HandOver, Rider

class Goodbye(HandOver):
    def leave(self, name, now):
        del self.last_call[name]
        self.new_list(now, f"{name} says goodbye")

kiosk = Goodbye(NAMES)
def event(now, team):
    if now == 2_100:
        team["Lorcan"].report(now)                            # first the notebook, then the goodbye
        kiosk.leave("Lorcan", now)
        team["Lorcan"].silent = True
twice(morning(kiosk, event, 20_000, Rider)[1])
print("streets 6 to 8, longest wait:", *(f"{Rider.late[s] / 1000:.1f} s" for s in (6, 7, 8)))
