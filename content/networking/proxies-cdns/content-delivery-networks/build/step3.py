# Step 3: a drawer with six places, and the rule of the second time.
# Run: python3 step3.py, or python3 step3.py all
import sys
from collections import OrderedDict
import step1
import step2
from step1 import ask


class Edge(step2.Edge):
    places, second_time = 6, True

    def __init__(self, name, inside):
        self.seen = OrderedDict()             # names only, for the last 1,000 strangers
        super().__init__(name, inside)
        self.drawer = OrderedDict()

    def answer(self, path, cookie):
        copy = super().answer(path, cookie)
        with self.lock:
            if path in self.drawer:
                self.drawer.move_to_end(path)          # just used: to the front of the drawer
        return copy

    def keep(self, path, copy):
        with self.lock:
            if path in self.seen or not self.second_time:
                super().keep(path, copy)
            self.seen[path] = True                     # the first time only the name is written down
            while len(self.seen) > 1000:
                self.seen.popitem(last=False)
            while len(self.drawer) > self.places:
                self.drawer.popitem(last=False)        # the one that nobody has used for longest


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["all"]):
        sys.exit("say nothing, or: all")
    Edge.second_time = sys.argv[1:] != ["all"]
    vienna = step1.Origin()
    shop = Edge("GRU1", vienna.port)
    wishes = []
    for month in range(20):
        wishes += ["/cantata", "/requiem", "/carols"] + [f"/rarity-{month}-{i}" for i in range(4)]
    hits = sum("hit" in ask(shop.port, wish).headers["Cache-Status"] for wish in wishes)
    print(f"{len(wishes)} wishes, from the drawer: {hits}, letters to the origin: {vienna.letters}")
    assert hits == (54 if Edge.second_time else 0) and hits + vienna.letters == 140
