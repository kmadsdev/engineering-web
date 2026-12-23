# Break it: Henrik reads an encyclopedia from front to back, again and again. How many volumes may it have?
import random
from step1 import Untouched
from step3 import Strokes
from step4 import Dots
from step5 import Tray

class Blind:                                         # no rule at all: any book may go
    def __init__(self, places):
        self.places, self.shelf, self.dice = places, [], random.Random(1)
    def read(self, book):
        hit = book in self.shelf
        if not hit:
            if len(self.shelf) == self.places:
                self.shelf.pop(self.dice.randrange(self.places))
            self.shelf.append(book)
        return hit

rules = dict(untouched=Untouched, strokes=Strokes, dots=Dots, tray=Tray, blind=Blind)
print("volumes" + "".join(f"{name:>11}" for name in rules) + "   % found on the shelf of 20")
for volumes in (18, 20, 21, 25, 40):
    row = []
    for rule in rules.values():
        shelf, hits = rule(20), 0
        for i in range(400 * volumes):
            hit = shelf.read(i % volumes)
            hits += hit and i >= 200 * volumes       # count the second half only
        row.append(100 * hits / (200 * volumes))
    if volumes > 20:                                 # by hand: a volume survives each miss with 19/20, and h = 0.95 ** misses in one round
        assert abs(row[-1] / 100 - 0.95 ** (volumes * (1 - row[-1] / 100))) < 0.02
    print(f"{volumes:7}" + "".join(f"{h:11.0f}" for h in row))
