# Step 3: a poster for the famous. Above the line nobody copies, the reader looks. Run: python3 step3.py
from step2 import *
LINE = 1_000

def post(author, number):
    door[author].append(number)
    if len(followers[author]) < LINE: queue.extend((p, number) for p in followers[author])

def read(p):                               # the box, and the doors of the famous whom p follows
    found = set(box[p])                    # a set: whatever is in both places counts once
    for author in follows[p]:
        if len(followers[author]) >= LINE: found.update(door[author][-20:])
    return sorted(found, reverse=True)[:20]

def table():                               # everybody posts twice a day and looks ten times
    print("\n     line  famous  copies a day  extra looks a day  slowest post")
    for line in (PEOPLE + 1, 10_000, 3_000, 1_000, 300):
        big = [len(f) for f in followers.values() if len(f) >= line]
        small = [len(f) for f in followers.values() if len(f) < line]
        print(f"{line:9,}{len(big):8}{2 * sum(small):14,}{10 * sum(big):19,}{max(small) / 100:8.0f} ticks")

if __name__ == "__main__": run(post, read); table()
