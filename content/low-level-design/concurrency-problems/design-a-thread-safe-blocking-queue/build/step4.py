# Step 4: two bells, a time limit, and an end.
import threading, time
from step1 import Ring

class Closed(Exception): pass

class BlockingQueue(Ring):
    def __init__(self, places):
        if places < 1: raise ValueError("a queue needs at least one place")
        super().__init__(places)
        self.lock, self.closed = threading.Lock(), False
        self.place = threading.Condition(self.lock)       # rung when a place is free: cooks sleep here
        self.plate = threading.Condition(self.lock)       # rung when a plate is there: guests sleep here

    def _sleep_while(self, nothing_to_do, bell, seconds):
        end = None if seconds is None else time.monotonic() + seconds
        while nothing_to_do():                            # first look, then look at the clock
            rest = None if end is None else end - time.monotonic()
            if rest is not None and rest <= 0: raise TimeoutError
            bell.wait(rest)

    def put(self, item, seconds=None):
        with self.lock:
            self._sleep_while(lambda: self.count == len(self.slots) and not self.closed, self.place, seconds)
            if self.closed: raise Closed                  # not accepted: the caller still has the item
            super().put(item)
            self.plate.notify()

    def take(self, seconds=None):
        with self.lock:
            self._sleep_while(lambda: self.count == 0 and not self.closed, self.plate, seconds)
            if self.count == 0: raise Closed              # closed, and everything has been taken
            item = super().take()
            self.place.notify()
            return item

    def close(self):
        with self.lock:
            self.closed = True
            self.place.notify_all(); self.plate.notify_all()

if __name__ == "__main__":
    queue = BlockingQueue(2)
    def attempt(words, action):
        try: print(f"{words:18} {action()}")
        except (Closed, TimeoutError) as error: print(f"{words:18} {type(error).__name__}")
    attempt("take, 0.1 s", lambda: queue.take(0.1))
    for plate in "ABC": attempt(f"put {plate}, 0.1 s", lambda: queue.put(plate, 0.1))
    attempt("close", queue.close)
    attempt("put C", lambda: queue.put("C"))
    for _ in range(3): attempt("take", queue.take)
