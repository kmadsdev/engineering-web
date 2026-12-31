# Exercise 3: a watcher that warns before anything hangs. Run: python3 ex3.py
from step1 import Account, move, run

class Watched:
    after = {}                               # lock: the locks that somebody took while holding it
    hand = {}                                # thread: the locks in its hand
    def __init__(self, number, me): self.number, self.me = number, me
    @classmethod
    def reaches(cls, start, goal, seen=()):
        return start == goal or any(cls.reaches(n, goal, (*seen, start)) for n in cls.after.get(start, ()) if n not in seen)
    def acquire(self):
        for before in self.hand.setdefault(self.me, []):
            if self.reaches(self.number, before):
                print(f"{self.me} holds {before} and wants {self.number}, but {self.number} before {before} has been seen: a circle is possible")
            self.after.setdefault(before, set()).add(self.number)
        self.hand[self.me].append(self.number)
    def release(self): self.hand[self.me].remove(self.number)

def transfer(me, source, target):            # one after the other: nobody ever waits
    pair = [Account(source, 100), Account(target, 100)]
    for account in pair: account.lock = Watched(account.number, me)
    assert run({me: lambda name: move(name, *pair, 10)}) == []

transfer("Yusra", 17, 42)
transfer("Wren", 42, 99)
transfer("Stellan", 99, 17)
print("nobody has waited, all three are done")
