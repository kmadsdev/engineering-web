"""Step 4: one new key, in the tight strip and in a strip with room."""
from array import array
from step1 import FLATS, KEYS
from step2 import row, strip

def add_tight(graph, u, v):                                # returns how many numbers it moved or changed
    offsets, targets = graph
    at = offsets[u + 1]
    targets.insert(at, v)                                  # everything behind it moves down one line
    for w in range(u + 1, len(offsets)):
        offsets[w] += 1
    return (len(targets) - 1 - at) + (len(offsets) - 1 - u)

class Roomy:
    """Each flat has its own piece of the strip, with free lines at its end."""
    def __init__(self, graph, room=1):
        n = len(graph[0]) - 1
        self.start, self.used, self.size, self.targets = [], [], [], array("i")
        for u in range(n):
            keys = row(graph, u)
            self.start.append(len(self.targets))
            self.used.append(len(keys))
            self.size.append(len(keys) + room)
            self.targets.extend(keys + [-1] * room)        # -1: a free line

    def row(self, u):
        return list(self.targets[self.start[u]:self.start[u] + self.used[u]])

    def add(self, u, v):
        moved = 0
        if self.used[u] == self.size[u]:                   # full: move this row to the end, twice as large
            keys = self.row(u)
            self.start[u], self.size[u] = len(self.targets), 2 * self.size[u]
            self.targets.extend(keys + [-1] * (self.size[u] - len(keys)))
            moved = len(keys)
        self.targets[self.start[u] + self.used[u]] = v
        self.used[u] += 1
        return moved

if __name__ == "__main__":
    tight, roomy = strip(FLATS, KEYS), Roomy(strip(FLATS, KEYS))
    for u, v in [(0, 2), (0, 6)]:
        print(f"flat {u} gets a key of flat {v}: tight strip changes {add_tight(tight, u, v)} numbers, "
              f"strip with room moves {roomy.add(u, v)}")
    assert all(sorted(row(tight, u)) == sorted(roomy.row(u)) for u in range(FLATS))
    print("tight ", *tight[1])
    print("roomy ", *("." if t < 0 else t for t in roomy.targets))
