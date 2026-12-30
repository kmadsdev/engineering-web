"""Break it: "Send" is pressed twice. Run: python3 break_it.py"""
import contextlib, io, itertools, threading
from step1 import REPRINT, send
from step4 import KnowsNumbers, LosesAnswers, shop_that_loses


class LooksFirst(KnowsNumbers):                              # the tempting way: look, and store a moment later
    def store(self, fields):
        found = self.server.book.get(fields["mine"])
        if found:
            return found
        number = super(KnowsNumbers, self).store(fields)
        self.server.book[fields["mine"]] = number
        return number


class SlowNumbers:                                           # making an order number takes a moment: that's the gap
    def __init__(self, gap):
        self.gap, self.numbers = gap, itertools.count(58391)

    def __next__(self):
        self.gap()
        return next(self.numbers)


class Door:                                                  # a lock that counts who had to wait
    def __init__(self, gap):
        self.lock, self.gap, self.waited = threading.Lock(), gap, 0

    def __enter__(self):
        if not self.lock.acquire(blocking=False):
            self.waited += 1
            self.gap()                                       # tells the one inside: somebody stands at the door
            self.lock.acquire()

    def __exit__(self, *error):
        self.lock.release()


def press_twice(counter, together):
    shop, told = shop_that_loses(counter, lose=0), []
    gap = threading.Barrier(2, timeout=5).wait if together else lambda: None      # together: nobody goes on alone
    shop.numbers, shop.lock = SlowNumbers(gap), Door(gap)
    presses = [threading.Thread(target=lambda: told.append(send(shop, "POST", "/orders", REPRINT + "&mine=J-7")[1][-5:])) for _ in range(2)]
    for press in presses:
        press.start()
        if not together:
            press.join()                                     # one after the other
    for press in presses:
        press.join()
    return len(shop.orders), " ".join(sorted(told)), shop.lock.waited


if __name__ == "__main__":
    print(f"{'orders stored after two presses':34}{'one by one':>12}{'together':>10}{'numbers told':>15}{'waited at the lock':>20}")
    for name, counter, expected in (("no rule", LosesAnswers, (2, 2, 0)), ("look first, store a moment later", LooksFirst, (1, 2, 0)),
                                    ("look and store under one lock", KnowsNumbers, (1, 1, 1))):
        with contextlib.redirect_stdout(io.StringIO()):
            alone, both = press_twice(counter, False), press_twice(counter, True)
        print(f"{name:34}{alone[0]:12}{both[0]:10}{both[1]:>15}{both[2]:20}")
        assert (alone[0], both[0], both[2]) == expected
