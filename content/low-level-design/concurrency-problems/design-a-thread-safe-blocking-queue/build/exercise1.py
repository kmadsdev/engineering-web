# Exercise 1: empty several places for the price of one lock, and ring often enough.
import sys, threading, time
from step4 import BlockingQueue

class Tray(BlockingQueue):
    rings = None                                          # None: as many as places became free
    def drain(self, most):
        with self.lock:
            plates = [super(BlockingQueue, self).take() for _ in range(min(most, self.count))]
            self.place.notify(len(plates) if self.rings is None else self.rings)
            return plates

queue = Tray(2)
if "once" in sys.argv: queue.rings = 1
queue.put("A"); queue.put("B")
for plate in "CD": threading.Thread(target=queue.put, args=(plate,), daemon=True).start()
while len(queue.place._waiters) < 2: time.sleep(0.001)     # both cooks sleep now
print("drained", queue.drain(64))
end = time.monotonic() + 1
while queue.count < 2 and time.monotonic() < end: time.sleep(0.001)
print(f"{queue.count} of 2 places filled again, {len(queue.place._waiters)} cooks asleep")
