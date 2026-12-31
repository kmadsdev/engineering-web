# step4.py: the giver loses its memory. Run it with: careless or careful
import sys
from step1 import Giver
from step2 import Clock, Holder


class Restarted(Giver):
    """Knows only the longest lease that was ever given, from its disk."""
    def __init__(self, longest, now):
        super().__init__()
        self.silent_until = now + longest

    def ask(self, who, length, now):
        if now < self.silent_until:
            return None                           # somebody may still be holding it
        return super().ask(who, length, now)


careful = sys.argv[1:] != ["careless"]
s1 = Holder("S1", Clock(), 200e-6)
s1.got(Giver().ask("S1", 10, 0.0), 0.0, 0.0006)
giver = Restarted(10 if careful else 0, now=2.0)  # crashed at 1 s, back at 2 s
print(f" 2.0 s  the giver is back and knows nothing. S1 goes on until {s1.until:.3f}")
for now in (2.5, 9.0, 12.0):
    yes = giver.ask("S2", 10, now)
    print(f"{now:4.1f} s  S2 asks: " + ("yes" if yes else "no, wait")
          + ("   <- TWO HOLDERS" if yes and now < s1.until else ""))
    if yes:
        break
assert not careful or now >= s1.until
