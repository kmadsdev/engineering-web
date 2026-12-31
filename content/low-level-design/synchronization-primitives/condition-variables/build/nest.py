# Step 4: a nest with room for one egg, a door, and two boards.
from threading import Lock
from condition import Condition

class Nest:
    def __init__(self, room=1):
        self.room = room
        self.eggs = []
        self.door = Lock()
        self.egg_there = Condition(self.door)      # the board for those who want an egg
        self.room_there = Condition(self.door)     # the board for those who bring one

    def put(self, egg):
        with self.door:
            while len(self.eggs) == self.room:
                self.room_there.wait()
            self.eggs.append(egg)
            self.egg_there.notify()

    def take(self):
        with self.door:
            while not self.eggs:
                self.egg_there.wait()
            egg = self.eggs.pop(0)
            self.room_there.notify()
        return egg
