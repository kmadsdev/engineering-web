# Exercise 1: look at the next element without taking it.
# Run: python3 ex1.py
class Peek:
    NOTHING = object()                  # no name of a child can be equal to it

    def __init__(self, source):
        self.walk = iter(source)
        self.kept = self.NOTHING

    def __iter__(self):
        return self

    def __next__(self):
        if self.kept is self.NOTHING:
            return next(self.walk)
        element, self.kept = self.kept, self.NOTHING
        return element

    def look(self, default=None):
        if self.kept is self.NOTHING:
            self.kept = next(self.walk, self.NOTHING)
        return default if self.kept is self.NOTHING else self.kept


if __name__ == "__main__":
    walk = Peek(["Ada", None, "Liv"])
    print(walk.look(), walk.look(), next(walk), next(walk), walk.look(), next(walk), walk.look("nobody"))
