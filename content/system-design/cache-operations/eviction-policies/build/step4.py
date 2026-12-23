# Step 4: paper dots. A read sticks a dot on the book. The hand goes round and takes dots off until it finds a book without.
from step1 import Untouched, show
from step3 import Strokes

class Dots:                                          # CLOCK, also called second chance
    def __init__(self, places):
        self.places, self.shelf, self.dot, self.where, self.hand = places, [], [], {}, 0
    def read(self, book):
        i = self.where.get(book)
        if i is not None:
            self.dot[i] = True                       # all the work of a hit: one bit
            return True
        if len(self.shelf) < self.places:
            self.where[book] = len(self.shelf)
            self.shelf.append(book)
            self.dot.append(False)
            return False
        while self.dot[self.hand]:                   # a dot is good for one more round
            self.dot[self.hand] = False
            self.hand = (self.hand + 1) % self.places
        i = self.hand
        del self.where[self.shelf[i]]
        self.shelf[i], self.where[book] = book, i    # the newcomer takes the place, without a dot
        self.hand = (i + 1) % self.places
        return False

if __name__ == "__main__":
    show(untouched=(Untouched, 20), fading=(Strokes, 20, 200), dots=(Dots, 20))
