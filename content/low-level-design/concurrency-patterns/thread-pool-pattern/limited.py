# Python's own pool with a limit: 80 at work and 100 waiting, and then a no. Run: python3 limited.py
import threading
from concurrent.futures import ThreadPoolExecutor


class LimitedPool:
    def __init__(self, workers, waiting):
        self.pool = ThreadPoolExecutor(workers)
        self.places = threading.BoundedSemaphore(workers + waiting)

    def submit(self, work, *args):
        if not self.places.acquire(blocking=False):
            raise RuntimeError("full")
        try:
            ticket = self.pool.submit(work, *args)
        except BaseException:
            self.places.release()                       # the pool was closed: give the place back
            raise
        ticket.add_done_callback(lambda _: self.places.release())
        return ticket


if __name__ == "__main__":
    pool, gate, refused = LimitedPool(80, 100), threading.Event(), 0
    for file in range(181):
        try:
            pool.submit(gate.wait, 5)
        except RuntimeError:
            refused += 1
    gate.set()
    pool.pool.shutdown()
    print(f"181 tasks at once: {181 - refused} accepted, {refused} refused")
