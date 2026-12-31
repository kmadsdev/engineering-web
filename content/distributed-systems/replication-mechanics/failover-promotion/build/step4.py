# Step 4: the monitor has a second line, to the power switch of L. No promotion before the switch has answered "off".
import sys
from step3 import EpochNight

class FencedNight(EpochNight):
    switch_answers = True
    def fence(self, t):
        if self.switch_answers: self.L.on = False; self.say(t, "the power switch answers: L is off"); return
        self.plan = {}; self.missed = -10**9; self.say(t, "the power switch doesn't answer. No promotion, a human is called")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    night = FencedNight()
    if mode == "noswitch": night.switch_answers = False          # the second line is dead as well
    if mode in ("hasty", "patient"): night.back = 5              # the line is only silent for 5 s
    if mode == "hasty": night.misses = 1                         # and one unanswered question is enough
    lost = night.run() and print() or night.check()
    assert len(lost) == {"": 2 + 11, "noswitch": 0, "hasty": 2 + 3, "patient": 0}[mode]
