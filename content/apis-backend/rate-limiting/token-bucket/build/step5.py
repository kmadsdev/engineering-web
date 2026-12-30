# Step 5: take 20 at a time. Run: python3 step5.py        (the burst of 350)
#                            or: python3 step5.py late   (a pause, then a second burst)
import sys
from step4 import Gateway, Store

class LeasingGateway(Gateway):
    def __init__(self, store, clock, portion=20):
        super().__init__(store)
        self.clock, self.portion = clock, portion
        self.pocket, self.empty_until = {}, {}                         # both per customer

    def take(self, key, n=1):
        if self.pocket.get(key, 0) < n:
            if self.clock() < self.empty_until.get(key, 0):
                return False                                           # known to be empty: no trip
            ok, wait = self.ask("TAKE", key, self.portion)
            if ok != "1":
                self.empty_until[key] = self.clock() + float(wait)
                return False
            self.pocket[key] = self.pocket.get(key, 0) + self.portion
        self.pocket[key] -= n
        return True

if __name__ == "__main__":
    now = 0
    clock = lambda: now
    store = Store(rate=100, size=200, clock=clock)
    gateways = [LeasingGateway(store, clock) for _ in range(8)]
    def burst(count):
        before = store.trips
        passed = sum(gateways[i % 8].take("nell") for i in range(count))
        kept = sum(g.pocket.get("nell", 0) for g in gateways)
        print(f"t = {now:2} s  {count} requests: {passed} pass, {store.trips - before} trips, {kept} tokens still in the gateways")
        return passed
    if sys.argv[1:] == ["late"]:
        burst(8)                                                       # one request at each gateway
        now = 10
        assert burst(500) == 200 + 8 * 19
    else:
        assert burst(350) == 200
