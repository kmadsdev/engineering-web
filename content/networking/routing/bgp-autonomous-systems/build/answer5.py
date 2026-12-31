# Exercise 5: Arden writes its name several times, first toward Brook, then toward Fenn. Who changes?
# Run: python3 answer5.py
from step2 import Net

class Repeats(Net):
    def __init__(self, toward, times):
        super().__init__()
        self.toward, self.times = toward, times

    def send(self, me, to, way):
        if (me, to) == ("Arden", self.toward) and way:
            way = way * self.times
        super().send(me, to, way)

def neighbors(net):
    return {v: net.best(v)[0] for v in net.names}

normal = neighbors(Net().claim("Arden"))
for toward in ("Brook", "Fenn"):
    for times in range(1, 9):
        now = neighbors(Repeats(toward, times).claim("Arden"))
        moved = [f"{v} now goes by {now[v]}" for v in now if now[v] != normal[v]]
        if moved or times == 8:
            print(f"toward {toward}, {times} times: {', '.join(moved) or 'nobody moves'}")
            break
