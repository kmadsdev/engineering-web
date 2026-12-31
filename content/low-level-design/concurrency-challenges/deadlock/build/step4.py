# A desk that finds circles and sends one thread back. Run: python3 step4.py, then with the word hurry, then with hand
import random, sys, threading, time
from itertools import permutations, product
from step1 import run

def circle(waits, owner, me):
    """waits: thread -> lock, owner: lock -> thread. The threads of the circle through me, or []."""
    seen, who = [], me
    while who is not None and who not in seen:
        seen.append(who)
        who = owner.get(waits.get(who))      # whom does this one wait for?
    return seen if who == me else []

class Deadlock(Exception): pass

class Desk:
    def __init__(self, hand=False):
        self.owner, self.waits, self.found, self.hand = {}, {}, 0, hand
        self.bell = threading.Condition()    # one lock for the two lists, and a bell for "something is free"
    def take(self, me, lock):
        with self.bell:
            while self.owner.get(lock, me) != me:
                self.waits[me] = lock
                if circle(self.waits, self.owner, me):
                    del self.waits[me]
                    self.found += 1
                    raise Deadlock(me)       # whoever closes the circle has to start again
                self.bell.wait()
                self.waits.pop(me, None)
            self.owner[lock] = me
    def give_all(self, me):
        with self.bell:
            for lock in [lock for lock, who in self.owner.items() if who == me]:
                del self.owner[lock]
                heir = next((who for who, want in self.waits.items() if want == lock), None)
                if self.hand and heir:       # straight into the hand of somebody who waits
                    self.owner[lock] = heir
                    del self.waits[heir]
            self.bell.notify_all()

def move(desk, balance, me, source, target, amount, rest):
    while True:
        try:
            desk.take(me, source)
            time.sleep(0.00001)
            desk.take(me, target)
            balance[source] -= amount
            balance[target] += amount
            return
        except Deadlock: pass                # nothing has been changed yet, so nothing has to be undone
        finally: desk.give_all(me)
        if rest: time.sleep(random.uniform(0, rest))           # only after a circle: let the others go first

if __name__ == "__main__":
    graphs = 0
    for n in range(1, 6):                    # each of n threads waits for one of the n locks or for none, thread i holds lock i
        for goal in product([None, *range(n)], repeat=n):
            waits, owner = {i: g for i, g in enumerate(goal) if g is not None}, {i: i for i in range(n)}
            slow = any(all(goal[a] == b for a, b in zip((0, *rest), (*rest, 0)))           # plain search: try every circle through 0
                       for size in range(n) for rest in permutations(range(1, n), size))
            assert bool(circle(waits, owner, 0)) == slow
            graphs += 1
    word = "".join(sys.argv[1:2])            # with hurry or hand, whoever is sent back comes again at once
    if not word: print(f"{graphs} graphs of up to 5 threads: the detector and the plain search agree")
    desk, balance = Desk(word == "hand"), dict.fromkeys(range(5), 100)
    def work(me):
        for _ in range(150): move(desk, balance, me, *random.sample(range(5), 2), 1, 0 if word else 0.001)
    stuck = run({f"thread {n}": work for n in range(8)}, limit=2 if word == "hurry" else 30)
    assert desk.found > 0
    print(f"{len(stuck)} of 8 threads aren't done, {sum(balance.values())} in the bank, circles found and broken: {desk.found}")
