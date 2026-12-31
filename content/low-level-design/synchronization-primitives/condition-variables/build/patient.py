# Step 5: a wait that ends by itself, and a limit that's worked out once.
from threading import Lock
from time import monotonic
from condition import Condition
from nest import Nest

class PatientCondition(Condition):
    def wait(self, seconds):
        tag = Lock()
        tag.acquire()
        self.board.append(tag)
        self.door.release()
        woken = tag.acquire(timeout=seconds)       # False: nobody opened it in time
        self.door.acquire()
        if tag in self.board:
            self.board.remove(tag)                 # whoever leaves takes their tag along
        return woken

class PatientNest(Nest):
    def __init__(self, room=1):
        super().__init__(room)
        self.egg_there = PatientCondition(self.door)

    def take(self, patience):
        limit = monotonic() + patience             # once, before the loop
        with self.door:
            while not self.eggs:
                left = limit - monotonic()
                if left <= 0:
                    return None                    # looked, found nothing, time is up
                self.egg_there.wait(left)
            egg = self.eggs.pop(0)
            self.room_there.notify()
        return egg
