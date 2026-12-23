# Step 5: a tray for newcomers. Only a book that's asked for a second time gets a place on the shelf.
from step1 import Untouched, show
from step3 import Strokes
from step4 import Dots

class Tray:                                          # the idea of 2Q and S3-FIFO
    def __init__(self, places, tray=2, slip=40):
        self.tray, self.slip = {}, {}                # the tray holds books, the slip only the titles that left it
        self.tray_places, self.slip_lines = tray, slip
        self.shelf = Dots(places - tray)
    def read(self, book):
        if book in self.shelf.where:
            return self.shelf.read(book)
        hit = book in self.tray
        if hit or book in self.slip:                 # the second time: now it has earned a place
            self.tray.pop(book, None)
            self.slip.pop(book, None)
            self.shelf.read(book)
            return hit
        if len(self.tray) == self.tray_places:
            old = next(iter(self.tray))              # first in, first out
            del self.tray[old]
            self.slip[old] = True
            if len(self.slip) > self.slip_lines:
                del self.slip[next(iter(self.slip))]
        self.tray[book] = True
        return False

if __name__ == "__main__":
    show(untouched=(Untouched, 20), fading=(Strokes, 20, 200), dots=(Dots, 20), tray=(Tray, 20))
