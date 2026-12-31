# Exercise 2: only the last three flags are kept. A copy comes after two, three and four other orders.
from step5 import *

class ShortMemory(Flagged):
    keep = 3
    def work(self, offset, order):
        super().work(offset, order)
        self.db.execute("DELETE FROM done WHERE rowid NOT IN (SELECT rowid FROM done ORDER BY rowid DESC LIMIT ?)", (self.keep,))

if __name__ == "__main__":
    for others in (1, 2, 3, 4):
        orders = [7001] + [7002 + i for i in range(others)]
        for service in (ShortMemory, Flagged):
            wrong = 42 - len(orders) - feed(service, orders + [7001])[-1]
            print(f"{service.__name__:12} copy {others} orders later: {'taken off twice' if wrong else 'ignored'}")
