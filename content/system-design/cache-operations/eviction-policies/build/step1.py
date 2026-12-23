# Step 1: Henrik's shelf with his first rule. Run: python3 step1.py
import random

class Untouched:                                     # LRU: out goes the book nobody has touched for the longest time
    def __init__(self, places):
        self.places, self.shelf = places, {}         # a dict keeps its keys in the order in which they came
    def read(self, book):
        hit = book in self.shelf
        if hit:
            del self.shelf[book]                     # take it out, and put it back at the end
        elif len(self.shelf) == self.places:
            del self.shelf[next(iter(self.shelf))]   # the first key is the one untouched for longest
        self.shelf[book] = True
        return hit

def life(seed):                                      # 200 days, 10 look-ups a day, 400 books
    dice = random.Random(seed)
    for day in range(200):
        first = 0 if day < 150 else 200              # on day 150 a new hobby brings 12 new favorites
        for _ in range(10):
            favorite = dice.random() < 0.8           # 8 of 10 look-ups go to the 12 favorites
            yield day, first + dice.randrange(12) if favorite else dice.randrange(400)
        if day == 100:                               # Liv leafs through 20 books, each of them once
            for book in range(300, 320):
                yield None, book

WEEKS = {"an ordinary week": range(60, 95), "the week after Liv": range(101, 108),
         "first week of the hobby": range(150, 157), "a month later": range(179, 200)}

def walks(shelf, *args, lives=100):                  # Henrik's own walks to the cellar in 7 days, mean of 100 lives
    count = dict.fromkeys(WEEKS, 0)
    for seed in range(lives):
        s = shelf(*args)
        for day, book in life(seed):
            if not s.read(book) and day is not None:
                for name, days in WEEKS.items():
                    count[name] += (day in days) * 7 / len(days) / lives
    return count

def show(**rules):
    print(f"{'walks of 70 look-ups':24}" + "".join(f"{name:>12}" for name in rules))
    table = {name: walks(*rule) for name, rule in rules.items()}
    for week in WEEKS:
        print(f"{week:24}" + "".join(f"{table[name][week]:12.1f}" for name in rules))

if __name__ == "__main__":
    show(untouched=(Untouched, 20))
