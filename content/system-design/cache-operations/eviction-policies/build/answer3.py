# Exercise 3: SIEVE. Like the dots, but nobody moves: newcomers stand at the new end, and the hand keeps its place.
from step1 import Untouched, show
from step4 import Dots
from step5 import Tray

class Sieve:
    def __init__(self, places):
        self.places, self.row, self.dot, self.hand = places, [], {}, 0    # row[0] came first
    def read(self, book):
        if book in self.dot:
            self.dot[book] = True
            return True
        if len(self.row) == self.places:
            while self.dot[self.row[self.hand]]:
                self.dot[self.row[self.hand]] = False
                self.hand = (self.hand + 1) % self.places
            del self.dot[self.row.pop(self.hand)]
            if self.hand == len(self.row):           # it was the newest: start again at the oldest
                self.hand = 0
        self.row.append(book)
        self.dot[book] = False
        return False

show(untouched=(Untouched, 20), dots=(Dots, 20), sieve=(Sieve, 20), tray=(Tray, 20))
