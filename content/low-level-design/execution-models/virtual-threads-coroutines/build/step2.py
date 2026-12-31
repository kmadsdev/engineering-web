# Step 2: the way to the cellar. A clock, and a shelf that's sorted by it.
# Run: python3 step2.py, or python3 step2.py long
import heapq
import sys
from collections import deque


class Room:
    def __init__(self):
        self.now = 0                            # minutes. The clock is ours, so nobody really waits
        self.ready = deque()                    # who may go on
        self.shelf = []                         # (when the book comes, number, task)
        self.number = 0

    def start(self, task):
        self.ready.append(task)

    def read(self, minutes):                    # a plain function: the desk stays taken
        self.now += minutes

    def next_task(self):
        return self.ready.popleft()             # who came first goes first

    def run(self):
        while self.ready or self.shelf:
            if not self.ready:
                self.now = max(self.now, self.shelf[0][0])      # nothing to do until the next book
            while self.shelf and self.shelf[0][0] <= self.now:
                self.ready.append(heapq.heappop(self.shelf)[2])
            task = self.next_task()
            try:
                wait = next(task)
            except StopIteration:
                continue
            if wait:
                self.number += 1                # two books in the same minute: the older box first
                heapq.heappush(self.shelf, (self.now + wait, self.number, task))
            else:
                self.ready.append(task)


def reader(room, name, first, second=5):
    print("%3d  %-7s sits down" % (room.now, name))
    room.read(first)
    print("%3d  %-7s asks for a book, box on the shelf" % (room.now, name))
    yield 20
    print("%3d  %-7s goes on" % (room.now, name))
    room.read(second)
    print("%3d  %-7s is done" % (room.now, name))


if __name__ == "__main__":
    room = Room()
    room.start(reader(room, "Adaeze", 5))
    room.start(reader(room, "Bruno", 240 if "long" in sys.argv else 5))
    room.start(reader(room, "Chiara", 5))
    room.run()
