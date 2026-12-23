# Exercise 2: books from the library have a date. Who clears away the ones that nobody asks for any more?
import random

class Dated:
    def __init__(self):
        self.until, self.keys, self.at = {}, [], {}  # a list next to the dict, so that the dice can pick a key
    def store(self, key, now, ttl):
        if key not in self.at:
            self.at[key] = len(self.keys)
            self.keys.append(key)
        self.until[key] = now + ttl
    def drop(self, key):
        i, last = self.at.pop(key), self.keys.pop()
        if last != key:
            self.keys[i], self.at[last] = last, i
        del self.until[key]
    def read(self, key, now):
        if key in self.until and self.until[key] <= now:
            self.drop(key)                           # lazy: noticed because somebody asked
        return key in self.until
    def sweep(self, now, dice):                      # active, after the example of Redis: 20 at random, again if over 10 % were dead
        looked = 0
        while self.keys:
            sample = dice.sample(self.keys, min(20, len(self.keys)))
            dead = [k for k in sample if self.until[k] <= now]
            for k in dead:
                self.drop(k)
            looked += len(sample)
            if len(dead) <= len(sample) // 10:
                return looked

for sweeping in (False, True):
    shelf, dice, looked = Dated(), random.Random(5), 0
    for second in range(3600):
        for n in range(10):                          # 10 new copies a second, each good for 10 minutes, never read again
            shelf.store((second, n), second, 600)
        if sweeping:
            for _ in range(10):                      # ten times a second, the rhythm of Redis
                looked += shelf.sweep(second, dice)
    alive = sum(until > 3599 for until in shelf.until.values())
    print(f"sweeping {str(sweeping):5}  alive {alive}  dead {len(shelf.until) - alive:6}  looked at {looked / 3600:.0f} a second")
