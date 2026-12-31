# Step 2: the same ring for many threads. One lock, one bell.
import threading
from step1 import Ring

class OneBell(Ring):
    def __init__(self, places):
        super().__init__(places)
        self.bell = threading.Condition()                 # a lock and a room for sleepers in one

    def put(self, item):
        with self.bell:                                   # alone at the belt
            while self.count == len(self.slots): self.bell.wait()
            super().put(item)
            self.bell.notify()                            # one ring wakes one sleeper

    def take(self):
        with self.bell:
            while self.count == 0: self.bell.wait()
            item = super().take()
            self.bell.notify()
            return item

if __name__ == "__main__":
    queue, got = OneBell(3), []
    cook = threading.Thread(target=lambda: [queue.put(n) for n in range(10_000)])
    guest = threading.Thread(target=lambda: [got.append(queue.take()) for n in range(10_000)])
    cook.start(); guest.start(); cook.join(); guest.join()
    print("one cook, one guest, 3 places:", len(got), "plates, all in order:", got == list(range(10_000)))
