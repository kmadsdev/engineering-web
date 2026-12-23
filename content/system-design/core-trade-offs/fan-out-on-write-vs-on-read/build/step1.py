# Step 1: one post, two ways to its readers. Count the work of both. Run: python3 step1.py
import random
random.seed(15)
PEOPLE, FOLLOWS = 20_000, 30
follows = {p: random.sample(range(PEOPLE), FOLLOWS) for p in range(PEOPLE)}   # whom p follows
followers = {p: [] for p in range(PEOPLE)}                                    # the same, the other way round
for p in range(PEOPLE):
    for author in follows[p]: followers[author].append(p)
door = {p: [] for p in range(PEOPLE)}      # what p has written, newest last
box = {p: [] for p in range(PEOPLE)}       # what was copied for p to read, newest last
work = {"copies": 0, "lookups": 0}

def post(author, number):                  # fan-out on write: the author's side does the work
    door[author].append(number)
    for p in followers[author]: box[p].append(number); work["copies"] += 1

def read_box(p): return sorted(box[p], reverse=True)[:20]

def read_doors(p):                         # fan-out on read: the reader's side does the work
    found = []
    for author in follows[p]: found += door[author][-20:]; work["lookups"] += 1
    return sorted(found, reverse=True)[:20]

if __name__ == "__main__":                 # one day: 4,000 posts, and everybody looks 10 times
    for number in range(4_000): post(random.randrange(PEOPLE), number)
    for p in range(500): assert read_box(p) == read_doors(p)
    print("both ways show the same feed, newest first:", read_box(7)[:5])
    looked, looks = 500, PEOPLE * 10
    print(f"on write: {work['copies']:>9,} copies for 4,000 posts")
    print(f"on read:  {work['lookups'] // looked * looks:>9,} lookups for {looks:,} looks")
