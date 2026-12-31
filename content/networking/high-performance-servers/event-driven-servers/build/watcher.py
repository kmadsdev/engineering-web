# Exercise 3: find out what blocks the loop. A second thread looks at the turn counter and prints where the loop stands.
# Run: python3 watcher.py
import sys, threading, time, traceback
from step1 import Tablet
from step3 import Ward

class WatchedWard(Ward):
    turns, asleep = 0, True
    def __init__(self):
        super().__init__(); ask = self.panel.select
        def select(): self.asleep = True; lamps = ask(); self.asleep = False; self.turns += 1; return lamps
        self.panel.select = select

def loop():
    while True: ward.turn()

ward = WatchedWard(); room = Tablet(ward.port); nurse = threading.Thread(target=loop, daemon=True); nurse.start()
room.send("water\n"); print(room.line()); room.send("heart\n")
while True:
    before = ward.turns; time.sleep(0.03)
    if ward.turns == before and not ward.asleep: break   # the same turn, and it isn't waiting for anybody
stack = traceback.extract_stack(sys._current_frames()[nurse.ident])
print("stuck in:", " > ".join(f.name for f in stack if f.name in ("listen", "work", "handle", "heart"))); print(room.line())
