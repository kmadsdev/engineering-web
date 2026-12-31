# Exercise 4: Ana's client got silence. It sends the transfer again, to the new leader. How often does she pay?
from step2 import play

class NewLeader:
    def __init__(self, kept, keys):
        self.keys, self.balance, self.seen = keys, 500, set()
        if kept: self.debit("T1")
    def debit(self, key):
        if self.keys and key in self.seen: return
        self.seen.add(key)
        self.balance -= 100

if __name__ == "__main__":
    for dies in (1.0, 1.3):
        told, kept = play("on", dies)
        for keys in (False, True):
            bank = NewLeader(kept, keys)
            if not told: bank.debit("T1")
            print(f"leader dies at {dies} ms, T1 {'kept' if kept else 'gone'}, {'with' if keys else 'no'} key: Ana has {bank.balance}")
            assert bank.balance == (300 if kept and not keys else 400)
