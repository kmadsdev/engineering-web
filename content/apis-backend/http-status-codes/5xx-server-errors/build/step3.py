# Step 3: Ole writes the slip into his book BEFORE he starts, and each slip only once. Run: python3 step3.py
import threading, time
from step1 import IDS, SECOND, Store, ask, depot
from step2 import LookGateway, LookService, blind

class CarefulStore(Store):
    def __init__(self, takes=0): super().__init__(takes); self.slips, self.lock = {}, threading.Lock()
    def write(self, slip):
        while True:
            with self.lock:                                # look and write in one step: nobody gets in between
                first = slip not in self.slips
                if first: self.slips[slip] = threading.Event()
                done = self.slips[slip]
            if first:
                try: return super().write(slip)
                except Exception:                          # nothing was ordered: cross the number out again
                    with self.lock: del self.slips[slip]
                    raise
                finally: done.set()                        # in both cases: whoever waits may look
            done.wait()                                    # the second one waits for the first one's cupboard
            for order, s in self.book:
                if s == slip: return order                 # not there? Then the first one failed, and I try myself

class FallsOnce(Store):                                    # the first search ends with a fall from the ladder
    falls = 1
    def write(self, slip):
        if self.falls: self.falls -= 1; raise KeyError("ladder")
        return super().write(slip)
class CarefulFalls(CarefulStore, FallsOnce): pass

if __name__ == "__main__":
    for day, takes in (("hangs up", 0), ("slow", 42)):
        store, port = depot(day, takes, LookService, LookGateway, CarefulStore)
        last = blind(port); time.sleep(takes * SECOND)
        print(f"blind       {day:9} last answer {last!s:9} cupboards {len(store.book)}")
        assert [order for order, slip in store.book] == IDS[:1]
    store, port = depot("fine", 0, LookService, LookGateway, CarefulFalls)
    first, second, third = (ask(port)[0] for _ in range(3))
    print(f"three calls on the day of the ladder: {first}, {second}, {third}, cupboards {len(store.book)}")
    assert (first, second, third, len(store.book)) == (500, 201, 201, 1)
