# Steps 2 and 3: a condition variable of your own, made of nothing but locks.
from threading import Lock

class Condition:
    def __init__(self, door):
        self.door = door
        self.board = []                  # the name tags of those who sleep or are on their way

    def wait(self):                      # call it only while you hold the door
        tag = Lock()                     # a tag of your own, new for each sleep
        tag.acquire()                    # shut: whoever takes it once more has to wait
        self.board.append(tag)           # 1. hang it up while you're still alone inside
        self.door.release()              # 2. let the others in
        tag.acquire()                    # 3. sleep until somebody opens the tag
        self.door.acquire()              # 4. come back in, and look again

    def notify(self):                    # call it only while you hold the door
        if self.board:
            tag = self.board.pop(0)      # the one who has waited longest
            tag.release()                # open it, asleep or not yet asleep

    def notify_all(self):
        while self.board:
            self.notify()
