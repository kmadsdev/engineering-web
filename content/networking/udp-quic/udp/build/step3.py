# "7, please": the missing notes are asked for. Run: python3 step3.py, or with one of the words last, generals
import sys

from step1 import mailbox
from step2 import Sky, clock, number

PATIENCE, TRIES, AHEAD = 400, 5, 64                         # two round trips, then ask again


class Fergus:
    def __init__(self, sky, box, to, count, end=True):
        self.sky, self.box, self.to, self.count, self.done = sky, box, to, count, False
        sky.home(box, self.read)
        for n in range(1, count + 1):
            sky.at(20 * (n - 1), sky.fly, box, f"NOTE {n}", to)
        if end:
            sky.at(20 * count, self.end, 1)

    def end(self, attempt):                                 # says how many there were, until somebody answers
        if self.done:
            return
        if attempt > TRIES:
            return print(f"{self.sky.now:4} ms  Fergus gives up. Does she have all? He can't know")
        self.sky.fly(self.box, f"END {self.count}", self.to)
        self.sky.at(self.sky.now + PATIENCE, self.end, attempt + 1)

    def read(self, data, sender):
        n = number(data, "PLEASE")
        if n and n <= self.count:
            self.sky.fly(self.box, f"NOTE {n}", self.to)
        self.done = self.done or data == b"DONE"


class Nerys:
    def __init__(self, sky, box, to):
        self.sky, self.box, self.to = sky, box, to
        self.notes, self.asked, self.total = {}, set(), None  # notes: number -> time of landing
        sky.home(box, self.read)

    def read(self, data, sender):
        n, end = number(data, "NOTE"), number(data, "END")
        if sender != self.to or not (n or end) or (n or end) > max(self.notes, default=0) + AHEAD:
            return                                          # a stranger, nonsense, or a number out of the blue
        if n in self.notes:
            return print(f"{self.sky.now:4} ms  {clock(self.sky.now)}  note {n} again, thrown away")
        if n:
            self.notes[n] = self.sky.now
        self.total = end or self.total
        for m in range(1, (end or n) + 1):
            if m not in self.notes and m not in self.asked:
                self.asked.add(m)
                self.ask(m, 1)
        if self.total and len(self.notes) == self.total:
            self.sky.fly(self.box, "DONE", self.to)

    def ask(self, m, attempt):
        if m in self.notes or attempt > TRIES:
            return
        print(f"{self.sky.now:4} ms  {clock(self.sky.now)}  \"{m}, please\"" + (f", attempt {attempt}" if attempt > 1 else ""))
        self.sky.fly(self.box, f"PLEASE {m}", self.to)
        self.sky.at(self.sky.now + PATIENCE, self.ask, m, attempt + 1)


def race(lost, slow=(), count=20, end=True):
    sky, pass_box, loft_box = Sky(lost, slow), mailbox(), mailbox()
    fergus = Fergus(sky, pass_box, loft_box.getsockname(), count, end)
    nerys = Nerys(sky, loft_box, pass_box.getsockname())
    sky.run()
    return fergus, nerys


if __name__ == "__main__":
    if sys.argv[1:] == ["last"]:
        for end in (False, True):
            fergus, nerys = race(["NOTE 20"], end=end)
            print("with END:   " if end else "without END:", len(nerys.notes), "notes, Nerys thinks the list is", "complete" if nerys.total == len(nerys.notes) else "... she can't say")
    elif sys.argv[1:] == ["generals"]:                      # every bird with "DONE" is caught
        print("Nerys has", len(race(["DONE"] * TRIES)[1].notes), "of 20 notes")
    else:
        fergus, nerys = race(["NOTE 7"], {"NOTE 1": 30})
        print(len(nerys.notes), "of 20 notes, note 7 landed at", nerys.notes[7], "ms =", clock(nerys.notes[7]))
