# Step 2: a hundred people at the door, and one letter.
# Run: python3 step2.py, or python3 step2.py alone
import sys
import threading
import step1
from step1 import ask


class Edge(step1.Edge):
    together = True

    def __init__(self, name, inside):
        self.lock, self.trips, self.waiting = threading.RLock(), {}, 0
        super().__init__(name, inside)

    def fill(self, path, cookie):
        if not self.together:
            return super().fill(path, cookie)
        with self.lock:
            copy = self.drawer.get(path)
            if copy and copy.fresh():         # it came while this visitor was walking to the counter
                return copy
            trip = self.trips.get(path)
            first = trip is None
            if first:
                trip = self.trips[path] = {"back": threading.Event(), "copy": None}
            else:
                self.waiting += 1
        if first:
            try:
                trip["copy"] = super().fill(path, cookie)
            finally:
                with self.lock:
                    del self.trips[path]
                trip["back"].set()
            return trip["copy"]
        trip["back"].wait(15)
        with self.lock:
            self.waiting -= 1
        if trip["copy"] and (trip["copy"].status >= 500 or self.for_all(trip["copy"])):
            return trip["copy"]
        return super().fill(path, cookie)     # not meant for everybody: ask for this one alone


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["alone"]):
        sys.exit("say nothing, or: alone")
    Edge.together = sys.argv[1:] != ["alone"]
    door = threading.Event()

    class SlowOrigin(step1.Origin):
        def answer(self, path, cookie):
            copy = super().answer(path, cookie)
            door.wait(15)                     # Vienna is far away
            return copy

    vienna = SlowOrigin()
    shop = Edge("GRU1", vienna.port)
    people = [threading.Thread(target=ask, args=(shop.port, "/photo-42.jpg")) for _ in range(100)]
    for person in people:
        person.start()
    tick = threading.Event()
    while vienna.letters + shop.waiting < 100:     # until all hundred stand there or have a letter on its way
        tick.wait(.005)
    door.set()
    for person in people:
        person.join()
    print(f"100 visitors at once, letters to the origin: {vienna.letters}")
    assert vienna.letters == (1 if Edge.together else 100)
