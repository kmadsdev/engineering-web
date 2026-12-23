# Step 3: pencil strokes. Out goes the book with the fewest. With fade, half of all strokes are rubbed out now and then.
from collections import Counter
from step1 import Untouched, show

class Strokes:                                       # LFU
    def __init__(self, places, fade=None):
        self.places, self.fade = places, fade
        self.shelf, self.strokes, self.reads = {}, Counter(), 0
    def read(self, book):
        self.reads += 1
        if self.fade and self.reads % self.fade == 0:
            for b in self.strokes:
                self.strokes[b] //= 2
        self.strokes[book] += 1                      # the strokes are IN the book, so they survive the cellar
        hit = book in self.shelf
        if not hit and len(self.shelf) == self.places:
            del self.shelf[min(self.shelf, key=lambda b: (self.strokes[b], self.shelf[b]))]
        self.shelf[book] = self.reads                # equal strokes: the one untouched for longest leaves
        return hit

if __name__ == "__main__":
    show(untouched=(Untouched, 20), strokes=(Strokes, 20), fading=(Strokes, 20, 200))
