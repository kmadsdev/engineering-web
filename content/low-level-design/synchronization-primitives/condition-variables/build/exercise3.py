# Exercise 3: closing time. Everybody who sleeps goes home, and nobody lies down any more.
import threading, time
from nest import Nest

class Farm(Nest):
    closed = False
    def take(self):
        with self.door:
            while not self.eggs and not self.closed:
                self.egg_there.wait()
            if not self.eggs:
                return None                       # closed, and nothing left
            egg = self.eggs.pop(0)
            self.room_there.notify()
        return egg
    def close(self):
        with self.door:                           # the flag is part of what they wait for: change it under the lock
            self.closed = True
            self.egg_there.notify_all()           # this concerns everybody

farm, got = Farm(), []
children = [threading.Thread(target=lambda: got.append(farm.take()), daemon=True) for _ in range(5)]
for child in children:
    child.start()
farm.put("the last egg")
while len(farm.egg_there.board) < 4:              # one eats, four sleep
    time.sleep(0.001)
farm.close()
for child in children:
    child.join(5)
print("still asleep:", sum(child.is_alive() for child in children))
print("eggs:", len([egg for egg in got if egg]), " went home without:", got.count(None))
print("who comes after closing time gets:", farm.take())
