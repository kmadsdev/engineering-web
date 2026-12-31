"""An error between lock and unlock, in three versions. Run: python3 forgot.py"""
import threading

class Night:
    def __init__(self): self.mu, self.free, self.booked = threading.Lock(), 40, 0

    def by_hand(self, guests):
        self.mu.acquire()                          # Python's word for lock
        self.free -= 1
        first = guests[0]                          # an empty list: error, and release() is never reached
        self.booked += 1
        self.mu.release()                          # Python's word for unlock

    def using_with(self, guests):
        with self.mu:                              # released on every way out: return, break, error
            self.free -= 1
            first = guests[0]                      # the same error, between the two changes
            self.booked += 1

    def check_first(self, guests):
        with self.mu:
            first = guests[0]                      # whatever can fail comes before the first change
            self.free -= 1
            self.booked += 1

for method in ("by_hand", "using_with", "check_first"):
    night = Night()
    try: getattr(night, method)([])
    except IndexError: pass
    got_it = night.mu.acquire(timeout=2)           # a normal lock would wait for ever
    print(f"{method:12} next guest: {'gets the key' if got_it else 'waited 2 seconds, it hangs'}, free + booked = {night.free + night.booked}")
