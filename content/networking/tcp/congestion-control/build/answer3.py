# Answer 3: the line puts a mark on a packet as soon as more than 40 are waiting, instead of filling up.
# Run: python3 answer3.py
from step1 import Line, HOME
from step2 import Reno

class Marking(Line):
    LEVEL = 40
    def __init__(self, **values):
        super().__init__(**values)
        self.marks = set()
    def arrive(self, sender, number):
        if self.waiting() > self.LEVEL:
            self.marks.add(number)
        super().arrive(sender, number)

class Reader(Reno):
    def news(self, number, lost):
        super().news(number, lost or number in self.line.marks)

for kind, place in ((Reno, Line), (Reader, Marking)):
    line = place(**HOME)
    sender = kind(line)
    line.run(60)
    trips = [trip for _, _, trip in sender.log]
    print(f"{place.__name__:8} {sender.done * 1448 * 8 / 60 / 1e6:5.1f} Mbit/s, round trip {1000 * sum(trips) / len(trips):4.0f} ms, "
          f"{line.dropped:4,} lost, {len(sender.cuts):3} cuts")
