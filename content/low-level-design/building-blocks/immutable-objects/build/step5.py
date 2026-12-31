# Step 5: the shop. Readers never wait, two writers lose nothing, and every old version can come back.
import sys, threading
from step1 import Price
from step3 import SharedList

class Shop:
    def __init__(self, prices):
        self._versions, self._moving = [prices], threading.Lock()

    @property
    def current(self):                  # the green arrow
        return self._versions[-1]

    def change(self, make):             # make: takes the old list, returns the new one
        while True:
            old = self.current
            new = make(old)             # the long part, and nobody waits for it
            with self._moving:          # look and move in one go
                if self.current is old:
                    self._versions.append(new)
                    return new
            # somebody was faster: once more, with their version

    def go_back(self, number):          # an old version becomes the newest one
        if type(number) is not int or not 1 <= number <= len(self._versions):
            raise ValueError(f"no version {number!r}")
        return self.change(lambda _: self._versions[number - 1])

def cheaper(item, percent):
    return lambda prices: prices.replaced(item, prices[item].reduced(percent, f"-{percent} %"))

if __name__ == "__main__":
    start = SharedList.of([Price(1999 + k, "EUR", "regular") for k in range(1000)])
    if sys.argv[1:] == ["careless"]:    # both start from the same version, nobody looks again
        freya, aunt = cheaper(0, 10)(start), cheaper(1, 20)(start)
        arrow = freya
        arrow = aunt
        print("pan:", arrow[0].cents, "| tin:", arrow[1].cents)
    else:
        shop, meet, calls = Shop(start), threading.Barrier(2, timeout=10), []
        def together(make):             # on the first try both have read the same version
            def slow(prices):
                calls.append(1)
                if prices is start: meet.wait()
                return make(prices)
            return slow
        writers = [threading.Thread(target=shop.change, args=[together(make)])
                   for make in (cheaper(0, 10), cheaper(1, 20))]
        for t in writers: t.start()
        for t in writers: t.join()
        print("pan:", shop.current[0].cents, "| tin:", shop.current[1].cents, "| lists made for 2 changes:", len(calls))
        shop.go_back(1)
        print("back to number 1:", shop.current[0].cents, "| the same object:", shop.current is start)
