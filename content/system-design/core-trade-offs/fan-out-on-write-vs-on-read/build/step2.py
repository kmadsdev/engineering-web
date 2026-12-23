# Step 2: a few people are famous, and copies take time. 100 copies per tick. Run: python3 step2.py
from step1 import *
from collections import deque
from itertools import accumulate
LUA = 0
fame = list(accumulate((rank + 1) ** -0.87 for rank in range(PEOPLE)))        # person 1 is less famous than person 0 ...
for p in range(PEOPLE):
    follows[p] = list({LUA, *random.choices(range(PEOPLE), cum_weights=fame, k=FOLLOWS)})
    followers[p] = []
for p in range(PEOPLE):
    for author in follows[p]: followers[author].append(p)
ANA, RUI = next((a, r) for a in range(PEOPLE) if len(followers[a]) == 12 for r in followers[a] if 9_950 < r < 10_050)
queue = deque()                            # copies that nobody has made yet: (whose box, which post)

def post(author, number):
    door[author].append(number)
    queue.extend((p, number) for p in followers[author])

def tick():
    for _ in range(min(100, len(queue))):
        p, number = queue.popleft(); box[p].append(number)

def run(post, read):
    names = {1: "Lua's photo", 2: "Ana's photo"}
    post(LUA, 1); post(ANA, 2)             # Lua a moment earlier
    print(f"Lua has {len(followers[LUA]):,} followers, Ana {len(followers[ANA])}. Copies to make: {len(queue):,}")
    for now in range(1, 251):
        tick()
        if now in (40, 120, 240): print(f"tick {now:3}: Rui looks and sees", [names[n] for n in read(RUI)] or "nothing new")

if __name__ == "__main__": run(post, read_box)
