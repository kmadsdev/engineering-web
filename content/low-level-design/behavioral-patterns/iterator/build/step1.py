# Step 1: a place in something, kept for later.
# Run: python3 step1.py

class Walk:
    """Walks over a list. All it owns is one number."""

    def __init__(self, names):
        self.names = names
        self.place = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.place >= len(self.names):
            self.names = ()             # the end is for good, even if the list grows later
            raise StopIteration
        name = self.names[self.place]
        self.place += 1
        return name


if __name__ == "__main__":
    bus = ["Ada", "Liv", "Mirja", "Valentin"]
    first, second = Walk(bus), Walk(bus)
    print(next(first), next(first), next(second), "| places:", first.place, second.place)
    print("the rest of the first walk:", [name for name in first])
    print("once more:", [name for name in first])

    walk = Walk(bus)
    print(next(walk), next(walk), end=" ")
    bus.remove("Ada")
    print("| Ada leaves |", *walk)
