# Exercise 2: a goodbye (FIN) or a reset (RST) crosses the line out.
from step1 import APPS, OUT
from step4 import Door, clock, guest

class PoliteDoor(Door):
    def judge(self, way, p, now=0):
        verdict = super().judge(way, p, now)
        if verdict and p.flag in ("FIN", "RST"):     # a real table keeps the line a little longer
            del self.notebook[p[:5]]
        return verdict

for share in (0, 2, 1):                              # of every 2 guests, how many say goodbye
    door, refused = PoliteDoor([(APPS, 5432, 5432)], OUT, 500, 5 * 24 * 3600), None
    for n in range(1, 1001):
        now = int((n - 1) * 28.8)
        if door.judge("in", guest(n), now) is None and refused is None:
            refused = f"full at {clock(now)}, guest {n}"
        if n > 200 and (n - 200) % 2 < share:        # guests stay for 200 arrivals = 1.6 hours
            door.judge("in", guest(n - 200, "FIN"), now)
    print(f"{share} of 2 say goodbye: {len(door.notebook):>3} lines at {clock(now)}, {refused or 'never full'}")
