"""Exercise 3: the payment happens outside the lock, and no bed is sold twice. Run: python3 exercise3.py"""
import threading, time

class Night:
    def __init__(self, beds): self.mu, self.beds, self.free, self.held, self.booked = threading.Lock(), beds, beds, 0, 0

    def check(self): assert self.free + self.held + self.booked == self.beds and self.free >= 0

    def book(self, pay):
        with self.mu:
            if self.free == 0: return "full"
            self.free -= 1; self.held += 1; self.check()     # put a bed aside
        paid = False
        try: paid = pay()                                    # slow, and nobody waits for it
        finally:
            with self.mu:                                    # also if pay() raises an error
                self.held -= 1
                if paid: self.booked += 1
                else: self.free += 1
                self.check()
        return "booked" if paid else "not paid"

if __name__ == "__main__":
    def pay(works): time.sleep(0.05); return works
    night, answers = Night(40), []
    guests = [threading.Thread(target=lambda n=n: answers.append(night.book(lambda: pay(n % 10 != 0)))) for n in range(60)]
    start = time.perf_counter()
    for guest in guests: guest.start()
    for guest in guests: guest.join()
    seconds = time.perf_counter() - start
    assert len(answers) == 60 and night.held == 0 and night.booked == answers.count("booked") <= 40
    print("60 guests, 40 beds, held at the end:", night.held)
    print("faster than one payment after the other (at least 40 x 0.05 = 2 s):", seconds < 2)
