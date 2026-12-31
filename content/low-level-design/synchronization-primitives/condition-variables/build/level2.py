# The nest for real life: Python's own Condition, one lock, two boards.
import threading

class Nest:
    def __init__(self, room=1):
        self.room, self.eggs = room, []
        self.door = threading.Lock()
        self.egg_there = threading.Condition(self.door)     # both boards belong to the same door
        self.room_there = threading.Condition(self.door)

    def put(self, egg):
        with self.door:                                     # go in
            while len(self.eggs) == self.room:              # look, and look again after each sleep
                self.room_there.wait()                      # hang up the tag, go out, sleep, come back in
            self.eggs.append(egg)                           # change something
            self.egg_there.notify()                         # wake one who waits for exactly this

    def take(self):
        with self.door:
            while not self.eggs:
                self.egg_there.wait()
            egg = self.eggs.pop(0)
            self.room_there.notify()
        return egg

if __name__ == "__main__":
    nest, eaten = Nest(), []
    children = [threading.Thread(target=lambda: eaten.append(nest.take())) for _ in range(3)]
    for child in children:
        child.start()
    for egg in ("first", "second", "third"):
        nest.put(egg)
    for child in children:
        child.join()
    print(len(eaten), "children,", len(set(eaten)), "different eggs, nest:", nest.eggs)
