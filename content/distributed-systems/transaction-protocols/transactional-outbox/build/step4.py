# Step 4: readers with a bookmark, a number that comes late, and the cure.
# SQLite lets one transaction write at a time. PostgreSQL doesn't, and hands out its numbers before the commit.
# So this step draws its numbers from a small counter that does the same.
import sys
from step2 import new_world, place_order

class Numbers:
    def __init__(self, last):
        self.last, self.open = last, set()      # open: drawn, and not yet committed or given up

    def draw(self):
        self.last += 1
        self.open.add(self.last)
        return self.last

    def done(self, number):
        self.open.remove(number)

def read(shop, bookmark, below=None):           # the events stay, so that several readers can come
    rows = shop.execute("SELECT number FROM outbox WHERE number > ? AND number < ? ORDER BY number",
                        (bookmark, below if below is not None else 10**9)).fetchall()
    return [n for (n,) in rows]

def morning(wait_for_older, gives_up=False):
    shop, _ = new_world(f"{wait_for_older}-{gives_up}")
    numbers, bookmark, got = Numbers(7000), 7000, []

    def look(time):
        nonlocal bookmark
        below = min(numbers.open, default=None) if wait_for_older else None      # the oldest number that's still open
        new = read(shop, bookmark, below)
        bookmark = max(new, default=bookmark)
        got.extend(new)
        print(f"  {time}  the relay takes {new}, bookmark {bookmark}")

    fleur = numbers.draw();  print(f"  10:48  number {fleur} is drawn, its transaction stays open")
    lotta = numbers.draw();  place_order(shop, lotta);  numbers.done(lotta);  print(f"  10:57  {lotta} is committed")
    look("11:00")
    if not gives_up:
        place_order(shop, fleur)
    numbers.done(fleur);  print(f"  11:06  {fleur} is", "rolled back" if gives_up else "committed")
    look("12:00")
    look("13:00")
    return got

if __name__ == "__main__":
    ways = {"plain": (False, False), "wait": (True, False), "rollback": (True, True)}
    way = sys.argv[1] if len(sys.argv) > 1 else "plain"
    if way not in ways:
        sys.exit("one of: " + ", ".join(ways))
    got = morning(*ways[way])
    assert got == {"plain": [7002], "wait": [7001, 7002], "rollback": [7002]}[way]
    print("  read in the end:", got)
