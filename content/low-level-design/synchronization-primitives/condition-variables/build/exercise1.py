# Exercise 1: whoever waits or notifies without holding the door gets an error at once.
from threading import Lock
from condition import Condition

class Strict(Condition):
    def check(self):
        if not self.door.locked():
            raise RuntimeError("take the door first")
    def wait(self):
        self.check()
        super().wait()
    def notify(self):
        self.check()
        super().notify()

door = Lock()
bell = Strict(door)
for call in (bell.wait, bell.notify):
    try:
        call()
    except RuntimeError as error:
        print(f"{call.__name__}: {error}")
with door:
    bell.notify()
    print("notify with the door: fine")
