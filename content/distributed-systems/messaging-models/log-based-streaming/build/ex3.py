# Exercise 3: four helpers work on lines at the same time. How far may the bookmark move?
class Window:
    def __init__(self, bookmark):
        self.bookmark, self.done = bookmark, set()

    def finish(self, number):
        if number >= self.bookmark:                # an old line that's reported twice changes nothing
            self.done.add(number)
        while self.bookmark in self.done:          # move over finished lines, and stop at the first open one
            self.done.remove(self.bookmark)
            self.bookmark += 1
        return self.bookmark

if __name__ == "__main__":
    window = Window(812)
    for number in (813, 815, 812, 812, 814):
        print("line %d is finished: the bookmark is at %d, finished behind it: %s" % (number, window.finish(number), sorted(window.done)))
    assert window.bookmark == 816 and not window.done
