# A heap that knows where everything lies: change and remove in the middle, any number of children. Run: python3 step5.py
import random

class IndexedHeap:
    def __init__(self, children=4):
        self.d, self.heap, self.place = children, [], {}   # heap: (time, name), place: name -> index

    def _put(self, i, entry):
        self.heap[i], self.place[entry[1]] = entry, i      # the only line that writes into the heap

    def _settle(self, i, entry):
        """Place i is a hole. Move it up or down until entry fits into it."""
        while i > 0 and entry[0] < self.heap[(i - 1) // self.d][0]:
            up = (i - 1) // self.d
            self._put(i, self.heap[up])
            i = up
        while self.d * i + 1 < len(self.heap):
            below = range(self.d * i + 1, min(self.d * i + self.d + 1, len(self.heap)))
            child = min(below, key=lambda c: self.heap[c][0])
            if not self.heap[child][0] < entry[0]:
                break
            self._put(i, self.heap[child])
            i = child
        self._put(i, entry)

    def set(self, name, time):
        """Add a name, or change its time."""
        if name not in self.place:
            self.heap.append(None)
            self.place[name] = len(self.heap) - 1
        self._settle(self.place[name], (time, name))

    def remove(self, name):
        i, last = self.place.pop(name), self.heap.pop()    # an unknown name: KeyError
        if last[1] != name:
            self._settle(i, last)                          # the last one can sink from here, or climb

    def pop(self):
        time, name = self.heap[0]
        self.remove(name)
        return time, name

if __name__ == "__main__":
    for d in (2, 3, 4, 8):
        rng, heap, truth, done = random.Random(d), IndexedHeap(d), {}, 0
        for _ in range(60_000):
            name, dice = rng.randrange(500), rng.random()
            if dice < 0.6:
                truth[name] = rng.randrange(10_000)
                heap.set(name, truth[name])
            elif dice < 0.8 and name in truth:
                del truth[name]
                heap.remove(name)
            elif truth:
                time, name = heap.pop()
                assert time == min(truth.values()) == truth.pop(name)
            assert len(heap.heap) == len(truth) == len(heap.place)
            done += 1
        assert all(heap.heap[i] == (truth[name], name) for name, i in heap.place.items())
        print(f"{d} children: {done:,} random steps agree with a plain dictionary")
    yard = IndexedHeap(2)
    for time, name in ((20, "yellow"), (50, "orange"), (35, "brown"), (245, "blue"), (75, "violet"), (160, "red"), (45, "gray")):
        yard.set(name, time)
    yard.set("blue", 40)
    yard.remove("red")
    print("blue moved to 40, red removed:", *[yard.pop() for _ in range(6)])
