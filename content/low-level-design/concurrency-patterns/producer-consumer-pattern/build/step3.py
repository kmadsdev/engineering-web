# Step 3: "nothing comes after this" is a state of the plate, so every child learns it.
import sys
from threading import Thread
from step2 import RulePlate

class Closed(Exception):
    pass

class ClosingPlate(RulePlate):
    closed = False

    def close(self):
        with self.lock:
            self.closed = True
            self.goods.notify_all()             # every child looks again
            self.space.notify_all()             # and so does a waiting cook

    def put(self, item, dear=False):
        with self.lock:
            while self.rule == "wait" and len(self.row) == self.room and not self.closed:
                self.space.wait()
            if self.closed:
                raise Closed("the plate is closed")
            self.place(item, dear)

    def take(self):
        with self.lock:
            while not self.row and not self.closed:
                self.goods.wait()
            if not self.row:
                raise Closed("nothing comes after this")
            self.eaten += 1
            self.space.notify()
            return self.row.popleft()

    def __iter__(self):                         # for pancake in plate: ...
        while True:
            try:
                yield self.take()
            except Closed:
                return

def breakfast(children, pancakes=100):
    plate, stomachs, home = ClosingPlate(5, "wait"), [[] for _ in range(children)], []

    def child(n):
        for pancake in plate:
            stomachs[n].append(pancake)
        home.append(n)
    crowd = [Thread(target=child, args=(n,)) for n in range(children)]
    for c in crowd:
        c.start()
    for n in range(1, pancakes + 1):
        plate.put(n)
    plate.close()                               # after the last one, never before
    for c in crowd:
        c.join()
    return sorted(sum(stomachs, [])) == list(range(1, pancakes + 1)), len(home)

if __name__ == "__main__":
    if sys.argv[1:] not in [[str(n)] for n in range(1, 9)]:
        raise SystemExit("how many children? python3 step3.py 1 to 8")
    children = int(sys.argv[1])
    all_eaten, home = breakfast(children)
    print(f"{children} children, 100 pancakes, each eaten exactly once: {all_eaten}")
    print(f"children who learned that it's over: {home}")
