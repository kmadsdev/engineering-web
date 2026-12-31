# Step 4: Ruben is only slow, not gone. Ivy has taken over, and then he comes back with his row.
import sqlite3
from step1 import coins, money

GUARDS = {"no guard": "", "place": " AND place = :began", "epoch": " AND epoch = :epoch"}

class Counter:
    def __init__(self, db, name):
        self.db, self.name = db, name
        db.execute("UPDATE book SET epoch = epoch + 1")          # whoever starts gets the next number
        self.place, self.epoch = db.execute("SELECT place, epoch FROM book").fetchone()

    def add_row(self):                                           # a hundred coins, in memory only
        self.part = sum(coins[self.place:self.place + 100])

    def save(self, guard):
        done = self.db.execute("UPDATE book SET total = total + :part, place = :next WHERE 1 = 1" + GUARDS[guard],
                               {"part": self.part, "next": self.place + 100, "began": self.place, "epoch": self.epoch}).rowcount
        self.place += 100 if done else 0
        return f"{self.name} {'saves' if done else 'is refused'}"

def play(guard, ivy_saves_first):
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE book (place INTEGER, total INTEGER, epoch INTEGER)")
    db.execute("INSERT INTO book VALUES (4300, ?, 0)", (sum(coins[:4300]),))
    ruben = Counter(db, "Ruben")
    ruben.add_row()                                              # row 44 is in his head, and the phone rings
    ivy = Counter(db, "Ivy")
    ivy.add_row()
    story = [w.save(guard) for w in ((ivy, ruben) if ivy_saves_first else (ruben, ivy))]
    place, total = db.execute("SELECT place, total FROM book").fetchone()
    return story, place, total - sum(coins[:place])

if __name__ == "__main__":
    for ivy_first in (True, False):
        for guard in GUARDS:
            story, place, off = play(guard, ivy_first)
            print(f"{guard:9}  {story[0]:16} {story[1]:18} book at {place:,}, off by {off / 100:+.2f}")
            assert off == 0 or guard == "no guard"
        print()
