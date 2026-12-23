# Break it, 1: the secret key is changed. Run: python3 break1.py
from step2 import Coaster

class TwoKeys(Coaster):                         # signs with the first key, accepts all of them
    def __init__(self, *secrets): self.keys = [Coaster(s) for s in secrets]
    def save(self, cookie, cart): return self.keys[0].save(cookie, cart)
    def load(self, cookie):
        for key in self.keys:
            try: return key.load(cookie)
            except ValueError: pass
        raise ValueError("not our signature")

def refused(cookies, waiter):
    count = 0
    for cookie in cookies:
        try: waiter.load(cookie)
        except ValueError: count += 1
    return count

old, new = Coaster("garden-key"), Coaster("new-key")
before = [old.save(None, {"glass": n}) for n in range(1000)]
during = [new.save(None, {"glass": n}) for n in range(1000)]
print("old cookies at a waiter with only the new key  ", refused(before, new), "of 1000 refused")
print("new cookies at a waiter that isn't changed yet ", refused(during, old), "of 1000 refused")
first = TwoKeys("garden-key", "new-key")        # round 1: everybody learns the new key, signs with the old one
second = TwoKeys("new-key", "garden-key")       # round 2: everybody signs with the new one
mixed = [w.save(None, {"glass": n}) for n in range(500) for w in (first, second)]
print("two rounds, any cookie at any waiter           ", refused(mixed, first) + refused(mixed, second), "of 2000 refused")
