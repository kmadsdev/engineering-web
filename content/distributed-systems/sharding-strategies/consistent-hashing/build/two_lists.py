# Break it: Nora has the new list of dairies, Emil still has the old one. A day of the lake is a second here.
# python3 two_lists.py            the list reaches Emil three seconds late
# python3 two_lists.py announced  the list is announced first, and prices are cleared at both places
import sys
from step1 import FOUR, FIVE
from step2 import Ring

CACHE, BOOK = 0.25, 2.25                      # ms there and back: to a cache server, to the database
OLD, NEW = Ring(FOUR), Ring(FIVE)
KEY = "farm:7"


class Lake:
    def __init__(self):
        self.book = {KEY: 46}
        self.cards = {s: {} for s in FIVE}
        self.cards["cobalt"][KEY] = 46        # yesterday's card

    def read(self, t, who, ring):
        s = ring.owner(KEY)
        t += CACHE
        if KEY in self.cards[s]:
            self.say(t, who, f"reads {self.cards[s][KEY]} at {s}: hit")
        else:
            self.say(t, who, f"finds no card at {s}: miss")
            t += BOOK
            self.cards[s][KEY] = self.book[KEY]
            self.say(t + CACHE, who, f"has fetched {self.book[KEY]} from the book, a card is at {s} now")
        return self.cards[s][KEY]

    def write(self, t, who, price, rings):
        self.book[KEY] = price
        self.say(t + BOOK, who, f"writes {price} into the book")
        for n, s in enumerate(dict.fromkeys(r.owner(KEY) for r in rings), 1):
            self.cards[s].pop(KEY, None)
            self.say(t + BOOK + n * CACHE, who, f"throws the card at {s} away")

    def say(self, t, who, what):
        cards = " ".join(f"{s}={self.cards[s].get(KEY, '-')}" for s in ("cobalt", "ember"))
        print(f"{t:8.2f} ms  {who:4} {what:52} {cards}")


if __name__ == "__main__":
    lake, announced = Lake(), "announced" in sys.argv
    both = [OLD, NEW]
    lake.read(100, "Nora", NEW)
    lake.write(1100, "Emil", 49, both if announced else [OLD])
    lake.read(1200, "Emil", OLD)
    seen = lake.read(2100, "Nora", NEW)
    print("                  the price is 49, Nora saw", seen)
    print("                  t = 3000 ms: now Emil has the new list too")
    lake.read(3100, "Emil", NEW)
    lake.write(4100, "Emil", 52, both if announced else [NEW])
    print("                  t = 5000 ms: ember is switched off, everybody goes back to the old list")
    seen = lake.read(5100, "Nora", OLD)
    print("                  the price is 52, Nora saw", seen)
