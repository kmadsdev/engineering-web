# Step 1: the board. A lock with an owner, an end and a running number.
# Run: python3 step1.py
import time


class Locks:
    def __init__(self, lease=1.0, last=32, clock=time.monotonic):
        self.lease, self.last, self.clock = lease, last, clock
        self.held = {}                              # name -> (owner, number, end)

    def acquire(self, name, owner):
        _, _, end = self.held.get(name, (None, 0, 0))
        if name in self.held and self.clock() < end:
            return None                             # somebody has it, and the time isn't over
        self.last += 1
        self.held[name] = (owner, self.last, self.clock() + self.lease)
        return self.last

    def release(self, name, number):
        if name in self.held and self.held[name][1] == number:
            del self.held[name]                     # only your own slip may be taken down
            return True
        return False


if __name__ == "__main__":
    board = Locks()
    print("0.0 s  A asks:", board.acquire("file-42", "A"))
    print("0.0 s  B asks:", board.acquire("file-42", "B"))
    time.sleep(1.05)
    print("1.0 s  B asks:", board.acquire("file-42", "B"))
    print("       A gives back 33:", board.release("file-42", 33))
    print("       B gives back 34:", board.release("file-42", 34))
