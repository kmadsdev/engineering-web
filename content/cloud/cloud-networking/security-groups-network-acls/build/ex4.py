# Exercise 4: when the notebook is full, the line that was silent longest makes room.
from step1 import APPS, OUT
from step4 import Door, clock, guest

class MakesRoom(Door):
    crossed = None
    def judge(self, way, p, now=0):
        new = p.flag == "SYN" and p[:5] not in self.notebook
        if new and len(self.notebook) >= self.pages:
            self.crossed = min(self.notebook, key=self.notebook.get)
            del self.notebook[self.crossed]
        return super().judge(way, p, now)

door = MakesRoom([(APPS, 5432, 5432)], OUT, 500, 5 * 24 * 3600)
for n in range(1, 502):
    verdict = door.judge("in", guest(n), int((n - 1) * 28.8))
print(f"21:00  guest 501: {verdict}, {len(door.notebook)} lines")
print(f"       crossed out: guest {door.crossed[2] - 32768}")
print("21:01  guest 1 says 'me again':", door.judge("in", guest(1, "query"), 14460) or "NOTHING, no word")
