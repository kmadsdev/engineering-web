# Step 1: a plate with room for five. When it's full the cook waits, when it's empty the child waits.
from collections import deque
from threading import Condition, Lock, Thread

class Plate:
    def __init__(self, room):
        self.room, self.row = room, deque()
        self.lock = Lock()
        self.goods = Condition(self.lock)       # whoever is hungry waits here
        self.space = Condition(self.lock)       # the cook waits here

    def put(self, item):
        with self.lock:
            while len(self.row) == self.room:
                self.space.wait()
            self.row.append(item)
            self.goods.notify()

    def take(self):
        with self.lock:
            while not self.row:
                self.goods.wait()
            item = self.row.popleft()
            self.space.notify()
            return item

if __name__ == "__main__":
    plate = Plate(5)
    cook = Thread(target=lambda: [plate.put(n) for n in range(1, 21)])
    cook.start()
    eaten = [plate.take() for _ in range(20)]
    cook.join()
    print("eaten:", *eaten)
    print("left on the plate:", len(plate.row))
