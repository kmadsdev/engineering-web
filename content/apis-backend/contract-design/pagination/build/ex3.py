import heapq
from step1 import db
from step2 import START

SHARDS = 4

def shard_page(shard, place, take):         # what one machine does
    return db.execute("""SELECT created_at, id FROM orders WHERE id % ? = ? AND (created_at, id) < (?, ?)
                         ORDER BY created_at DESC, id DESC LIMIT ?""", (SHARDS, shard, *place, take)).fetchall()

def page(place, take=10):                   # what the router does
    lists = [shard_page(s, place, take) for s in range(SHARDS)]
    return list(heapq.merge(*lists, reverse=True))[:take], sum(map(len, lists))

place, seen, read = START, [], 0
while True:
    rows, touched = page(place)
    read += touched
    if not rows: break
    seen += rows
    place = rows[-1]
print("page 3:", *[id for _, id in seen[20:30]])
print(f"{len(seen):,} orders, {len(set(seen)):,} different, {read:,} rows sent to the router")
