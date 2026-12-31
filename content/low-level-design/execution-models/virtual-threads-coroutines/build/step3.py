# Step 3: several desks. Each desk is a thread of the kernel, and a reader goes on at any of them.
# Run: python3 step3.py, python3 step3.py thursday, or python3 step3.py boxes
import heapq
import sys
import threading
import time
from collections import deque


class Key:
    def __init__(self):
        self.holder = None
        self.line = deque()                     # tasks that wait for it, in boxes


class Room:
    def __init__(self, desks):
        self.desks = desks
        self.ready, self.shelf, self.number = deque(), [], 0
        self.open = 0                           # readers who aren't through
        self.bell = threading.Condition()       # protects everything above, and wakes the desks
        self.moves = 0

    def start(self, task):
        with self.bell:
            self.open += 1
            self.ready.append(task)
            self.bell.notify()

    def desk(self):                             # what each kernel thread does all day
        while True:
            with self.bell:
                while True:
                    now = time.monotonic()
                    while self.shelf and self.shelf[0][0] <= now:       # whose book has come
                        self.ready.append(heapq.heappop(self.shelf)[2])
                    if self.ready:
                        break
                    self.bell.wait(self.shelf[0][0] - now if self.shelf else None)
                task = self.ready.popleft()
                self.moves += 1
            try:
                wish = next(task)               # outside of the lock, or only one could read
            except StopIteration:
                with self.bell:
                    self.open -= 1
                    self.bell.notify_all()
                continue
            with self.bell:
                if isinstance(wish, Key):       # wants the key, and leaves the desk for it
                    if wish.holder is None:
                        wish.holder = task
                        self.ready.append(task)
                    else:
                        wish.line.append(task)
                elif wish:
                    self.number += 1
                    heapq.heappush(self.shelf, (time.monotonic() + wish / 1000, self.number, task))
                else:
                    self.ready.append(task)
                self.bell.notify_all()

    def give_back(self, key):
        with self.bell:
            key.holder = key.line.popleft() if key.line else None
            if key.holder:
                self.ready.append(key.holder)
            self.bell.notify_all()

    def wait_at_the_desk(self, key):            # the chain: this blocks the kernel thread itself
        with self.bell:
            while key.holder is not None:
                self.bell.wait()
            key.holder = "somebody chained"

    def run(self, patience=2):
        for _ in range(self.desks):
            threading.Thread(target=self.desk, daemon=True).start()
        with self.bell:
            seen = -1
            while self.open and seen != self.moves:         # nobody moved for 2 seconds: give up
                seen = self.moves
                self.bell.wait_for(lambda: not self.open, patience)
            return self.open


def many():
    room, used, right = Room(8), {}, []

    def reader(name):
        steps = []
        for page in range(4):
            used.setdefault(name, set()).add(threading.get_ident())
            steps.append(page)
            time.sleep(0.001)                   # reads for a minute, at the desk
            yield 4                             # 4 ms on the shelf
        right.append(steps == [0, 1, 2, 3])
    for name in range(200):
        room.start(reader(name))
    left = room.run()
    print("200 readers, 8 desks:", 200 - left, "are through, each page once and in order:", all(right))
    print("somebody worked at more than one desk:", any(len(desks) > 1 for desks in used.values()))


def thursday(chained):
    room, key, through = Room(4), Key(), []

    def emeka():
        yield key
        yield 50                                # his box is on the shelf, the key in his pocket
        room.give_back(key)
        through.append("Emeka")

    def reader(name):
        yield 10                                # they come after him
        if chained:
            room.wait_at_the_desk(key)
        else:
            yield key
        room.give_back(key)
        through.append(name)
    room.start(emeka())
    for name in ("Severin", "Dagny", "Milo", "Pilar"):
        room.start(reader(name))
    left = room.run()
    print("chained:" if chained else "with boxes:", len(through), "are through,", left, "are stuck")


if __name__ == "__main__":
    if sys.argv[1:] in (["thursday"], ["boxes"]):
        thursday(sys.argv[1] == "thursday")
    else:
        many()
