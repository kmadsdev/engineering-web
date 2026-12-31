# Step 2: four walks that survive a change, each in its own way.
# Run: python3 step2.py
from bisect import bisect_right, insort

from step1 import Walk


class Changed(Exception):
    pass


class Register:
    """Names in the order of the alphabet. It counts its changes and can be closed for them."""

    def __init__(self, names):
        self.names = sorted(names)
        self.changes = 0
        self.walkers = 0

    def _touch(self):
        if self.walkers:
            raise PermissionError("nobody moves while somebody counts")
        self.changes += 1

    def add(self, name):
        self._touch()
        insort(self.names, name)

    def remove(self, name):
        self._touch()
        self.names.remove(name)


def nobody_moves(register):
    register.walkers += 1
    try:
        yield from Walk(register.names)
    finally:
        register.walkers -= 1


def start_over(register):
    expected = register.changes
    for name in Walk(register.names):
        yield name
        if register.changes != expected:
            raise Changed("the register has changed, count again")


def photo(register):
    return Walk(list(register.names))


def by_name(register):
    names, place = register.names, 0
    while place < len(names):
        last = names[place]
        yield last
        place = bisect_right(names, last)


WAYS = [nobody_moves, start_over, photo, by_name]

if __name__ == "__main__":
    for way in WAYS:
        register = Register(["Ada", "Liv", "Mirja", "Valentin"])
        walk = way(register)
        print(f"{way.__name__:13}", next(walk), next(walk), "| Ada leaves |", end=" ")
        try:
            register.remove("Ada")
            print(*walk)
        except (Changed, PermissionError) as error:
            print(type(error).__name__ + ":", error)
