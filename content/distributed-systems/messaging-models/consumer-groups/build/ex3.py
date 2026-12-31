# Exercise 3: a badge. Lorcan is away for a while, and comes back under the same name with an empty pocket.
import sys
from step1 import NAMES
from step3 import morning, twice
from step5 import HandOver, Rider

away = int(sys.argv[1]) if len(sys.argv) > 1 else 20          # seconds
kiosk = HandOver(NAMES)
def event(now, team):
    if now == 2_100:
        team["Lorcan"].report(now)                            # a clean end: he notes his houses, but says no goodbye
        team["Lorcan"].silent = True
    if now == 2_100 + away * 1000:
        if "Lorcan" not in kiosk.last_call: kiosk.join("Lorcan", now)
        else: print(f"{now:>7,}  Lorcan shows his badge. List {kiosk.number} still holds")
        fresh = Rider("Lorcan", kiosk)                        # he remembers nothing, and asks the notebook
        if kiosk.holder[8] != "Lorcan": fresh.streets, fresh.told = {}, "NEW_LIST"
        team["Lorcan"] = fresh
_, papers = morning(kiosk, event, 90_000, Rider)
twice(papers)
print("streets 6 to 8, longest wait:", *(f"{Rider.late[s] / 1000:.1f} s" for s in (6, 7, 8)))
